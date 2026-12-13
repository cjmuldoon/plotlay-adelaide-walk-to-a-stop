# The walks in Power BI

Two tables and one map file:

- `data/tables/sa2_reach.csv`: one row per SA2 of Greater Adelaide (112): `sa2_code`, `sa2_name`, `residents` (2021 Census), and for each walk (10 and 15 minutes) and network (`train`, `tram`, `bus`, `all` for any stop) the people within the walk (`train_15min_people`) and their share of the residents (`train_15min_share_pct`).
- `data/tables/sa1_reach.csv`: the same by SA1 (3,219 of them), with each SA1's share of its streets within each walk (`train_15min_pct`) in place of the share of residents.
- `data/geometry/sa2.topojson`: the SA2s for the Shape Map, keyed by `sa2_code`.

## Load it

1. **Get data, Text/CSV**, pick `data/tables/sa2_reach.csv` (or **Get data, Web** with `https://raw.githubusercontent.com/cjmuldoon/plotlay-adelaide-walk-to-a-stop/main/data/tables/sa2_reach.csv`). In Power Query set `sa2_code` to Text and the people and share columns to Decimal number.
2. Add a **Shape Map** visual. In **Format visual, Visual, Map settings**, set **Map type** to **Custom map** and add `data/geometry/sa2.topojson`. Put `sa2_code` in Location and a share column in Color saturation.

## Measures

Shares must be worked out from the people, never averaged across areas:

```
Residents = SUM ( sa2_reach[residents] )
Within 15 min of a train station = SUM ( sa2_reach[train_15min_people] )
Share within 15 min of a train station = DIVIDE ( [Within 15 min of a train station], [Residents] )
Share within 15 min of any stop = DIVIDE ( SUM ( sa2_reach[all_15min_people] ), [Residents] )
```

With no filter, `Residents` reads 1,386,882, `Share within 15 min of a train station` reads 18.5% and `Share within 15 min of any stop` 95.7%.

## The stops and the walks

`data/geometry/stops_by_mode_wkt.csv` has every stop as WKT with its mode, for the **Azure Maps** visual (Legend `mode`). The walks themselves are in `data/geometry/walk_15min.geojson` and `walk_10min.geojson`; they are derived from OpenStreetMap and shared under the ODbL.
