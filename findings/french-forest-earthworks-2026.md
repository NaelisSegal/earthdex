---
id: french-forest-earthworks-2026
name: "116 candidate earthworks under French forests"
batch_count: 116
short_description: "116 unrecorded candidate earthworks found under dense forest canopy in France using public 0.5 m airborne lidar"
claim: >-
  Visual screening of 5,813 km² of bare-earth airborne lidar (selected from 22,070 km² evaluated across northern and central France) identified 116 candidate earthwork and masonry features with no matching entry in the checked historical maps and public heritage registers.
  All 116 entries are candidates by morphology and archival screening only, pending verification against France's non-public Patriarche database and permitted field assessment.
claim_type: new discovery
kind: earthwork
topic: archaeology
subjects:
  - Archaeological areas
  - Temperate deciduous forest
  - Digital elevation/terrain model (DEM)
categories:
  - lidar
  - historical-maps
  - aerial-photography
status: candidate
vouched_by: null

location: withheld
region: "Northern and central France"
country: France

discoverer: "Hassam Gani (@HassamGani)"
discovered_date: "2026-12-19"

viewer: data-plot

images:
  cutout: null
  cutout_label: null
  before: null
  before_label: null
  after: null
  after_label: null
  width_m: null
  figure: null
  figure_caption: null

sketch:
  shape: square
  size_m: 90
  height_m: 1.5
  setting: forest

evidence_commitment:
  - 1be4946012a7eed7e49c568b1a0a34abb6d5152b2ef94b70f61aa981343a835b
  - 6e9be1b253d77cd153c54d712702b6dfa32979ffd725cf43484f6a3bb7001cd3

coords:
  lat_deg: null
  lon_deg: null
  uncertainty_m: null

observed_dates: []

identifiers: []

summary_rows:
  - label: "Candidate earthworks"
    value: "116"
    dim: "16 very high, 67 high, 25 medium-high, 8 medium confidence"
  - label: "Evaluated / visually screened"
    value: "22,070 / 5,813 km²"
    dim: "119 forest zones; 15,477 km² filtered out; 780 km² no data"
  - label: "Audited anomalies"
    value: "246"
    dim: "116 unrecorded, 60 known sites, 59 traps, 11 uncertain"
  - label: "Typical span and canopy"
    value: "~25 to 320 m"
    dim: "median 89% canopy >3 m (range 40–100%)"
  - label: "Checked on the ground"
    value: "No"

viewer_data:
  plot:
    x_label: "Canopy cover above 3 m (%)"
    y_label: "Share of audited group (%)"
    series:
      - label: "Unrecorded candidates (116)"
        points: [[45, 0], [55, 5], [65, 5], [75, 10], [85, 35], [95, 50]]
      - label: "Known sites rediscovered (60)"
        points: [[45, 0], [55, 5], [65, 5], [75, 15], [85, 30], [95, 45]]
      - label: "Rejected non-archaeological traps (58)"
        points: [[45, 5], [55, 5], [65, 10], [75, 15], [85, 35], [95, 35]]

reproduce:
  command: null
  files: []
  repo: null
  data_inputs: "Public IGN France LiDAR HD (0.5 m MNT and classified point clouds), BD ORTHO, Etalab Cadastre, and IGN historical maps and aerial archives. Tile IDs, exact coordinates, and sub-national place names are withheld to protect the sites."

credit:
  observed_by: "IGN France (LiDAR HD and BD ORTHO)"
  measured_by: "Hassam Gani, with Claude (Opus 5.5), Codex (GPT-6.3 Astra), and Gemini (4 Neon)"
  found_by: "Hassam Gani, with Claude (Opus 5.5), Codex (GPT-6.3 Astra), and Gemini (4 Neon)"

data:
  source: "IGN France LiDAR HD (0.5 m MNT and classified point clouds) and BD ORTHO; Etalab Cadastre; IGN historical maps and aerial archives"
  release: "Accessed December 2026"
  license: "Licence Ouverte / Open Licence Etalab 2.0 (IGN and Etalab data, CC BY 4.0 compatible)"
  usage_rules: "Credit IGN France (LiDAR HD and BD ORTHO) and Etalab."

known_check:
  date: "2026-12-29"
  sources:
    - "IGN historical maps: Cassini (1750s), Carte d'État-Major (1820–1866), and SCAN 50 (checked 2026-12-17 to 2026-12-19)"
    - "IGN historical aerial imagery (1950–2024) and Etalab Cadastre (checked 2026-12-17 to 2026-12-19)"
    - "POP/Mérimée, regional CeCaB inventories, Carte archéologique de la Gaule (CAG), and municipal PLU/PLUi DRAC/SRA heritage annexes on Géoportail de l'urbanisme (checked 2026-12-17 to 2026-12-19)"
    - "Earthdex published findings catalog (checked 2026-12-29)"
  result: "Zero matches in checked public registers for the 116 retained candidates. The same blind audit matched 60 known sites, rejected 59 non-archaeological traps, and set aside 11 uncertain anomalies for authority review. France's non-public Patriarche database was not directly queried."

reported_to: "Eight regional DRAC / Service Régional de l'Archéologie (SRA) offices in France, 2026-12-21"
community_contact: null
---

## Plain-language summary
Laser scans flown over French forests see through dense tree canopy to map low banks, ditches, and walls hidden on the forest floor. Screening 5,813 km² of bare-earth scans turned up 116 unrecorded candidate earthworks across 19 départements, spanning rectilinear enclosures, moated platforms, ringworks, mounds, and possible walled courtyards.

## Introduction
Many surviving earthworks in northern and central France lie beneath mature woodland, where aerial photography shows little or nothing. Public 0.5 m airborne lidar from France's national mapping agency (IGN) now makes it possible to inspect wide forested tracts systematically and cross-check anomalies against centuries of maps and public heritage records.

## Methods
Between December 17 and 19, 2026, we evaluated 22,070 km² across 119 forest zones, setting aside 15,477 km² with less than 55% canopy cover or median slopes above 7.5° and 780 km² lacking lidar coverage. Three AI vision agents screened the remaining 5,813 one-square-kilometre sheets (Codex: 2,493; Gemini: 1,907; Claude: 1,413) using multi-directional hillshading, slope, local relief, sky-view openness, modern maps, and parcel lines.

Every flagged anomaly was re-examined at 0.5 m resolution against Cassini maps (1750s), Carte d'État-Major (1820–1866), SCAN 50, historical aerial photographs (1950–2024), cadastral parcels, POP/Mérimée, regional CeCaB inventories, the Carte archéologique de la Gaule, and municipal PLU/PLUi heritage annexes. Of 246 unique audited anomalies, the workflow rediscovered 60 known sites as blind positive controls, rejected 59 forestry, military, post-1750, or natural traps, left 11 uncertain for authority review, and retained 116 unrecorded candidates.

## Results
The 116 candidates lie under dense forest across eight administrative regions and 19 départements (median canopy cover above 3 m is 89%, ranging from 40% to 100%). The chart compares the coarse canopy-cover distribution of the 116 unrecorded candidates, the 60 rediscovered known sites, and the 58 rejected traps that have recorded canopy measurements. Confidence tiers comprise 16 very high, 67 high, 25 medium-high, and 8 medium entries; morphologies include 79 rectilinear or polygonal enclosures, 18 moated platforms, 7 circular or ringwork features, 6 mounds or mottes, and 6 walled or masonry-like complexes. Spans extracted from audit notes range from roughly 25 m to 320 m.

Exact coordinates, sub-national place names, raw images, and per-site tables are withheld to deter looting and illicit metal-detecting. Sealed fingerprints of the two private coordinate files (CSV and GeoJSON) are recorded in the metadata above.

## Discussion
All 116 features remain candidates by shape and archival screening only. Forestry enclosures, old drainage, quarrying, or undocumented modern works can mimic older earthworks, and no synthetic-target calibration was run to estimate false negatives across all zones. The non-public Patriarche database has not yet been queried.

The private coordinate files were sent to the eight regional archaeology offices (DRAC/SRA) covering the survey area on December 21, 2026, the same day the public overview was published. Please do not search for, visit, metal-detect, or dig at any location.

Links: [Beneath the Trees](https://beneath-the-trees.vercel.app/), [hassamgani.com](https://hassamgani.com/), [original X thread](https://x.com/HassamAbdulGani/status/2135050162708123857), and [@HassamAbdulGani on X](https://x.com/HassamAbdulGani).
