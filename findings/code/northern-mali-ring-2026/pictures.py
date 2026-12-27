"""Sentinel-2 cutout of the Mali ring, 6 km wide, north up. Writes satellite.webp (512 x 512)."""
import os, sys, numpy as np, rasterio
from rasterio.windows import from_bounds
from rasterio.warp import transform
from PIL import Image
os.environ.update(GDAL_DISABLE_READDIR_ON_OPEN="EMPTY_DIR", AWS_NO_SIGN_REQUEST="YES")
B = "https://sentinel-cogs.s3.us-west-2.amazonaws.com/sentinel-s2-l2a-cogs/30/Q/UJ/2026/12/S2C_30QUJ_20261225_0_L2A/"
lat, lon = 20.8392, -4.7998; H = 3000; out = []
for b in ("B04", "B03", "B02"):
    with rasterio.open("/vsicurl/" + B + b + ".tif") as s:
        (x,), (y,) = transform("EPSG:4326", s.crs, [lon], [lat])
        out.append(s.read(1, window=from_bounds(x-H, y-H, x+H, y+H, s.transform), out_shape=(600, 600)).astype(float))
a = np.dstack(out); lo, hi = np.percentile(a, 1, axis=(0, 1)), np.percentile(a, 99, axis=(0, 1))
a = np.clip((a-lo)/(hi-lo), 0, 1)*255
Image.fromarray(a.astype("uint8")).resize((512, 512), Image.LANCZOS).save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "satellite.webp"), quality=82, exif=b"")

# Second picture: heights.webp, the same 6 km from the Copernicus GLO-30 elevation model
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.colors import LightSource
from scipy.ndimage import map_coordinates
from analyze import tile
z = tile(20, -5); n = 600; g = (np.arange(n)+.5)/n*2*H-H; X, Y = np.meshgrid(g, -g)
w = map_coordinates(z, [(21-lat-Y/110700)*3600-.5, (lon+5+X/(111320*np.cos(np.radians(lat))))*3600-.5], order=1)
f, ax = plt.subplots(figsize=(6.4, 5.4)); lo, hi = np.percentile(w, (1, 99.3))
ax.imshow(LightSource(315, 40).shade(w, cmap=plt.cm.gist_earth, vmin=lo-4, vmax=hi+3, vert_exag=8, dx=10, dy=10, blend_mode="soft"), extent=[-3, 3, -3, 3])
f.colorbar(plt.cm.ScalarMappable(plt.Normalize(lo-4, hi+3), plt.cm.gist_earth), ax=ax, label="Height above sea level (m)")
ax.set_xlabel("km east of centre"); ax.set_ylabel("km north of centre"); f.tight_layout(); p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "heights.png")
f.savefig(p, dpi=140); Image.open(p).convert("RGB").save(p[:-3]+"webp", quality=82); os.remove(p)
