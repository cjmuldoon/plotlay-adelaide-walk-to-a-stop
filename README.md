# A walk to a stop in Adelaide: train, tram or bus

How many people in Greater Adelaide live within a 15-minute walk of a train station, a tram stop, a bus stop, or any of them. **Live version, with the video:** [getplotlay.com/showcase/adelaide-walk-to-a-stop](https://www.getplotlay.com/showcase/adelaide-walk-to-a-stop/)

![Every street within a 15-minute walk of Adelaide Metro's train stations, tram stops and bus stops, drawn as lines in Plotlay](visuals/hero_16x9.jpg)

[![Open in Plotlay](https://img.shields.io/badge/Open_in-Plotlay-1d4f91)](https://app.plotlay.io/?example=adelaide-walk-to-a-stop&as=client)

## The numbers

95.7% of Greater Adelaide's 1,386,882 residents (2021 Census) live within a 15-minute walk of a stop. Almost all of that reach is buses: 22% live within a 15-minute walk of a train station or a tram stop.

| Network | Stops | Within 15 minutes | Share | Within 10 minutes | Share |
|---|---:|---:|---:|---:|---:|
| Train stations | 89 | 257,000 | 18.5% | 139,000 | 10.1% |
| Tram stops | 32 | 70,000 | 5% | 44,000 | 3.2% |
| Train or tram | 121 | 305,000 | 22% | 176,000 | 12.7% |
| Bus stops | 4,258 | 1,324,000 | 95.5% | 1,277,000 | 92.1% |
| Any stop | 4,379 | 1,327,000 | 95.7% | 1,282,000 | 92.4% |

People are rounded to the nearest thousand; the exact estimates are in [`data/tables/by_network.csv`](data/tables/by_network.csv).

![The share of Greater Adelaide's residents within a 15-minute walk of each network](visuals/chart-networks.jpg)

![The inner suburbs: streets within the train stations' walks in orange, the tram's in green, over the buses' in blue](visuals/app-inner.jpg)

![Plotlay's map picture of the walks by network, with the big number](visuals/picture_16x9.jpg)

## How it was made

1. **The stops.** Adelaide Metro's GTFS feed (version 1729) read in Plotlay for Wednesday 17 February 2027, 6 am to 2 pm, inside Greater Adelaide. One point for each stop and mode: a railway station's platforms within 300 m and the two sides of a road within 100 m (the same stop name without "- North side" and the like) are one stop. School-only and demand responsive routes are left out.
2. **The people.** `scripts/prep_sa1.py` adds up the ABS 2021 Census Mesh Block Counts (usual residents) to Greater Adelaide's 3,219 SA1s and dissolves the mesh blocks into their SA1s.
3. **The streets.** `scripts/osm_ways.py` takes the walkable ways (streets, footpaths, tracks, steps; not private, not foot=no) from Geofabrik's OpenStreetMap extract for Australia, 14 November 2026, in the Greater Adelaide box.
4. **The walks.** Made in Plotlay with Walking catchments, one for each mode and all together (the Analyse tab in the app, `walking_catchments` with `by: "mode"` through its connector): from every stop of a network at once, 15 minutes at 4.8 km/h (1,200 m) along the streets and paths, a stop joined to the nearest way within 120 m. Each SA1's residents are counted by the share of its streets within the walk. The walks' outlines are the reached streets widened by 25 m either side.
5. **By SA2.** `scripts/sa2.py` adds the SA1s up to SA2s.
6. **The check.** `python scripts/check.py` adds up every SA1's people within each walk and checks them against every number above.

## What's here

| File | What |
|---|---|
| [`data/tables/by_network.csv`](data/tables/by_network.csv) | People within a 10 and 15-minute walk of each network, exact and rounded, with the stops, street km and area |
| [`data/tables/sa1_reach.csv`](data/tables/sa1_reach.csv) | Each SA1: residents, and for each walk and network the share of its streets within the walk (`train_15min_pct`) and its people within it (`train_15min_people`); `all` is any stop |
| [`data/tables/sa2_reach.csv`](data/tables/sa2_reach.csv) | The same added up by SA2, with each SA2's share of its residents (`train_15min_share_pct`) |
| [`data/geometry/stops_by_mode.geojson`](data/geometry/stops_by_mode.geojson) | The stops by mode, with their routes and GTFS stop ids; also as WKT in `stops_by_mode_wkt.csv` |
| [`data/geometry/walk_15min.geojson`](data/geometry/walk_15min.geojson), [`walk_10min.geojson`](data/geometry/walk_10min.geojson) | The walks: one shape per network and one for all three (ODbL, derived from OpenStreetMap) |
| [`data/geometry/sa1.geojson`](data/geometry/sa1.geojson) | The SA1s with the columns of `sa1_reach.csv` |
| [`data/geometry/sa2.topojson`](data/geometry/sa2.topojson) | The SA2s for Power BI's Shape Map |
| [`data/numbers.json`](data/numbers.json) | Every number on the page |
| [`powerbi/README.md`](powerbi/README.md) | Using the tables in Power BI |

## Read it carefully

- A stop counts however often it is served. A stop with two buses a day counts the same as one with a bus every five minutes.
- The walk is from the stop along the streets and paths. It does not include waiting, hills or crossing time.
- Each SA1's people are spread along its streets: the share of its streets within the walk is the share of its people counted. ABS counts are slightly adjusted to protect privacy.
- Regional coaches that stop in Greater Adelaide count as buses. Stops outside Greater Adelaide, and the people beyond it, are not counted.

## Sources

- Stops and timetable: Adelaide Metro General Transit Feed, Department for Infrastructure and Transport, [Data.SA](https://data.sa.gov.au/data/dataset/https-gtfs-adelaidemetro-com-au), CC BY 4.0.
- Residents and areas: Australian Bureau of Statistics, 2021 Census Mesh Block Counts and ASGS Edition 3 mesh blocks, SA1s and SA2s, CC BY 4.0.
- Streets and paths: © OpenStreetMap contributors, ODbL 1.0, through Geofabrik's extract. The walks are derived from them.
- Base map in the pictures: © OpenStreetMap contributors, ODbL, through Protomaps tiles.
- Idea from a map of walks to public transport in Budapest shared on LinkedIn.

Made with [Plotlay](https://www.getplotlay.com). See NOTICE for licences.
