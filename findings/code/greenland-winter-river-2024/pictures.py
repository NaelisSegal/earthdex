"""Makes the four pictures in the entry, and a sheet of the lake day by day.

Usage: python pictures.py [folder]

  lake.webp, river.webp   31 March 2024, natural colour, 10 km wide, nothing drawn on them
  before.webp             the same two places on 23 March
  map.webp                both places and the glacier between them, 1 April
  lake-days.png           the lake on 14 days, for judging by eye when the cracks began

Each picture has its own brightness, so compare shapes and not shades.
"""
import io
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

from common import HERE, LAKE, PLAIN, four_at_a_time, picture, scene, window

WIDTH = 10000  # metres
LAKE_31, RIVER_31 = "S2A_26XNL_20240331_1_L2A", "S2B_26XNL_20240331_0_L2A"
BEFORE, MAP = "S2B_26XNL_20240323_0_L2A", "S2A_26XNL_20240401_0_L2A"
CREDIT = "Contains modified Copernicus Sentinel data 2024"
DAYS = """S2B_26XNL_20240316_1_L2A S2B_26XNL_20240323_0_L2A S2A_26XNL_20240325_1_L2A S2B_26XNL_20240326_1_L2A
S2B_26XNL_20240327_0_L2A S2A_26XNL_20240329_0_L2A S2B_26XNL_20240330_1_L2A S2A_26XNL_20240331_1_L2A
S2A_26XNL_20240401_0_L2A S2B_26XNL_20240403_0_L2A S2A_26XNL_20240404_1_L2A S2A_26XNL_20240405_0_L2A
S2B_26XNL_20240409_1_L2A S2A_26XNL_20240417_1_L2A""".split()


def stretch(data):
    low, high = np.nanpercentile(data, (1, 99))
    return (np.clip((np.nan_to_num(data, nan=low) - low) / (high - low), 0, 1) * 255).astype("uint8")


def colour(name, middle, pixel=10):
    return stretch(np.dstack([picture(name, band, middle, WIDTH, pixel) for band in ("red", "green", "blue")]))


def save(image, path, limit=148 * 1024):
    """The best quality that stays under the size limit."""
    for quality in range(92, 30, -3):
        data = io.BytesIO()
        image.save(data, "WEBP", quality=quality, method=6)
        if data.tell() <= limit:
            break
    with open(path, "wb") as file:
        file.write(data.getvalue())
    print(f"{path}: {image.width} x {image.height}, {data.tell() / 1024:.0f} KB")


def tag(axis, x, y, text, **more):
    axis.text(x, y, text, transform=axis.transAxes, fontsize=13, color="black",
              bbox=dict(facecolor="white", edgecolor="none", pad=3), **more)


def scale_and_north(axis, length_km, width_km):
    axis.plot([0.03, 0.03 + length_km / width_km], [0.045, 0.045], transform=axis.transAxes, color="white", lw=8)
    axis.plot([0.03, 0.03 + length_km / width_km], [0.045, 0.045], transform=axis.transAxes, color="black", lw=4)
    tag(axis, 0.03, 0.085, f"{length_km} km", va="bottom")
    axis.annotate("N", xy=(0.965, 0.97), xytext=(0.965, 0.84), xycoords="axes fraction", ha="center", fontsize=13,
                  bbox=dict(facecolor="white", edgecolor="none", pad=3),
                  arrowprops=dict(arrowstyle="-|>", lw=3, color="white"))


def finish(figure, path):
    data = io.BytesIO()
    figure.savefig(data, dpi=100, facecolor="white", bbox_inches="tight", pad_inches=0.08)
    plt.close(figure)
    save(Image.open(data).convert("RGB"), path)


def before(path):
    figure, axes = plt.subplots(1, 2, figsize=(13, 6.5), gridspec_kw=dict(wspace=0.02))
    for axis, middle, name in ((axes[0], LAKE, "The lake"), (axes[1], PLAIN, "The plain, 55 km to the east")):
        axis.imshow(colour(BEFORE, middle))
        axis.set_axis_off()
        tag(axis, 0.03, 0.965, name + ", 23 March 2024", va="top")
        scale_and_north(axis, 2, WIDTH / 1000)
    figure.text(0.13, 0.085, CREDIT, fontsize=10, color="#444444")
    finish(figure, path)


def joining_map(path):
    west, east, south, north, pixel = 529000, 609000, 8500000, 8538000, 50
    across, down = (east - west) // pixel, (north - south) // pixel
    bands = [window(scene(MAP)[band], "EPSG:32626", west, north, pixel, across, down, 0)
             for band in ("red", "green", "blue")]
    figure, axis = plt.subplots(figsize=(13, 13 * down / across))
    axis.imshow(stretch(np.dstack(bands)), extent=(west, east, south, north))
    axis.set_axis_off()
    for middle, name in ((LAKE, "The lake"), (PLAIN, "The river")):
        x, y = middle[0] - WIDTH / 2, middle[1] - WIDTH / 2
        for thick, shade in ((5, "black"), (2.5, "white")):
            axis.add_patch(plt.Rectangle((x, y), WIDTH, WIDTH, fill=False, edgecolor=shade, lw=thick))
        axis.text(middle[0], y + WIDTH + 900, name, ha="center", fontsize=13,
                  bbox=dict(facecolor="white", edgecolor="none", pad=3))
    axis.set_xlim(west, east)
    axis.set_ylim(south, north)
    scale_and_north(axis, 10, (east - west) / 1000)
    figure.text(0.13, 0.075, CREDIT + ", 1 April", fontsize=10, color="#444444")
    finish(figure, path)


def lake_days(path):
    reds = four_at_a_time(lambda name: picture(name, "red", LAKE, WIDTH, 20), DAYS)
    figure, axes = plt.subplots(3, 5, figsize=(20, 12.6))
    for axis in axes.ravel():
        axis.set_axis_off()
    for axis, name, red in zip(axes.ravel(), DAYS, reds):
        axis.imshow(stretch(red), cmap="gray")
        axis.set_title(scene(name)["time"][:16].replace("T", " ") + " UTC")
    figure.tight_layout()
    figure.savefig(path, dpi=110)
    plt.close(figure)
    print(path)


def main():
    folder = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "pictures")
    os.makedirs(folder, exist_ok=True)
    save(Image.fromarray(colour(LAKE_31, LAKE)), os.path.join(folder, "lake.webp"))
    save(Image.fromarray(colour(RIVER_31, PLAIN)), os.path.join(folder, "river.webp"))
    before(os.path.join(folder, "before.webp"))
    joining_map(os.path.join(folder, "map.webp"))
    lake_days(os.path.join(folder, "lake-days.png"))


if __name__ == "__main__":
    main()
