# Greater Adelaide's SA1s with their 2021 residents: ABS ASGS Edition 3 mesh blocks of Greater Adelaide (gccsa 4GADE),
# their 2021 Census usual residents (ABS 2021 Census Mesh Block Counts, as a CSV with mb_code and persons) summed to SA1,
# the mesh blocks dissolved into their SA1 and the outline simplified by 5 m. The mesh blocks file holds the ABS ASGS
# Edition 3 mesh blocks of South Australia with code, sa1_code and gccsa_code columns.
# Writes tables/sa1.geojson and tables/sa1.json under the folder given.
#   python -I prep_sa1.py <out dir> <mesh blocks file> <mesh block counts csv>
import sys, json, csv
from pathlib import Path
import geopandas as gpd
B, FGB, CNT = Path(sys.argv[1]), sys.argv[2], sys.argv[3]
mb = gpd.read_file(FGB)
mb = mb[mb['gccsa_code'] == '4GADE'].copy()
persons = {r['mb_code']: int(r['persons']) for r in csv.DictReader(open(CNT))}
mb['persons'] = mb['code'].map(persons).fillna(0).astype(int)
missing = int((~mb['code'].isin(persons)).sum())
sa1 = mb[['sa1_code', 'persons', 'geometry']].dissolve(by='sa1_code', aggfunc='sum').reset_index()
m = sa1.to_crs(7854)
m['geometry'] = m.geometry.simplify(5).buffer(0)
sa1 = m.to_crs(4326)
sa1['geometry'] = sa1.geometry.set_precision(1e-6)
sa1 = sa1[['sa1_code', 'persons', 'geometry']]
sa1.to_file(B / 'tables/sa1.geojson', driver='GeoJSON')
b = sa1.total_bounds
s = {'mesh_blocks': int(len(mb)), 'mesh_blocks_without_count': missing, 'sa1': int(len(sa1)), 'persons': int(sa1['persons'].sum()),
     'sa1_with_people': int((sa1['persons'] > 0).sum()), 'bounds_swne': [round(b[1], 4), round(b[0], 4), round(b[3], 4), round(b[2], 4)]}
json.dump(s, open(B / 'tables/sa1.json', 'w'), indent=1)
print(s)
