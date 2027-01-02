"""How far the lake's surface fell, over what area, and how fast it had been rising before.

ArcticDEM strips are height maps made from pairs of satellite photos, each with its own date. Any two
of them differ by a few metres overall, so each strip is first fitted to the same bare rock.

  Fall    the later strip minus the earlier one
  Area    the joined-up patch that fell by more than 4 m
  Volume  the average fall times the area
  Level   the middle height of a flat patch of lake ice, in every strip listed in strips.csv
"""
import numpy as np
from pyproj import Geod, Transformer
from scipy.ndimage import binary_erosion, label, median_filter

from common import LAKE, four_at_a_time, picture, read_table, window, write_table

PIXEL, WIDTH = 16, 14400  # metres
CELL = PIXEL * PIXEL / 1e6  # square km
SUMMER = "S2B_26XNL_20230823_1_L2A"  # shows which ground is bare rock
STRIPS = "https://pgc-opendata-dems.s3.us-west-2.amazonaws.com/arcticdem/strips/"
REFERENCE = "2023-06-02"  # every strip is fitted to this one
PAIRS = [("2021-05-07", "2024-07-03"), ("2023-06-02", "2024-07-03"), ("2023-06-02", "2025-05-09")]
MAIN = PAIRS[1]  # the last map before the fall and the first one after it
RIVER = (76.725, -23.196)  # where the river enters the plain
FLAT = (543750, 544270, 8521650, 8522150)  # lake ice, metres: west, east, south, north


def spread(values):
    """Typical scatter, little affected by a few bad points."""
    return 1.4826 * np.median(np.abs(values - np.median(values)))


def load(strip):
    size = WIDTH // PIXEL
    return window(STRIPS + strip["file"], "EPSG:32626", LAKE[0] - WIDTH / 2, LAKE[1] + WIDTH / 2,
                  PIXEL, size, size, -9999)


def bare_rock():
    green, infrared = (picture(SUMMER, band, LAKE, WIDTH, PIXEL) for band in ("green", "swir16"))
    snow = (green - infrared) / (green + infrared + 1e-4)
    return binary_erosion((snow < 0.2) & (infrared > 0.06), iterations=2)


def fit(heights, reference, rock):
    """Shift a strip sideways and up or down until bare rock agrees with the reference strip."""
    east, north = np.gradient(reference, PIXEL)[::-1]
    usable = rock & (np.hypot(east, north) < 1)
    for _ in range(4):
        gap = heights - reference
        here = usable & np.isfinite(gap)
        middle = np.median(gap[here])
        here &= np.abs(gap - middle) < max(3 * spread(gap[here]), 1)
        sides = np.c_[east[here], north[here], np.ones(here.sum())]
        a, b, c = np.linalg.lstsq(sides, gap[here], rcond=None)[0]
        down, right = np.gradient(heights, PIXEL)
        heights = heights - right * a - down * b - c
    gentle = rock & (np.hypot(east, north) < 0.35)
    gap = (heights - reference)[gentle]
    gap = gap[np.isfinite(gap)]
    return heights - np.median(gap), spread(gap)


def flat_patch(heights):
    left, top = LAKE[0] - WIDTH / 2, LAKE[1] + WIDTH / 2
    west, east, south, north = FLAT
    patch = heights[round((top - north) / PIXEL):round((top - south) / PIXEL),
                    round((west - left) / PIXEL):round((east - left) / PIXEL)]
    return patch[np.isfinite(patch)]


def sunken_area(fall):
    """The joined-up patch in the middle of the map that fell by more than 4 m."""
    patches, _ = label(median_filter(np.nan_to_num(fall), 5) < -4)
    sizes = np.bincount(patches.ravel())
    sizes[0] = 0
    return patches == sizes.argmax()


def middle_of(area):
    """Latitude and longitude of the middle of the sunken area, and how far it is from the river."""
    down, across = (places.mean() + 0.5 for places in np.nonzero(area))
    lon, lat = Transformer.from_crs(32626, 4326, always_xy=True).transform(
        LAKE[0] - WIDTH / 2 + across * PIXEL, LAKE[1] + WIDTH / 2 - down * PIXEL)
    return lat, lon, Geod(ellps="WGS84").inv(lon, lat, RIVER[1], RIVER[0])[2] / 1000


def decimal_year(date):
    year, month, day = map(int, date.split("-"))
    return year + (month - 1) / 12 + day / 365


def fitted_strips():
    """Every strip in strips.csv, fitted to bare rock, with its leftover scatter on that rock."""
    strips = {row["date"]: row for row in read_table("strips.csv")}
    rock = bare_rock()
    maps = dict(zip(strips, four_at_a_time(load, strips.values())))
    reference = maps[REFERENCE]
    return rock, {date: fit(heights, reference, rock) for date, heights in maps.items()}


def main():
    rock, strips = fitted_strips()
    area = sunken_area(strips[MAIN[1]][0] - strips[MAIN[0]][0])

    rows = []
    print("THE FALL (ArcticDEM height maps)")
    for before, after in PAIRS:
        fall = strips[after][0] - strips[before][0]
        inside = fall[area & np.isfinite(fall)]
        on_rock = fall[rock & np.isfinite(fall)]
        own_area = sunken_area(fall).sum() * CELL
        row = dict(before=before, after=after,
                   area_km2=f"{own_area:.1f}",
                   seen_percent=f"{100 * inside.size / area.sum():.0f}",
                   volume_km3=f"{-inside.mean() * area.sum() * CELL / 1000:.2f}",
                   middle_fall_m=f"{-np.median(inside):.0f}",
                   deepest_fall_m=f"{-np.percentile(inside, 0.5):.0f}",
                   rock_scatter_m=f"{spread(on_rock):.2f}")
        rows.append(row)
        print("  {before} to {after}: {area_km2} square km sank, {volume_km3} cubic km, middle {middle_fall_m} m, "
              "deepest {deepest_fall_m} m ({seen_percent}% of the area seen, rock agrees within "
              "{rock_scatter_m} m)".format(**row))
    write_table("lake_fall.csv", rows)
    lat, lon, distance = middle_of(area)
    print(f"  middle of the sunken area {lat:.3f} N {-lon:.2f} W, {distance:.0f} km from the river at "
          f"{RIVER[0]} N {-RIVER[1]:.2f} W")

    rows = []
    for date, (heights, scatter) in strips.items():
        patch = flat_patch(heights)
        rows.append(dict(date=date, level_m=f"{np.median(patch):.1f}", flatness_m=f"{spread(patch):.1f}",
                         rock_scatter_m="reference" if date == REFERENCE else f"{scatter:.1f}"))
    write_table("lake_levels.csv", rows)
    earlier = [row for row in rows if row["date"] < "2024"]
    years = np.array([decimal_year(row["date"]) for row in earlier])
    levels = np.array([float(row["level_m"]) for row in earlier])
    slope, start = np.polyfit(years, levels, 1)
    off = np.std(levels - (slope * years + start))
    print(f"THE RISE BEFORE: {slope:.2f} m a year, {earlier[0]['date']} to {earlier[-1]['date']}, "
          f"{len(earlier)} maps, off the line by {off:.1f} m")


if __name__ == "__main__":
    main()
