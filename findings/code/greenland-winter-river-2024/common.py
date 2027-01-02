"""Reading small windows of free satellite files. No login is needed.

Files are read straight from public storage, at most 4 at a time. Every window that has been read is
kept in the folder named by GREENLAND_CACHE, or in `cache` beside this file. Delete it when you're done.
"""
import csv
import hashlib
import json
import os
import urllib.request
from concurrent.futures import ThreadPoolExecutor

os.environ.setdefault("GDAL_DISABLE_READDIR_ON_OPEN", "EMPTY_DIR")
os.environ.setdefault("GDAL_HTTP_MAX_RETRY", "4")
os.environ.setdefault("GDAL_HTTP_RETRY_DELAY", "3")
os.environ.setdefault("GDAL_HTTP_TIMEOUT", "90")

import numpy as np
import rasterio
from rasterio.enums import Resampling
from rasterio.transform import from_origin
from rasterio.vrt import WarpedVRT

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.environ.get("GREENLAND_CACHE") or os.path.join(HERE, "cache")
SCENES = "https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/"

# Middle of each place in UTM zone 26 north (EPSG:32626), metres east and north
LAKE = (541900, 8523500)
PLAIN = (598500, 8518200)


def window(url, crs, left, top, pixel, width, height, nodata):
    """One rectangle of a file, averaged to square pixels, with missing pixels as NaN."""
    name = hashlib.sha1(repr((url, crs, left, top, pixel, width, height)).encode()).hexdigest()[:20]
    path = os.path.join(CACHE, name + ".npz")
    if not os.path.exists(path):
        os.makedirs(CACHE, exist_ok=True)
        grid = dict(crs=crs, transform=from_origin(left, top, pixel, pixel), width=width, height=height)
        with rasterio.open(url) as source, WarpedVRT(
            source, resampling=Resampling.average, src_nodata=nodata, nodata=nodata, **grid
        ) as view:
            data = view.read(1).astype("float32")
        data[data == nodata] = np.nan
        np.savez_compressed(path, data=data)
    return np.load(path)["data"]


def scene(name):
    """Address of each colour band of a Sentinel-2 picture, and the time it was taken."""
    path = os.path.join(CACHE, name + ".json")
    if not os.path.exists(path):
        os.makedirs(CACHE, exist_ok=True)
        with urllib.request.urlopen(SCENES + name, timeout=90) as reply:
            item = json.load(reply)
        keep = {band: item["assets"][band]["href"] for band in ("red", "green", "blue", "swir16")}
        keep["time"] = item["properties"]["datetime"]
        with open(path, "w") as file:
            json.dump(keep, file)
    with open(path) as file:
        return json.load(file)


def picture(name, band, middle, width_m, pixel):
    """One band of a Sentinel-2 picture, as a square `width_m` wide round `middle`."""
    size = round(width_m / pixel)
    left, top = middle[0] - width_m / 2, middle[1] + width_m / 2
    return window(scene(name)[band], "EPSG:32626", left, top, pixel, size, size, 0) / 1e4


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
