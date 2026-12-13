# The walkable ways of an OpenStreetMap extract (Geofabrik's Australia extract or BBBike's city extract, ODbL), written as the Overpass API would answer
# Plotlay's walkways query (src/core/catchment.js queryWalkways: the same highway types and the same foot and access
# rules, 'out geom'): one JSON array of ways with their node ids, tags and geometry. Overpass was too slow for a whole
# city on the day; the extract gives the same ways in one go.
#   python -I osm_ways.py <extract.osm.pbf> <out.json> [s,w,n,e]
import sys, json, re
import osmium
SRC, OUT = sys.argv[1:3]
BOX = [float(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else None
WALKABLE = {'footway', 'path', 'pedestrian', 'living_street', 'residential', 'service', 'unclassified', 'tertiary', 'tertiary_link', 'secondary', 'secondary_link', 'primary', 'primary_link', 'steps', 'track', 'cycleway', 'corridor', 'road', 'bridleway'}
NO = re.compile(r'^(no|private)$')
KEEP = ('highway', 'service', 'name', 'foot', 'access', 'footway')
out = []
lo = [90, 180, -90, -180]
class H(osmium.SimpleHandler):
    def way(self, w):
        t = w.tags
        if t.get('highway') not in WALKABLE or NO.match(t.get('foot', '')) or NO.match(t.get('access', '')) or t.get('area') == 'yes': return
        try: g = [{'lat': round(n.lat, 7), 'lon': round(n.lon, 7)} for n in w.nodes]
        except osmium.InvalidLocationError: return
        if BOX and not any(BOX[0] <= p['lat'] <= BOX[2] and BOX[1] <= p['lon'] <= BOX[3] for p in g): return
        for p in g: lo[0] = min(lo[0], p['lat']); lo[1] = min(lo[1], p['lon']); lo[2] = max(lo[2], p['lat']); lo[3] = max(lo[3], p['lon'])
        out.append({'type': 'way', 'id': w.id, 'nodes': [n.ref for n in w.nodes], 'tags': {k: t[k] for k in KEEP if k in t}, 'geometry': g})
H().apply_file(SRC, locations=True, idx='flex_mem')
json.dump(out, open(OUT, 'w'), separators=(',', ':'))
print(len(out), 'ways; extent', [round(x, 4) for x in lo])
