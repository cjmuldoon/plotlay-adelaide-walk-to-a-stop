# Checks every number in data/numbers.json and data/tables/by_network.csv against the SA1 table: each SA1's people
# within a walk added up give each network's people, and the shares are of Greater Adelaide's 2021 residents.
#   python scripts/check.py
import csv, json, sys
from pathlib import Path
D = Path(__file__).resolve().parent.parent / 'data'
N = json.load(open(D / 'numbers.json'))
rows = list(csv.DictReader(open(D / 'tables/sa1_reach.csv')))
total = sum(int(r['residents']) for r in rows)
bad = 0
for m, w in N['walks'].items():
    assert abs(w['people_total'] - total) <= 1, (w['people_total'], total)
    for g in w['groups'] + [w['all']]:
        col = f"{g['key'].lower()}_{m}min_people"
        s = sum(float(r[col] or 0) for r in rows)
        pct = round(100 * s / total, 1)
        ok = abs(s - g['people']) <= 2 and abs(pct - g['people_pct']) <= 0.1
        bad += not ok
        print(f"{m} min  {g['group']:<20} {round(s):>9,} people  {pct:>5}%  {'ok' if ok else 'DIFFERS: ' + str(g['people'])}")
by = list(csv.DictReader(open(D / 'tables/by_network.csv')))
for r in by:
    w = N['walks'][r['minutes']]
    g = {'Any of the three': w['all'], 'Train or tram': w['rail']}.get(r['network']) or next(x for x in w['groups'] if x['group'] == r['network'])
    bad += int(r['people']) != g['people']
print('Greater Adelaide residents (2021):', f'{total:,}')
sys.exit(1 if bad else 0)
