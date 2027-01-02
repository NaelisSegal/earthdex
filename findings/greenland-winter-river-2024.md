---
id: greenland-winter-river-2024
name: "A river in the March cold, north-east Greenland"
batch_count: null
short_description: "In March 2024 a river ran over a frozen plain in Greenland while an ice-held lake 55 km away sank by up to 190 m"
claim: >-
  An ice-dammed lake in north-east Greenland (76.79° N, 25.33° W) sank by up to 190 m in late March and early April 2024, a fall of
  about 1.6 cubic km, with daily average air temperatures of -26 to -13 °C. From March 24 a river ran over a frozen plain 55 km to the east.
  That it was the lake's water is inferred, not shown.
claim_type: change detection
kind: flood
topic: hydrology
subjects:
  - Ice-dammed lakes (Land surface)
  - Floods (Natural hazards)
categories:
  - satellite-imagery
  - elevation-models
  - lidar
status: multi-source
vouched_by: null

location: public
region: "North-east Greenland"

discoverer: "Naelis (@NaelisSegal)"
discovered_date: "2027-01-02"

viewer: figure

images:
  cutout: null
  cutout_label: null
  before: null
  before_label: null
  after: null
  after_label: null
  width_m: 10000
  figure: null
  figures:
    - label: "The river"
      detail: "Sentinel-2, 2024-03-31, 14:30 UTC"
      src: "findings/assets/greenland-winter-river-2024/river.webp"
    - label: "The lake, 55 km west"
      detail: "Sentinel-2, 2024-03-31, 15:20 UTC"
      src: "findings/assets/greenland-winter-river-2024/lake.webp"
  figure_caption: "The same afternoon, 55 km apart. The lake is under ice and snow: it is the smooth, pale ground between the dark mountains, with cracks on its right side. Each picture is 10 km wide with north up, and is brightened on its own, so compare shapes and not shades. Contains modified Copernicus Sentinel data 2024."

# The middle of the area that sank
coords:
  lat_deg: 76.789
  lon_deg: -25.33
  uncertainty_m: 500

observed_dates: ["2012-05-08", "2021-05-07", "2023-06-02", "2024-02-16", "2024-03-16", "2024-03-23", "2024-03-24", "2024-03-26", "2024-03-27", "2024-03-31", "2024-04-01", "2024-04-04", "2024-04-09", "2024-07-03", "2025-05-09"]

identifiers:
  - "GEUS ice-marginal lake inventory lake_id 105"

summary_rows:
  - label: "Deepest fall of the lake's surface"
    value: "190"
    dim: "m"
  - label: "Volume of the fall"
    value: "1.6"
    dim: "km³ (± 0.1)"
  - label: "Area that sank"
    value: "18"
    dim: "km²"
  - label: "River seen"
    value: "Mar 24 to early Apr, 2024"
    dim: ""
  - label: "From the lake to the river"
    value: "55"
    dim: "km"

viewer_data:
  highlights:
    - label: "The river"
      note: "This ground was dry on March 23."
      boxes:
        The river: [[36, 12, 57, 30], [0, 38, 37, 27], [37, 43, 56, 11]]
    - label: "Cracks round the sunken ice"
      note: "A thin crack was first seen on March 27."
      boxes:
        The lake, 55 km west: [[74, 23, 14, 30]]
    - label: "Shadow, not water"
      note: "The low sun is in the south, so steep slopes shade the ground north of them."
      boxes:
        The lake, 55 km west: [[32, 40, 33, 15], [17, 60, 18, 7]]
        The river: [[74, 53, 15, 10], [67, 84, 23, 15]]

reproduce:
  command: "python3 findings/code/greenland-winter-river-2024/reproduce.py"
  files:
    - path: findings/code/greenland-winter-river-2024/README.md
      label: How to run it, results, limits and credits
    - path: findings/code/greenland-winter-river-2024/reproduce.py
      label: Prints every measured number
    - path: findings/code/greenland-winter-river-2024/lake_fall.py
      label: Area, depth and volume of the fall, and the rise before it
    - path: findings/code/greenland-winter-river-2024/river_days.py
      label: How dark the river's bed was in each picture
    - path: findings/code/greenland-winter-river-2024/temperature.py
      label: Air temperature at the lake, from a weather model
    - path: findings/code/greenland-winter-river-2024/pictures.py
      label: Makes the pictures, and the lake day by day
    - path: findings/code/greenland-winter-river-2024/common.py
      label: Reading of the satellite files
    - path: findings/code/greenland-winter-river-2024/requirements.txt
      label: Python packages needed
    - path: findings/code/greenland-winter-river-2024/strips.csv
      label: The height maps used
    - path: findings/code/greenland-winter-river-2024/pictures_used.csv
      label: The pictures used for the river
    - path: findings/code/greenland-winter-river-2024/lake_fall.csv
      label: The fall, in three pairs of height maps
    - path: findings/code/greenland-winter-river-2024/lake_levels.csv
      label: Level of the lake ice since 2012
    - path: findings/code/greenland-winter-river-2024/laser_passes.csv
      label: Laser heights, 2018 to 2024 (rebuilding them needs a free NASA login)
    - path: findings/code/greenland-winter-river-2024/river_days.csv
      label: The river day by day, and the same bed in other years
    - path: findings/code/greenland-winter-river-2024/temperature.csv
      label: Daily temperature at the lake
    - path: findings/code/greenland-winter-river-2024/expected_output.txt
      label: Output on 2027-01-02
  repo: null
  data_inputs: "ArcticDEM strips, Sentinel-2 L2A and ERA5, all read by the scripts without a login. ICESat-2 ATL06 is included as a small table"

credit:
  observed_by: "Copernicus Sentinel-2, NASA ICESat-2, NASA/USGS Landsat 9, WorldView satellites via ArcticDEM"
  measured_by: "Claude (Anthropic AI model), directed by @NaelisSegal"
  found_by: "@NaelisSegal with Claude (Anthropic AI model)"

data:
  source: "Sentinel-2 L2A, ArcticDEM strips s2s041 and s2s042, ICESat-2 ATL06, Landsat 9, ERA5 through Open-Meteo"
  release: "Accessed 2027-01-02"
  license: "Sentinel: free, full and open Copernicus terms. ArcticDEM: CC BY 4.0. ICESat-2 and Landsat: public domain. ERA5 through Open-Meteo: CC BY 4.0"
  usage_rules: "Credit 'Contains modified Copernicus Sentinel data 2017 to 2026', 'DEMs provided by the Polar Geospatial Center', NASA, USGS, and 'Contains modified Copernicus Climate Change Service information'"

known_check:
  date: "2027-01-02"
  sources:
    - "Web searches in English"
    - "Earthdex"
    - "GEUS ice-marginal lake inventory, 2016 to 2025 (doi:10.22008/FK2/MBKW9N)"
    - "List of 541 Greenland lake floods, 2008 to 2022 (doi:10.1038/s43247-024-01522-4)"
    - "World glacial lake flood database, July 2026 version"
    - "EGU26-18261 conference abstract (doi:10.5194/egusphere-egu26-18261), only as described in the coleski entry on Earthdex"
  result: "No published report found. The GEUS inventory lists the lake as number 105, without a name and not as a flood lake. EGU26-18261 surveys Greenland lake floods from 2016 to 2025 and doesn't name its lakes, so it may include this one. Not searched: Danish sources, conference talks beyond that one, and earthquake-station records."

reported_to: "not yet"
community_contact: null
---

## Plain-language summary
In late March 2024 a river ran for over a week across a frozen plain in north-east Greenland, in air far below freezing. In the same days a lake 55 km away, held in by ice, sank by up to 190 m.

## Introduction
In March, north-east Greenland is deep in winter and its rivers are frozen. But satellite pictures from March 2024 show a river appearing on a snowy plain and running for over a week. The water very probably came from a lake 55 km away.

Some lakes in Greenland are held in place by glaciers. Now and then the water finds a way out under the ice, and the lake drains.

## Methods
We looked at satellite pictures (Sentinel-2) of the plain and the lake from March and April 2024, and of the plain in the same weeks of other years. Height maps (ArcticDEM) and laser heights (ICESat-2) show how far the lake's surface fell.

![The lake and the plain on March 23, 2024, before the lake cracked and before the river ran](https://github.com/dexes-org/earthdex/blob/main/findings/assets/greenland-winter-river-2024/before.webp?raw=true)

*The same two places on March 23, 2024. The lake's ice was whole and the plain was dry.*

## Results
- **Lake:** still full on March 16, 2024. The first crack showed on March 27, and the fall had nearly stopped by April 3 to 5. About 18 km² sank, and the volume of the fall was 1.6 km³, give or take 0.1. Most of the ice that sank was the floating end of a glacier, which goes down with the water under it.
- **River:** the plain was dry on March 23 and had water on March 24. The river was widest around March 29 to 31 and shrinking by April 1. By April 4 to 9 it looked drained or frozen, leaving dark traces.
- **Water, not shadow:** the dark bands follow low channels that were bright with snow the day before, under the same low sun.
- **Other years:** no river in one clear picture from late March or early April of each other year from 2017 to 2026.
- **Cold:** a weather model gives daily averages of -26 to -13 °C at the lake during the fall.
- **Before:** the lake's surface had risen about 0.9 m a year from 2012 to 2023.

![Map of the lake and the river, with the glacier that runs between them](https://github.com/dexes-org/earthdex/blob/main/findings/assets/greenland-winter-river-2024/map.webp?raw=true)

*The lake, the river and the glacier between them, April 1, 2024. The squares are the two pictures above.*

## Discussion
We think the river was the lake's water. A glacier runs from the lake to the plain, and the river ran in the same days that the lake was sinking. But nothing shows the water on its way under the ice, so we can't be certain.

The river started about three days before the first crack showed in the lake's ice. The lake may already have been leaking by then.

We don't know why it drained when it did. The lake has no name, and the Danish and Greenland geological survey (GEUS) lists it without any flood. Other lakes in Greenland are [known to have drained in winter](https://doi.org/10.1038/s41598-017-07960-9). We found no published report of this one.

**What would settle it:** records from earthquake stations, which can pick up water rushing under a glacier, for March 23 to April 5, 2024.
