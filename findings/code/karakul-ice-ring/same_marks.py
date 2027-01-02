"""Do the marks of December come back in spring?

Two pictures of the same ground are compared in red light. Each is smoothed a little and has its broad
shading taken away, so only marks between about 100 m and 1 km wide count. A match of +1 is the same
picture, 0 is no likeness, and -1 is the same picture with pale and dark swapped. One picture is then
slid up to 1 km each way. Marks that truly return should match best with no slide at all.
"""
import numpy as np
from scipy.ndimage import gaussian_filter

from common import four_at_a_time, picture, write_table

SCENES = {
    "1991-12-30": "LT05_L2SP_151033_19911230_02_T1", "2000-12-30": "LE07_L2SP_151033_20001230_02_T1",
    "2001-05-07": "LE07_L2SP_151033_20010507_02_T1", "2014-12-13": "LC08_L2SP_151033_20141213_02_T1",
    "2015-04-12": "LE07_L2SP_151033_20150412_02_T1", "2022-12-24": "S2B_43SCD_20221224_0_L2A",
    "2024-12-25": "S2A_43SCD_20241225_0_L2A", "2025-05-07": "S2C_43SCD_20250507_0_L2A",
}
SAME = (("2024-12-25", "2025-05-07"), ("2000-12-30", "2001-05-07"), ("2014-12-13", "2015-04-12"))
DIFFERENT = (("2024-12-25", "2001-05-07"), ("2000-12-30", "2025-05-07"), ("2022-12-24", "2025-05-07"), ("1991-12-30", "2001-05-07"))


def marks(name):
    lake = picture(name, "red", 14000, 25)[60:480, 80:420]
    lake = np.where(np.isfinite(lake), lake, np.nanmedian(lake))
    return gaussian_filter(lake, 3) - gaussian_filter(lake, 40)


def compare(first, second):
    """Match with no slide, and the strongest match with its slide in metres (east, south)."""
    steps, edge = range(-40, 41, 4), slice(40, -40)
    match = {(across, down): np.corrcoef(first[edge, edge].ravel(), np.roll(second, (down, across), (0, 1))[edge, edge].ravel())[0, 1]
             for down in steps for across in steps}
    best = max(match, key=lambda slide: abs(match[slide]))
    return match[0, 0], match[best], best[0] * 25, best[1] * 25


def main():
    ready = dict(zip(SCENES, four_at_a_time(marks, SCENES.values())))
    rows = []
    print("THE SAME MARKS IN WINTER AND SPRING?")
    for title, pairs in (("same winter", SAME), ("different winters", DIFFERENT)):
        for first, second in pairs:
            still, strongest, east, south = compare(ready[first], ready[second])
            rows.append(dict(pair=title, first=first, second=second, match_without_slide=round(still, 2),
                             strongest_match=round(strongest, 2), slide_east_m=east, slide_south_m=south))
            print(f"  {title}, {first} and {second}: {still:+.2f} with no slide (strongest {strongest:+.2f} at {east}, {south} m)")
    write_table("same_marks.csv", rows)


if __name__ == "__main__":
    main()
