"""On which days was there a river on the plain?

In red light, water is dark and snow is bright. The river's bed is taken from the picture of 31 March
2024, when it was full: everything dark then and joined together that was bright on 23 March. For each
picture listed in pictures_used.csv the program then prints two numbers:

  Brightness  the river bed divided by the ground 100 to 400 m beside it. Near 1 is snow, near 0.4 is water
  Water       square km of the plain that are darker than 0.4 times its middle brightness, and that
              were bright on 23 March. Counted only in 2024, because bare ground is also dark in some
              other years

Only clear pictures are listed. Thin cloud hid parts of the plain on 27 and 28 March and 2, 3 and 6 April.
"""
import numpy as np
from scipy.ndimage import binary_dilation, label

from common import PLAIN, four_at_a_time, picture, read_table, scene, write_table

PIXEL, WIDTH = 20, 9400  # metres
CELL = PIXEL * PIXEL / 1e6  # square km
DRY, FULL = "S2B_26XNL_20240323_0_L2A", "S2B_26XNL_20240331_0_L2A"


def flat_ground(name):
    """The red picture, cut to the flat plain so that hill shadows stay out."""
    red = picture(name, "red", PLAIN, WIDTH, PIXEL)
    size = red.shape[0]
    return red[int(0.05 * size):int(0.53 * size), int(0.35 * size):int(0.93 * size)]


def main():
    rows = read_table("pictures_used.csv")
    plain = dict(zip([row["scene"] for row in rows],
                     four_at_a_time(lambda row: flat_ground(row["scene"]), rows)))
    plain = {name: red / np.nanmedian(red) for name, red in plain.items()}
    bright_before = plain[DRY] > 0.75
    patches, _ = label((plain[FULL] < 0.5) & bright_before)
    sizes = np.bincount(patches.ravel())
    sizes[0] = 0
    bed = patches == sizes.argmax()
    near, far = binary_dilation(bed, iterations=5), binary_dilation(bed, iterations=20)
    beside = far & ~near & ~((plain[FULL] < 0.6) & bright_before)

    print(f"THE RIVER (Sentinel-2): its bed on the plain covers {bed.sum() * CELL:.1f} square km")
    table = []
    for row in rows:
        red = plain[row["scene"]]
        brightness = np.nanmedian(red[bed]) / np.nanmedian(red[beside])
        water = ((red < 0.4) & bright_before).sum() * CELL
        in_2024 = row["date"].startswith("2024")
        table.append(dict(date=row["date"], time_utc=scene(row["scene"])["time"][11:16],
                          bed_brightness=f"{brightness:.2f}",
                          water_km2=f"{water:.2f}" if in_2024 else ""))
        print("  {date} {time_utc}  brightness {bed_brightness}".format(**table[-1])
              + (f"  water {water:.2f} square km" if in_2024 else ""))
    write_table("river_days.csv", table)


if __name__ == "__main__":
    main()
