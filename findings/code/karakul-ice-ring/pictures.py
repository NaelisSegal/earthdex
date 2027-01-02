"""Makes the four pictures in the entry, and a sheet of days for judging by eye.

Usage: python pictures.py [folder]

  ring-1991.webp, ring-2024.webp   the ring 33 years apart, nothing drawn on them
  december-2024.webp               floes, raft, ring, and the same marks in May
  seven-winters.webp               one picture from each clear winter, with and without an outline
  days.png                         December 2024 and December 2026, for judging by eye

Every square is the same 14 km of ground with north up, except the two of the whole lake (36 km).
Each picture has its own brightness, so compare shapes and not shades.
"""
import io
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Ellipse, Rectangle
from matplotlib.patheffects import withStroke
from PIL import Image

from common import HERE, MIDDLE, four_at_a_time, picture, read_table, scene
from ring_size import LAKE

WIDE = 14000  # metres
INNER_2024 = (355465, 358865, 4324995, 4321395)  # inner edge of the ring by eye: west, east, north, south
DEC8, DEC10, DEC13, DEC18, DEC23, DEC25 = (
    "S2A_43SCD_20241208_0_L2A", "S2B_43SCD_20241210_0_L2A", "S2B_43SCD_20241213_0_L2A",
    "S2A_43SCD_20241218_0_L2A", "S2B_43SCD_20241223_0_L2A", "S2A_43SCD_20241225_0_L2A")
MAY7 = "S2C_43SCD_20250507_0_L2A"
DAYS = (DEC8, DEC10, DEC13, DEC18, DEC23, DEC25, "S2C_43SCD_20261215_0_L2A", "S2B_43SCD_20261220_0_L2A")
NAMES = dict(zip(("1989-12-24", "1991-12-30", "2000-04-10", "2000-12-30", "2015-04-12", "2022-12-24", "2024-12-25"),
                 ("December 24, 1989", "December 30, 1991", "April 10, 2000", "December 30, 2000", "April 12, 2015",
                  "December 24, 2022", "December 25, 2024")))


def stretch(data, low, high, bend=1.0):
    return (np.clip((np.nan_to_num(data, nan=low) - low) / (high - low), 0, 1) ** bend * 255).astype("uint8")


def colour(name, low, high, bend=0.75, pixel=14):
    return stretch(np.dstack([picture(name, band, WIDE, pixel) for band in ("red", "green", "blue")]), low, high, bend)


def grey(name, pixel=20):
    """Near-infrared light. In visible light, bright snow overloaded the older satellites."""
    data = picture(name, "nir", WIDE, pixel)
    down, across = np.mgrid[: data.shape[0], : data.shape[1]] * pixel / 1000
    ring = np.hypot(across - 6.3, down - 7) < 4.8
    return stretch(data, *np.nanpercentile(data[ring], (2, 99)))


def save(image, path, limit=149000):
    """The best quality that stays under the size limit."""
    for quality in range(92, 20, -3):
        data = io.BytesIO()
        image.save(data, "WEBP", quality=quality, method=6)
        if data.tell() <= limit:
            break
    with open(path, "wb") as file:
        file.write(data.getvalue())
    print(f"{path}: {image.width} x {image.height}, quality {quality}, {data.tell() / 1024:.0f} KB")


def show(axis, image, title, middle=MIDDLE, wide=WIDE, size=15):
    x, y = middle
    axis.imshow(image, extent=(x - wide / 2, x + wide / 2, y - wide / 2, y + wide / 2), cmap="gray", vmin=0, vmax=255)
    axis.set_axis_off()
    axis.set_title(title, fontsize=size, pad=6, y=1.0)


def outline(axis, west, east, north, south):
    for thick, shade in ((4.5, "black"), (2, "#ffd23f")):
        axis.add_patch(Ellipse(((west + east) / 2, (north + south) / 2), east - west, north - south, fill=False, edgecolor=shade, lw=thick))


def scale_and_north(axis, length_km, wide=WIDE):
    long = length_km * 1000 / wide
    axis.add_patch(Rectangle((0.02, 0.02), long + 0.06, 0.15, transform=axis.transAxes, color="white", lw=0))
    axis.plot([0.05, 0.05 + long], [0.05, 0.05], transform=axis.transAxes, color="black", lw=5, solid_capstyle="butt")
    axis.text(0.05 + long / 2, 0.075, f"{length_km} km", transform=axis.transAxes, fontsize=14, ha="center", va="bottom")
    axis.annotate("N", xy=(0.93, 0.98), xytext=(0.93, 0.8), xycoords="axes fraction", ha="center", fontsize=14,
                  bbox=dict(facecolor="white", edgecolor="none", pad=3), arrowprops=dict(arrowstyle="-|>", lw=3, color="white", path_effects=[withStroke(linewidth=6, foreground="black")]))


def finish(figure, path):
    data = io.BytesIO()
    figure.savefig(data, dpi=100, facecolor="white")
    plt.close(figure)
    save(Image.open(data).convert("RGB"), path)


def outer_edges():
    return {row["date"]: [float(row[key]) for key in ("west_m", "east_m", "north_m", "south_m")] for row in read_table("ring_edges.csv")}


def story(path):
    may = colour(MAY7, 0.07, 0.34)
    panels = (("December 8: loose floes", colour(DEC8, 0.03, 0.75)), ("December 10: a raft in the middle", colour(DEC10, 0.03, 0.6)),
              ("December 13: frozen over", colour(DEC13, 0.05, 0.95)), ("December 25: the ring", colour(DEC25, 0.05, 1.0)),
              ("May 7: the same marks return", may), ("May 7, with December's ring drawn on", may))
    figure, axes = plt.subplots(2, 3, figsize=(13, 9.45))
    figure.subplots_adjust(0.008, 0.045, 0.992, 0.96, 0.025, 0.09)
    for axis, (title, image) in zip(axes.ravel(), panels):
        show(axis, image, title)
    outline(axes[1, 2], *outer_edges()["2024-12-25"])
    outline(axes[1, 2], *INNER_2024)
    scale_and_north(axes[0, 0], 5)
    figure.text(0.008, 0.012, "2024 to 2025. Contains modified Copernicus Sentinel data 2024, 2025", fontsize=12, color="#333333")
    finish(figure, path)


def seven(path):
    edges, scenes = outer_edges(), {row["date"]: row["scene"] for row in read_table("ring_edges.csv")}
    images = dict(zip(scenes, four_at_a_time(lambda name: grey(name, 50), scenes.values())))
    figure, axes = plt.subplots(4, 4, figsize=(12, 13.2))
    figure.subplots_adjust(0.008, 0.032, 0.992, 0.97, 0.025, 0.1)
    for place, date in enumerate(scenes):
        row, column = place // 4 * 2, place % 4
        show(axes[row, column], images[date], NAMES[date])
        show(axes[row + 1, column], images[date], "")
        outline(axes[row + 1, column], *edges[date])
    for axis in axes[1::2].ravel():  # move each outlined picture up to its partner
        axis.set_position(axis.get_position().translated(0, 0.016))
    lake = stretch(picture(DEC25, "nir", 36000, 120, LAKE), 0.03, 0.85)
    show(axes[2, 3], lake, "The whole lake, 2024", LAKE, 36000)
    show(axes[3, 3], lake, "", LAKE, 36000)
    x, y = MIDDLE[0] - WIDE / 2, MIDDLE[1] - WIDE / 2
    for thick, shade in ((4.5, "black"), (2, "#ffd23f")):
        axes[3, 3].add_patch(Rectangle((x, y), WIDE, WIDE, fill=False, edgecolor=shade, lw=thick))
    scale_and_north(axes[0, 0], 5)
    scale_and_north(axes[2, 3], 10, 36000)
    figure.text(0.008, 0.009, "Landsat images courtesy of the U.S. Geological Survey (1989 to 2015). Contains modified Copernicus Sentinel data 2022, 2024",
                fontsize=12, color="#333333")
    finish(figure, path)


def days(path):
    images = four_at_a_time(lambda name: picture(name, "red", WIDE, 20), DAYS)
    figure, axes = plt.subplots(2, 4, figsize=(20, 10.6))
    for axis, name, red in zip(axes.ravel(), DAYS, images):
        lake = red[100:600, 150:500]
        show(axis, stretch(red, *np.nanpercentile(lake, (1, 99))), scene(name)["time"][:16].replace("T", " ") + " UTC")
    figure.tight_layout()
    figure.savefig(path, dpi=100)
    plt.close(figure)
    print(path)


def main():
    folder = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "pictures")
    os.makedirs(folder, exist_ok=True)
    save(Image.fromarray(grey("LT05_L2SP_151033_19911230_02_T1", 14)), os.path.join(folder, "ring-1991.webp"))
    save(Image.fromarray(colour(DEC25, 0.05, 1.0, pixel=12.5)), os.path.join(folder, "ring-2024.webp"))
    story(os.path.join(folder, "december-2024.webp"))
    seven(os.path.join(folder, "seven-winters.webp"))
    days(os.path.join(folder, "days.png"))


if __name__ == "__main__":
    main()
