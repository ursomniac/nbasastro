#!/usr/bin/env python3
"""
make_catalog.py - rebuild scripts/explorer/catalog.json and data/ae_sky.json from their sources.

You rarely need this: only to pick up a new release of OpenNGC. Day to day, run scripts/update_explorer.py.

Sources (downloaded into the folder you name):
  OpenNGC, CC BY-SA 4.0   https://github.com/mattiaverga/OpenNGC       NGC.csv, addendum.csv
  d3-celestial, BSD       https://github.com/ofrohn/d3-celestial       stars, star names, constellation figures

Usage: python scripts/explorer/make_catalog.py <download-folder>
"""
import csv, json, re, sys, urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
N = 'https://raw.githubusercontent.com/mattiaverga/OpenNGC/master/database_files/'
D = 'https://raw.githubusercontent.com/ofrohn/d3-celestial/master/data/'
FILES = {'NGC.csv': N, 'addendum.csv': N, 'stars.8.json': D, 'starnames.json': D, 'constellations.json': D, 'constellations.lines.json': D}


def deg(s, hours=False):
    sign = -1 if s.strip().startswith('-') else 1
    p = [abs(float(x)) for x in s.split(':')]
    return round(sign * (p[0] + p[1] / 60 + p[2] / 3600) * (15 if hours else 1), 3)


def main():
    src = Path(sys.argv[1]); src.mkdir(parents=True, exist_ok=True)
    for f, base in FILES.items():
        if not (src / f).exists():
            urllib.request.urlretrieve(base + f, src / f)
    load = lambda f: json.loads((src / f).read_text(encoding='utf-8'))
    rows = [r for f in ('NGC.csv', 'addendum.csv') for r in csv.DictReader(open(src / f, encoding='utf-8'), delimiter=';')]
    dso, index = {}, {}
    for r in rows:
        if r['Type'] == 'NonEx':
            continue
        if r['Type'] == 'Dup':
            m = re.match(r'(\d+)(\w*)', r['NGC'] or r['IC'])
            n = m and '%s%04d%s' % ('NGC' if r['NGC'] else 'IC', int(m[1]), m[2])
            if n: index[r['Name']] = n
            continue
        o = {'t': r['Type'], 'c': {'Se1': 'Ser', 'Se2': 'Ser'}.get(r['Const'], r['Const']), 'p': [deg(r['RA'], True), deg(r['Dec'])]}
        if r['V-Mag']: o['m'] = round(float(r['V-Mag']), 1)
        if r['MajAx']: o['s'] = round(float(r['MajAx']), 1)
        if r['Common names']: o['n'] = r['Common names'].split(',')
        dso[r['Name']] = o
        if r['M']: index['M%d' % int(re.sub(r'\D', '', r['M']))] = r['Name']
        for i in [r['Name']] + (r['Identifiers'] or '').split(','):
            m = re.match(r'(C|M|Mel|HCG|B|Cl|SH 2-|LBN|PGC|UGC) ?0*(\d+)$', i.strip())
            if m: index.setdefault(m[1].replace('SH 2-', 'Sh2-') + m[2], r['Name'])
    pos = {str(f['id']): f for f in load('stars.8.json')['features']}
    stars = {}
    for i, v in load('starnames.json').items():
        if i not in pos or not v.get('c'): continue
        c = pos[i]['geometry']['coordinates']
        rec = [i, v['c'], round(c[0] % 360, 3), round(c[1], 3), round(float(pos[i]['properties']['mag']), 1)]
        for q in ([v['name']] if v.get('name') else []) + [v[k] + ' ' + v['c'] for k in ('bayer', 'flam', 'var') if v.get(k)]:
            stars.setdefault(q.lower(), rec)
    con = load('constellations.json')['features']
    (HERE / 'catalog.json').write_text(json.dumps({'dso': dso, 'index': index, 'stars': stars, 'con': {f['id'][:3]: f['properties']['name'] for f in con}}, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    low = -48  # nothing below this rises at 42.7 N
    r1 = lambda p: [round(p[0] % 360, 1), round(p[1], 1)]
    lines = [[r1(p) for p in l] for f in load('constellations.lines.json')['features'] for l in f['geometry']['coordinates'] if max(p[1] for p in l) > low]
    st = [r1(f['geometry']['coordinates']) + [round(float(f['properties']['mag']), 1)] for f in pos.values() if float(f['properties']['mag']) < 4.7 and f['geometry']['coordinates'][1] > low]
    nm = [[f['properties']['name'], int(f['properties']['rank'])] + r1(f['geometry']['coordinates']) for f in con if f['geometry']['coordinates'][1] > low]
    (ROOT / 'data' / 'ae_sky.json').write_text(json.dumps({'lines': lines, 'stars': st, 'names': nm}, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    print(len(dso), 'deep-sky objects,', len(stars), 'star names')


if __name__ == '__main__':
    main()
