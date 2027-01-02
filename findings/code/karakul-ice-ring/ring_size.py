"""Size and place of the ring in seven winters, and the biggest circle that fits in the western basin.

- The outer edges in ring_edges.csv were read by eye, to about 0.4 km, on pictures with 25 m pixels.
  They are metres east and north on UTM zone 43 north. This program does the arithmetic.
- The ring of 25 December 2024 is also measured without the eye: the largest dark patch (red light below
  0.35 after light smoothing) within 4.6 km of the middle, with gaps up to 400 m closed and its hole
  filled. The limit of 0.35 was chosen after looking at the picture.
- The basin is water in at least two of three October pictures. Its biggest circle is the point of water
  farthest from any shore, west of the strait.
"""
import numpy as np
from scipy.ndimage import binary_closing, binary_fill_holes, binary_opening, distance_transform_edt, gaussian_filter, label

from common import MIDDLE, four_at_a_time, lonlat, picture, read_table, write_table

LAKE = (366670, 4320125)  # middle of a 36 km square that holds the whole lake
OCTOBER = ("S2A_43SCD_20251016_1_L2A", "S2A_43SCD_20241019_0_L2A", "S2A_43SCD_20191016_1_L2A")
RING_2024 = "S2A_43SCD_20241225_0_L2A"


def water():
    """True where the lake is, 60 m pixels."""
    def one(name):
        green, nir = (picture(name, band, 36000, 60, LAKE) for band in ("green", "nir"))
        return (green - nir) / (green + nir) > 0.1
    return np.sum(four_at_a_time(one, OCTOBER), axis=0) >= 2


def edges():
    rows, middles = [], []
    for row in read_table("ring_edges.csv"):
        west, east, north, south = (float(row[key]) for key in ("west_m", "east_m", "north_m", "south_m"))
        middles.append(((west + east) / 2, (north + south) / 2))
        lon, lat = lonlat(*middles[-1])
        rows.append(dict(winter=row["winter"], date=row["date"], west_to_east_km=round((east - west) / 1000, 1),
                         north_to_south_km=round((north - south) / 1000, 1), middle_lat=round(lat, 3), middle_lon=round(lon, 3)))
    middles = np.array(middles)
    mean = middles.mean(axis=0)
    for row, away in zip(rows, np.hypot(*(middles - mean).T)):
        row["km_from_mean_middle"] = round(away / 1000, 2)
    return rows, mean


def dark_ring():
    red = picture(RING_2024, "red", 14000, 25)
    down, across = np.mgrid[: red.shape[0], : red.shape[1]]
    dark = binary_opening(gaussian_filter(red, 2) < 0.35, iterations=2) & (np.hypot(across - 260, down - 280) < 185)
    patches, _ = label(dark)
    ring = patches == np.bincount(patches.ravel())[1:].argmax() + 1
    whole = binary_fill_holes(binary_closing(np.pad(ring, 20), iterations=8))[20:-20, 20:-20]
    y, x = np.nonzero(whole)
    long, short = np.sqrt(np.linalg.eigvalsh(np.cov(x, y)))[::-1] * 4 * 0.025
    lon, lat = lonlat(MIDDLE[0] - 7000 + x.mean() * 25, MIDDLE[1] + 7000 - y.mean() * 25)
    return long, short, len(x) * 0.025**2, ring.sum() * 0.025**2, lon, lat


def basin_circle():
    room = distance_transform_edt(np.pad(water(), 1))[1:-1, 1:-1]
    room[:, round(14000 / 60):] = 0
    down, across = np.unravel_index(room.argmax(), room.shape)
    return LAKE[0] - 18000 + (across + 0.5) * 60, LAKE[1] + 18000 - (down + 0.5) * 60, 2 * room.max() * 0.06


def main():
    rows, mean = edges()
    write_table("ring_sizes.csv", rows)
    print("THE RING IN SEVEN WINTERS (edges by eye)")
    for row in rows:
        print("  {winter} ({date}): {west_to_east_km} km west to east, {north_to_south_km} km north to south, middle "
              "{middle_lat:.3f} N {middle_lon:.3f} E, {km_from_mean_middle:.2f} km from the mean".format(**row))
    lon, lat = lonlat(*mean)
    print(f"  mean middle {lat:.3f} N {lon:.3f} E, mean width {np.mean([r['west_to_east_km'] for r in rows]):.1f} km "
          f"west to east and {np.mean([r['north_to_south_km'] for r in rows]):.1f} km north to south")
    long, short, area, dark, lon, lat = dark_ring()
    print(f"  25 December 2024 by brightness: {long:.1f} x {short:.1f} km, {area:.0f} square km in all, {dark:.0f} of it dark, middle at {lat:.3f} N {lon:.3f} E")
    x, y, across = basin_circle()
    lon, lat = lonlat(x, y)
    print(f"THE BASIN: biggest circle {across:.1f} km wide, at {lat:.3f} N {lon:.3f} E, {np.hypot(x - mean[0], y - mean[1]) / 1000:.1f} km from the ring's mean middle")


if __name__ == "__main__":
    main()
