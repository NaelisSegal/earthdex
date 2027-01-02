"""Reading small windows of free satellite files. No login is needed.

Sentinel-2 comes from Earth Search on AWS, Landsat from Microsoft's Planetary Computer, which hands
out a short-lived read token to anyone. At most 4 files are read at a time. Every window that has been
read is kept in the folder named by KARAKUL_CACHE, or in `cache` beside this file. Delete it when
you're done.

All distances are measured on UTM zone 43 north (EPSG:32643), where lengths at the lake are true to
within 0.02%.
"""
import csv
import hashlib
import json
import os
import ssl
import threading
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor

os.environ.setdefault("GDAL_DISABLE_READDIR_ON_OPEN", "EMPTY_DIR")
os.environ.setdefault("GDAL_HTTP_MAX_RETRY", "4")
os.environ.setdefault("GDAL_HTTP_RETRY_DELAY", "3")
os.environ.setdefault("GDAL_HTTP_TIMEOUT", "90")

import certifi
import numpy as np
import rasterio
from rasterio.enums import Resampling
from rasterio.transform import from_origin
from rasterio.vrt import WarpedVRT
from rasterio.warp import transform

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.environ.get("KARAKUL_CACHE") or os.path.join(HERE, "cache")
SENTINEL = "https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/"
LANDSAT = "https://planetarycomputer.microsoft.com/api/stac/v1/collections/landsat-c2-l2/items/"
TOKEN = "https://planetarycomputer.microsoft.com/api/sas/v1/token/landsat-c2-l2"
MAP = "EPSG:32643"

MIDDLE = (358065, 4322495)  # middle of the western basin's pictures, metres east and north (73.36 E, 39.04 N)
_lock, _token = threading.Lock(), {}
_trusted = ssl.create_default_context(cafile=certifi.where())  # some Pythons on a Mac have no list of their own


def get_json(address):
    for attempt in range(4):
        try:
            with urllib.request.urlopen(address, timeout=90, context=_trusted) as reply:
                return json.load(reply)
        except OSError:
            if attempt == 3:
                raise
            time.sleep(5 * (attempt + 1))


def token():
    with _lock:
        if time.time() - _token.get("when", 0) > 1500:
            _token.update(text=get_json(TOKEN)["token"], when=time.time())
        return _token["text"]


def scene(name):
    """Address of each band of a picture, and the time it was taken."""
    path = os.path.join(CACHE, name + ".json")
    if not os.path.exists(path):
        os.makedirs(CACHE, exist_ok=True)
        item = get_json((SENTINEL if name.startswith("S2") else LANDSAT) + name)
        bands = {"blue": "blue", "green": "green", "red": "red", "nir": "nir" if name.startswith("S2") else "nir08"}
        keep = {band: item["assets"][key]["href"] for band, key in bands.items()}
        keep["time"] = item["properties"]["datetime"]
        with open(path, "w") as file:
            json.dump(keep, file)
    with open(path) as file:
        return json.load(file)


def picture(name, band, width_m, pixel, middle=MIDDLE, smooth=False):
    """One band as a square `width_m` wide round `middle`, as the share of light sent back (NaN = no data)."""
    key = hashlib.sha1(repr((name, band, width_m, pixel, middle, smooth)).encode()).hexdigest()[:20]
    path = os.path.join(CACHE, key + ".npz")
    if not os.path.exists(path):
        address = scene(name)[band]
        if not name.startswith("S2"):
            address += "?" + token()
        size = round(width_m / pixel)
        place = from_origin(middle[0] - width_m / 2, middle[1] + width_m / 2, pixel, pixel)
        how = Resampling.cubic if smooth else Resampling.average
        with rasterio.open(address) as source, WarpedVRT(
            source, crs=MAP, transform=place, width=size, height=size, resampling=how, src_nodata=0, nodata=0
        ) as view:
            data = view.read(1).astype("float32")
        empty = data == 0
        data = data / 1e4 if name.startswith("S2") else data * 2.75e-5 - 0.2
        data[empty] = np.nan
        np.savez_compressed(path, data=data)
    return np.load(path)["data"]


def lonlat(x, y):
    (lon,), (lat,) = transform(MAP, "EPSG:4326", [x], [y])
    return lon, lat


def four_at_a_time(work, items):
    with ThreadPoolExecutor(4) as pool:
        return list(pool.map(work, items))


def read_table(name):
    with open(os.path.join(HERE, name), newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def write_table(name, rows):
    with open(os.path.join(HERE, name), "w", newline="", encoding="utf-8") as file:
        table = csv.DictWriter(file, fieldnames=list(rows[0]), lineterminator="\n")
        table.writeheader()
        table.writerows(rows)
