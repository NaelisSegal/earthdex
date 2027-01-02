"""How the loose floes were moving on the morning of 8 December 2024.

Landsat 8 and Sentinel-2 passed about 22 minutes apart. Patches 900 m wide from the first picture are
looked for in the second. Their shift over land, where nothing moves, is taken off as the error of the
pictures. Arrows that disagree with their neighbours are dropped. A flat flow (even drift, turning and
spreading) is then fitted, and the range comes from redrawing 1.5 km blocks 500 times.
"""
from datetime import datetime

import numpy as np
from scipy.ndimage import gaussian_filter, zoom
from skimage.feature import match_template

from common import MIDDLE, picture, scene
from ring_size import LAKE, water

FIRST, SECOND = "LC08_L2SP_151033_20241208_02_T1", "S2C_43SCD_20241208_1_L2A"
PIXEL, WIDTH = 15, 15000


def when(name):
    return datetime.fromisoformat(scene(name)["time"][:19])


def lake_here():
    """The 60 m water map, cut to this picture's 15 m pixels."""
    left = round((MIDDLE[0] - WIDTH / 2 - (LAKE[0] - 18000)) / PIXEL)
    top = round((LAKE[1] + 18000 - (MIDDLE[1] + WIDTH / 2)) / PIXEL)
    return zoom(water().astype("uint8"), 4, order=0)[top : top + 1000, left : left + 1000].astype(float)


def arrows():
    first = picture(FIRST, "red", WIDTH, PIXEL, smooth=True)
    second = gaussian_filter(picture(SECOND, "red", WIDTH, PIXEL), 0.8)
    lake, half, reach, found = lake_here(), 30, 60, []
    for y in range(half + reach, 1000 - half - reach, 20):
        for x in range(half + reach, 1000 - half - reach, 20):
            patch = first[y - half : y + half + 1, x - half : x + half + 1]
            share = lake[y - half : y + half + 1, x - half : x + half + 1].mean()
            if not np.isfinite(patch).all() or patch.std() < 0.02 or 0.1 <= share <= 0.97:
                continue
            match = match_template(second[y - half - reach : y + half + reach + 1, x - half - reach : x + half + reach + 1], patch)
            down, across = np.unravel_index(match.argmax(), match.shape)
            if match.max() < 0.75 or 0 in (down, across) or 2 * reach in (down, across):
                continue
            found.append((x * PIXEL, -y * PIXEL, (across - reach) * PIXEL, (reach - down) * PIXEL, match.max(), share < 0.1))
    found = np.array(found, float)
    land = found[:, 5] == 1
    shift = np.median(found[land, 2:4], axis=0)
    seconds = (when(SECOND) - when(FIRST)).total_seconds()
    floes = found[~land & (found[:, 4] > 0.85)]
    floes[:, 2:4] = (floes[:, 2:4] - shift) / seconds
    for _ in range(2):
        keep = []
        for x, y, east, north in floes[:, :4]:
            near = floes[np.hypot(floes[:, 0] - x, floes[:, 1] - y) < 900]
            keep.append(len(near) > 4 and np.hypot(east - np.median(near[:, 2]), north - np.median(near[:, 3])) < 0.06)
        floes = floes[keep]
    return floes, seconds, land.sum(), shift


def spin(floes):
    """Turning of the flow per second. Above 0 is anticlockwise."""
    flat = np.c_[np.ones(len(floes)), floes[:, 0], floes[:, 1]]
    east, north = np.linalg.lstsq(flat, floes[:, 2:4], rcond=None)[0].T
    return north[1] - east[2]


def main():
    floes, seconds, land, shift = arrows()
    block = np.round(floes[:, 0] / 1500) * 1000 + np.round(floes[:, 1] / 1500)
    blocks, luck = np.unique(block), np.random.default_rng(1)
    spins = [spin(np.concatenate([floes[block == b] for b in luck.choice(blocks, len(blocks))])) for _ in range(500)]
    low, high = np.percentile(spins, (2.5, 97.5))
    east, north = floes[:, 2:4].mean(axis=0) * 100
    print(f"THE FLOES ON 8 DECEMBER 2024: {seconds / 60:.0f} minutes between the pictures, {len(floes)} arrows on ice, {land} on land")
    print(f"  error of the pictures, from land: {shift[0]:.0f} m east, {shift[1]:.0f} m north (taken off)")
    print(f"  middle speed {np.median(np.hypot(*floes[:, 2:4].T)) * 100:.0f} cm/s, heading {np.degrees(np.arctan2(east, north)) % 360:.0f} degrees from north")
    print(f"  turning {spin(floes) * 1e5:+.1f} in 100,000 per second (95% range {low * 1e5:+.1f} to {high * 1e5:+.1f}), above 0 is anticlockwise")


if __name__ == "__main__":
    main()
