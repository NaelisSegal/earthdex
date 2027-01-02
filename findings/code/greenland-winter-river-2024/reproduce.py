"""Prints every measured number in the entry. Run: python reproduce.py

Everything is downloaded without a login except the ICESat-2 laser heights, which need a free NASA
account. For those, the small table laser_passes.csv is included and read here.
"""
import lake_fall
import river_days
import temperature
from common import read_table


def laser():
    print("THE LASER (ICESat-2, from the saved table): height of the ice that later sank, against spring 2021")
    passes = {}
    for row in read_table("laser_passes.csv"):
        passes.setdefault(row["date"], []).append(float(row["height_against_spring_2021_m"]))
    for date, heights in passes.items():
        print(f"  {date}: {min(heights):+.1f} to {max(heights):+.1f} m ({len(heights)} laser lines)")


if __name__ == "__main__":
    lake_fall.main()
    laser()
    river_days.main()
    temperature.main()
