# Greater Adelaide's SA2s (ABS ASGS Edition 3) with the people within each walk: tables/sa1_reach.csv (made in Plotlay)
# added up by SA2 (an SA1 code is its SA2's code and two more digits). Writes tables/sa2_reach.csv and tables/sa2.geojson
# (outlines simplified by 20 m, for Power BI's Shape Map).
#   python -I sa2.py <folder with tables/> <ABS ASGS Edition 3 SA2s file, with code, name and gccsa_code>
import sys, csv
from pathlib import Path
import geopandas as gpd
import pandas as pd
B, FGB = Path(sys.argv[1]), sys.argv[2]
r = pd.read_csv(B / 'tables/sa1_reach.csv', dtype={'sa1_code': str})
r['sa2_code'] = r['sa1_code'].str[:9]
ppl = [c for c in r.columns if c.endswith('_people')]
g = r.groupby('sa2_code')[['residents'] + ppl].sum().reset_index()
sa2 = gpd.read_file(FGB)
sa2 = sa2[sa2['gccsa_code'] == '4GADE'][['code', 'name', 'geometry']].rename(columns={'code': 'sa2_code', 'name': 'sa2_name'})
g = sa2[['sa2_code', 'sa2_name']].merge(g, on='sa2_code', how='left').fillna(0)
for c in ppl:
    g[c] = g[c].round(1)
    g[c.replace('_people', '_share_pct')] = (100 * g[c] / g['residents']).where(g['residents'] > 0).round(1)
g['residents'] = g['residents'].astype(int)
g.to_csv(B / 'tables/sa2_reach.csv', index=False)
m = sa2.to_crs(7854); m['geometry'] = m.geometry.simplify(20).buffer(0)
out = m.to_crs(4326); out['geometry'] = out.geometry.set_precision(1e-5)
out.to_file(B / 'tables/sa2.geojson', driver='GeoJSON')
print(len(g), 'SA2s', int(g['residents'].sum()), 'residents;', round(g['all_15min_people'].sum()), 'within 15 minutes of any stop')
