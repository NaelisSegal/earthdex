# The ring that returns to Lake Karakul: code and data

These programs measure a ring about 8 km wide that has come back to nearly the same place in the ice of Lake Karakul, Tajikistan, and compare its marks in winter and spring. Everything is free and needs no login.

## Run it

Python 3.11 or later.

```bash
python -m pip install -r requirements.txt
python reproduce.py    # every measured number in the entry, about a minute
python pictures.py     # the pictures, about a minute, into a folder called pictures
```

It reads small windows from public files, at most 4 at a time, and keeps about 70 MB in a `cache` folder beside the code, or in the folder named by `KARAKUL_CACHE`. Delete it when you're done.

## Files

| File | What it is |
|---|---|
| `reproduce.py` | Runs the next four programs and prints every measured number |
| `count_scores.py` | Counts the blind scores |
| `ring_size.py` | Size and middle of the ring, and the widest circle that fits in the basin |
| `same_marks.py` | Whether December's marks come back in spring |
| `drift.py` | How the floes were moving on 8 December 2024 |
| `pictures.py` | `ring-1991.webp`, `ring-2024.webp`, `december-2024.webp`, `seven-winters.webp`, and `days.png` for judging by eye |
| `common.py` | Reading of the satellite files |
| `blind_scores.csv` | The 447 scores, with the date, place and name of each picture |
| `ring_edges.csv` | The ring's outer edges, read by eye, in metres on UTM zone 43 north |
| `pictures_used.csv` | The satellite pictures used for everything but the scores |
| `ring_sizes.csv`, `same_marks.csv` | Tables written by the programs |
| `expected_output.txt` | What `reproduce.py` printed on 2 January 2027 |

## Results

| | Result |
|---|---|
| Blind scores, western basin | 12 clear rings and 31 partial in 165 usable pictures |
| Blind scores, the lake's eastern basin and three other lakes | 0 clear rings and 5 partial in 160 usable pictures |
| Winters with a clear ring | 8 by the blind scores. The entry counts 7, because 2021-22 was weak on a closer look |
| Size in seven winters | 7.5 to 8.4 km west to east, 6.7 to 9.7 km north to south |
| Average middle | 39.040 N, 73.352 E. Every winter is within 0.7 km of it |
| 25 December 2024, by brightness and not by eye | 8.2 by 7.9 km, 50 square km in all, 35 of it dark |
| Widest circle in the western basin | 9.6 km, with its middle 0.6 km from the ring's |
| 25 December 2024 against 7 May 2025 | match -0.63, best with no slide. Below 0 means pale and dark are swapped |
| 30 December 2000 against 7 May 2001 | match +0.57, best with no slide |
| 13 December 2014 against 12 April 2015 | no clear match (+0.18) |
| Pictures from different winters | -0.07 to +0.32, best somewhere else |
| Floes on 8 December 2024 | 38 cm/s to the north-north-east, turning anticlockwise at 8 in 100,000 per second (range 4 to 10) |

Distances are measured on UTM zone 43 north, which keeps lengths at the lake true to within 0.02%.

## How the blind scoring was done

The pictures were scored by eye, by an AI model (Claude) that already knew about the ring. To keep that fair, the rule was written before any picture was opened:

- **Clear ring:** a band, brighter or darker than both its inside and its outside, that closes round at least three quarters of a circle. It is 2 to 10 km across and no more than 1.5 times longer than wide.
- **Partial:** a third to three quarters of such a circle, or a round patch with a sharp edge but no band.
- **None:** ice or snow with no such shape. Bands that follow the shore and single cracks don't count.

Each picture was 13 km wide and cut to the same outline, so the shore didn't give the lake away. They were turned or flipped at random and shuffled, with no dates or places. The winter's best score counts.

**Limits:** the scorer knew what was being looked for. The western basin got more pictures than the other places. Some of the other lakes filled less of the outline. The display was changed once, after 72 pictures, and then everything was shuffled and scored again. The winter of 2026-27 had only just begun and isn't counted.

The scoring itself can't be rerun by these programs. They only count the scores.

## By eye, not by program

- **The edges of the ring.** They are good to about 0.4 km. The ring of April 2000 looks a little different from the others: a round pale disc inside a broad dark band.
- **The days of December 2024.** Run `pictures.py` and open `days.png`. Floes on the 8th, a raft on the 10th, frozen over on the 13th, a faint ring on the 18th and a plain one on the 23rd.
- **The raft of 15 December 2026.** It is in `days.png` too. On 20 December, through haze, a pale round patch seems to lie a few km farther north-west, so the ice may have moved before it set. Each square there is 14 km wide with north up.

## What this can't show

- **What gathers the floes.** The drift on 8 December 2024 is one morning. Most of it was straight, and wind alone could explain it.
- **Why the ring is dark.** Wind may have swept snow off it, or water may have soaked the snow. We have no ice thickness.
- **Where the lake is deepest.** We found no open depth map to compare with the ring.
- **That winters without a ring had none.** Snow and cloud hide the ice, and there are few pictures from before 2000.

## Sources and credits

| Data | Used for | Terms and credit |
|---|---|---|
| Landsat 5, 7, 8 and 9, Collection 2 Level 2, read through Microsoft's Planetary Computer | Scores, sizes, matches, drift | Public domain. Landsat images courtesy of the U.S. Geological Survey |
| Sentinel-2 L2A, read through Earth Search on AWS | The same, and the shore | Free, full and open Copernicus terms. Contains modified Copernicus Sentinel data 2018 to 2026 |

The code is under the MIT License. The pictures, tables and text are under CC BY 4.0, with the credits above.
