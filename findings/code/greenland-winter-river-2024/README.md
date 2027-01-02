# The winter river, north-east Greenland: code and data

These programs measure how far an ice-dammed lake's surface fell in late March 2024, and show on which days a river ran over a frozen plain 55 km away. Everything is free, and only the laser heights need a login. For those, a small table is included.

## Run it

Python 3.11 or later.

```bash
python -m pip install -r requirements.txt
python reproduce.py    # every measured number in the entry, about 5 minutes
python pictures.py     # the four pictures, and the lake day by day
```

It reads small windows from public files, at most 4 at a time, and keeps about 100 MB in a `cache` folder beside the code, or in the folder named by `GREENLAND_CACHE`. Delete it when you're done.

## Files

| File | What it is |
|---|---|
| `reproduce.py` | Runs the next three programs and prints every measured number |
| `lake_fall.py` | Area, depth and volume of the fall, and the rise before it. How each is worked out is written at the top |
| `river_days.py` | How dark the river's bed was in each picture |
| `temperature.py` | Daily air temperature at the lake, from a weather model |
| `pictures.py` | The four pictures, and `lake-days.png` for judging the lake by eye |
| `common.py` | Reading of the satellite files |
| `strips.csv`, `pictures_used.csv` | The height maps and pictures used, by date |
| `lake_fall.csv`, `lake_levels.csv`, `river_days.csv`, `temperature.csv` | Tables written by the programs |
| `laser_passes.csv` | ICESat-2 heights over the lake (needs a NASA login to rebuild) |
| `expected_output.txt` | What `reproduce.py` printed on 2 January 2027 |

## Results

| | Result |
|---|---|
| Area that sank by more than 4 m | 17.8 square km (May 2021 to July 2024), 18.4 (June 2023 to July 2024) |
| Volume of the fall | 1.58 and 1.61 cubic km for the same two pairs |
| Deepest fall | 193 and 194 m |
| Middle fall | 79 and 80 m |
| Rise before | 0.89 m a year, May 2012 to June 2023, 15 height maps |
| River's bed against the snow beside it | 1.12 on 23 March, 0.77 on 24 March, 0.35 to 0.36 from 29 to 31 March, 0.49 on 4 April, 0.71 on 9 April |
| Same bed in other years, 2017 to 2026 | 1.01 to 1.31, one picture a year |
| Daily average air temperature during the fall | -26 to -13 C |

- **The third pair** (June 2023 to May 2025) gives a larger area, 19.5 square km, because ice at the edges went on sinking and moving. Its volume is 1.59 cubic km.
- **The error of 0.1 cubic km** is a judgement. About 0.1 cubic km of the fall is ice at the edge that was only partly afloat, and some ice broke, slid or melted before July.
- **How the area is measured matters.** These numbers use a map projection (UTM zone 26) that keeps areas true to within 0.1% here. On the polar map that ArcticDEM comes in, areas at this latitude look 3.4% too small.
- **Most of what sank was a floating glacier end.** Measured separately, about 60% of the area and two thirds of the volume was glacier ice that had been rising with the lake, so it was afloat. That split isn't part of this code.
- **Heights** are above the ellipsoid, not the sea. Against ICESat-2 these maps read about 2.6 m too high, and the sea is 41.5 m above the ellipsoid here. So the lake's ice stood about 1,130 m above sea level.

## By eye, not by program

- **When the lake began to crack.** Run `pictures.py` and open `lake-days.png`. No crack shows on 26 March at 15:20 UTC. A thin one shows on 27 March at 14:50, clearest in the full-size picture `S2B_26XNL_20240327_0_L2A`.
- **When the fall ended.** Little changes after 3 to 5 April.
- **That the lake was still full on 16 March** comes from the laser table: the ice stood about 3 m above its spring 2021 height, as it had in February. On 20 March, against the same line on 20 December, one pair of laser lines read about 0.3 m higher and the other about 0.5 m lower.

## What this can't show

- **That the river was the lake's water.** Nothing traces it under the ice.
- **The start to the hour, or the peak flow.**
- **Water from a small drop.** By 24 March the lake may already have sunk by a metre or so without visible cracks.
- **That nothing else came out elsewhere.** An earlier search by eye and by colour looked for new water within about 80 km and found only this place. It isn't part of this code, and channels under about 60 m wide could be missed.

## Sources and credits

| Data | Used for | Terms and credit |
|---|---|---|
| Sentinel-2 L2A, read through Earth Search on AWS | Pictures, river dates, bare-rock map | Free, full and open Copernicus terms. Contains modified Copernicus Sentinel data 2017 to 2026 |
| ArcticDEM strips, s2s041 and s2s042 | Heights | CC BY 4.0. DEMs provided by the Polar Geospatial Center, from Vantor (formerly Maxar) satellite images |
| ICESat-2 ATL06 | `laser_passes.csv` | Open NASA data, from the National Snow and Ice Data Center. Download needs a free NASA Earthdata login |
| ERA5, through [Open-Meteo](https://open-meteo.com/) | Air temperature | CC BY 4.0. Contains modified Copernicus Climate Change Service information |

The code is under the MIT License. The pictures, tables and text are under CC BY 4.0, with the credits above.
