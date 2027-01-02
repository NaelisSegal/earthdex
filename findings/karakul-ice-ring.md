---
id: karakul-ice-ring
name: "The ring that returns to Lake Karakul"
batch_count: null
short_description: "In winter, a ring 8 km wide can appear in the ice of Lake Karakul, always in the same place"
claim: >-
  A ring about 8 km wide was clear in the ice of Lake Karakul, Tajikistan, in seven winters between 1989 and 2025, each time centred
  within 0.7 km of 39.040° N, 73.352° E. In December 2024 it was made while the lake froze. Its cause is not shown.
claim_type: new discovery
kind: ice-change
topic: hydrology
subjects:
  - Lake ice (Terrestrial hydrosphere)
  - Ice motion (Terrestrial hydrosphere)
categories:
  - satellite-imagery
  - multispectral
status: multi-source
vouched_by: null

location: public
region: "Lake Karakul, Pamir mountains, Tajikistan"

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
  width_m: 14000
  figure: null
  figures:
    - label: "The ring in 2024"
      detail: "Sentinel-2, 2024-12-25, natural colour"
      src: "findings/assets/karakul-ice-ring/ring-2024.webp"
    - label: "The ring in 1991"
      detail: "Landsat 5, 1991-12-30, near-infrared"
      src: "findings/assets/karakul-ice-ring/ring-1991.webp"
  figure_caption: "The same place, 33 years apart. Look for the dark band round a pale middle, just left of the centre. Each picture is 14 km wide with north up, and is brightened on its own, so compare shapes and not shades. The black area at the lower right in 1991 is land. Contains modified Copernicus Sentinel data 2024. Landsat image courtesy of the U.S. Geological Survey."

# The average middle of the ring in the seven winters
coords:
  lat_deg: 39.040
  lon_deg: 73.352
  uncertainty_m: 700

observed_dates: ["1989-12-24", "1991-12-30", "2000-04-10", "2000-12-30", "2001-05-07", "2014-12-13", "2015-04-12", "2022-12-24", "2024-12-08", "2024-12-10", "2024-12-13", "2024-12-18", "2024-12-23", "2024-12-25", "2025-05-07", "2026-12-15", "2026-12-20"]

identifiers: []

summary_rows:
  - label: "Width of the ring"
    value: "8"
    dim: "km (7.5 to 8.4, west to east)"
  - label: "Winters with a clear ring"
    value: "7"
    dim: "of 38, 1988-89 to 2025-26"
  - label: "Farthest from the average place"
    value: "0.7"
    dim: "km"

viewer_data:
  highlights:
    - label: "The ring"
      note: "A dark band, up to about 3 km wide."
      boxes:
        The ring in 2024: [[17, 20, 58, 58]]
        The ring in 1991: [[19, 22, 56, 59]]
    - label: "The pale middle"
      boxes:
        The ring in 2024: [[30, 30, 26, 28]]
        The ring in 1991: [[21, 29, 33, 38]]
    - label: "Dark ice that isn't part of the ring"
      doubtful: true
      boxes:
        The ring in 2024: [[3, 78, 14, 20]]

reproduce:
  command: "python3 findings/code/karakul-ice-ring/reproduce.py"
  files:
    - path: findings/code/karakul-ice-ring/README.md
      label: How to run it, results, limits and credits
    - path: findings/code/karakul-ice-ring/reproduce.py
      label: Prints every measured number
    - path: findings/code/karakul-ice-ring/count_scores.py
      label: Counts the blind scores
    - path: findings/code/karakul-ice-ring/ring_size.py
      label: Size and place of the ring, and the room in the basin
    - path: findings/code/karakul-ice-ring/same_marks.py
      label: Whether December's marks come back in spring
    - path: findings/code/karakul-ice-ring/drift.py
      label: How the floes were moving on December 8, 2024
    - path: findings/code/karakul-ice-ring/pictures.py
      label: Makes the pictures, and a sheet of days for judging by eye
    - path: findings/code/karakul-ice-ring/common.py
      label: Reading of the satellite files
    - path: findings/code/karakul-ice-ring/requirements.txt
      label: Python packages needed
    - path: findings/code/karakul-ice-ring/blind_scores.csv
      label: The 447 blind scores
    - path: findings/code/karakul-ice-ring/ring_edges.csv
      label: Edges of the ring, read by eye
    - path: findings/code/karakul-ice-ring/pictures_used.csv
      label: The satellite pictures used
    - path: findings/code/karakul-ice-ring/ring_sizes.csv
      label: Size and middle of the ring in each winter
    - path: findings/code/karakul-ice-ring/same_marks.csv
      label: How well pairs of pictures match
    - path: findings/code/karakul-ice-ring/expected_output.txt
      label: Output on 2027-01-02
  repo: null
  data_inputs: "Landsat Collection 2 Level 2 and Sentinel-2 L2A, read by the scripts without a login"

credit:
  observed_by: "NASA/USGS Landsat 5, 7, 8 and 9, Copernicus Sentinel-2"
  measured_by: "Claude (Anthropic AI model), directed by @NaelisSegal"
  found_by: "@NaelisSegal with Claude (Anthropic AI model)"

data:
  source: "Landsat Collection 2 Level 2 through Microsoft Planetary Computer, Sentinel-2 L2A through Earth Search"
  release: "Accessed 2027-01-02"
  license: "Landsat: public domain. Sentinel: free, full and open Copernicus terms"
  usage_rules: "Credit 'Landsat images courtesy of the U.S. Geological Survey' and 'Contains modified Copernicus Sentinel data 2018 to 2026'"

known_check:
  date: "2027-01-02"
  sources:
    - "Web searches in English and Russian"
    - "Crossref"
    - "Earthdex"
    - "Kouraev and others 2021, on Baikal's rings (doi:10.5194/tc-15-4501-2021)"
    - "Granin and others 2022, on Baikal's rings, in Russian (doi:10.1134/S0097807822020075)"
    - "Kouraev and others 2019 (doi:10.1002/lno.11338), full text searched for Karakul"
    - "Kouraev and others 2016 and 2025 (doi:10.1002/lno.10268, doi:10.1002/lno.12786), summaries only"
    - "NASA Earth Observatory, Frozen Karakul Lake, 2019"
  result: "No earlier report of a ring on Karakul found. The papers give three lakes with rings: Baikal, Khovsgol and Teletskoye. Granin and others say the 2016 and 2019 papers also cover rings made at freeze-up on Baikal, but the 2016 paper could not be opened in full. Not searched: Tajik, Chinese and German sources."

reported_to: "not yet"
community_contact: null
---

## Plain-language summary
In winter, a ring about 8 km wide can appear in the ice of Lake Karakul, high in the mountains of Tajikistan. We looked at 38 winters and saw it clearly in seven, always in nearly the same place. We don't know why it forms there, or whether it forms every winter and is often hidden.

## Introduction
When a lake freezes, wind and water push the loose ice about, so you'd expect a different pattern every winter. But on Karakul a large ring keeps coming back to one place, even though years can pass without a clear one being seen. It forms in the middle of the lake's western half, which is a deep, rounded basin.

## Methods
We looked at satellite pictures (Landsat and Sentinel-2) from the winters of 1988-89 to 2025-26. To test our eyes, we hid the dates and places of 447 small pictures and scored each one for a ring. They showed this basin, the lake's eastern basin and three other lakes. Then we measured the ring in one picture from each clear winter.

![Six pictures of the same place: loose floes, a raft, the frozen lake, the ring, and the same marks in May without and with an outline](https://github.com/dexes-org/earthdex/blob/main/findings/assets/karakul-ice-ring/december-2024.webp?raw=true)

*How the ring was made in December 2024, and how it came back in May 2025. In May the shades are swapped: the middle is dark and the ring is pale. The last picture has December's ring drawn on, to show where to look.*

## Results
- **Winters:** the ring was clear in 1989-90, 1991-92, 1999-2000, 2000-01, 2014-15, 2022-23 and 2024-25. Of the other 31 winters, 13 showed part of a ring, 15 showed none, two couldn't be judged and one is doubtful. Snow and cloud can hide a ring, and five of the 15 winters without one had only one or two usable pictures. But four had six or more, and still showed nothing.
- **Other places:** we scored a clear ring in 12 of 165 usable pictures of the western basin, and in none of 160 from the eastern basin and the other lakes.
- **Size:** 7.5 to 8.4 km from west to east and 6.7 to 9.7 km from north to south, by eye, to about 0.4 km.
- **Place:** its middle was always within 0.7 km of the average spot.
- **How it was made:** on December 8, 2024 there were loose pieces of ice, called floes. By December 10 many had joined into one big floating plate of ice, a raft, in the middle. By December 13 the lake had frozen over, and by December 23 a dark ring was plain to see.
- **Spring:** on May 7, 2025 the same marks showed again in the same place. The marks of December 2000 also came back in May 2001. Those of December 2014 didn't clearly return.

![The ring in seven winters, each shown without and with an outline, and the whole lake](https://github.com/dexes-org/earthdex/blob/main/findings/assets/karakul-ice-ring/seven-winters.webp?raw=true)

*The seven winters. Under each picture is the same one with the ring's outer edge drawn on. It is easiest to see in 1991 and 2024, and hardest in 1989 and 2015. The black stripes in 2015 are gaps left by a fault in the satellite. Bottom right: the whole lake, with a square round the area in the other pictures.*

## Discussion
We think the ring is made as the lake freezes. In December 2024 we could follow it step by step: loose floes gathered into a raft, and the ice that closed round the raft became the ring. The same marks were still there in spring. Other winters probably work the same way, but we haven't followed them this closely.

Why does it form there? We don't know yet, but we can think of three possible reasons:

- **The shape of the lake.** The lake's western half is deep and rounded, and the ring sits in the middle of it, nearly filling it. The last loose floes may simply end up there as the rest of the lake freezes.
- **A slow whirl in the water.** This could gather the floes together. On December 8, 2024 they were turning slightly anticlockwise, but that is only one morning.
- **The wind.** It could push the floes together.

We also don't know why the ring is darker than the ice around it.

Giant rings are known in the ice of three other lakes: Baikal, Khovsgol and Teletskoye. [Alexei Kouraev and colleagues](https://doi.org/10.5194/tc-15-4501-2021) link them to whirls of warmer water that melt the ice from below, and they mostly show in spring. Karakul's ring seems different, because it is made at freeze-up. Some rings on Baikal are [made at freeze-up too](https://doi.org/10.1134/S0097807822020075), perhaps by currents that the wind sets off. We found no earlier report of a ring on Karakul.

**What would settle it:** measuring the water's temperature and currents under the ice.

**A test anyone can watch:** on December 15, 2026 a round raft about 4 km wide sat at the same spot. Cloud and snow then hid it, so it may have moved before it froze in, and a picture from December 23 showed no ring. If it stayed, a ring may show there in April or May 2027, in the free pictures on the [Copernicus Browser](https://browser.dataspace.copernicus.eu/).
