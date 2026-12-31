#!/usr/bin/env python3
"""
update_explorer.py - bring Astro Explorer up to date with the objects tagged in articles

Run it when you finish an article, next to media_efficiency.py:

  python scripts/update_explorer.py            update data/ae_objects.json, and say what is new
  python scripts/update_explorer.py --check    only report, change nothing
  python scripts/update_explorer.py --offline  don't look anything up on the web

It reads the object tags (dso_messier, stars_bright and so on) in every content file, and nothing else in
them. Facts come from two places, both in scripts/explorer/:

  extra.yaml     yours to edit: popular names, corrections, and objects the catalog lacks. It always wins.
  catalog.json   OpenNGC and d3-celestial, made by make_catalog.py. Don't edit it.

An object in neither is looked up in SIMBAD (the CfA mirror, https://simbad.cfa.harvard.edu/), then in NASA's NED
(https://ned.ipac.caltech.edu/), and added to extra.yaml marked "check: true", with a warning, because either can
return a different object with the same name. Facts marked
that way are not used on the site until you delete the "check" line.

A tag with no facts still gets its page and its articles. It is only missing from the sky map.
Requires: PyYAML (already in requirements.txt)
"""
import argparse, difflib, json, math, re, sys, time, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
HERE = ROOT / 'scripts' / 'explorer'
OUT = ROOT / 'data' / 'ae_objects.json'
EXTRA = HERE / 'extra.yaml'
DSO = ['dso_messier', 'dso_caldwell', 'dso_ngc', 'dso_other']
STARS = ['stars_bright', 'stars_nearby', 'stars_multiple', 'stars_variable', 'stars_exotic', 'stars_exoplanet']
KEYS = DSO + STARS
PRE = {'dso_messier': 'Messier ', 'dso_caldwell': 'Caldwell ', 'dso_ngc': 'NGC '}
TYPES = {'G': ('Galaxy', 'galaxy'), 'GPair': ('Galaxy pair', 'galaxy'), 'GTrpl': ('Galaxy group', 'galaxy'), 'GGroup': ('Galaxy group', 'galaxy'),
         'GClstr': ('Galaxy cluster', 'galaxy'), 'QSO': ('Quasar', 'galaxy'), 'OCl': ('Open cluster', 'open'), '*Ass': ('Star group', 'open'),
         'GCl': ('Globular cluster', 'globular'), 'PN': ('Planetary nebula', 'planetary'), 'HII': ('Nebula', 'nebula'), 'EmN': ('Nebula', 'nebula'),
         'Neb': ('Nebula', 'nebula'), 'RfN': ('Reflection nebula', 'nebula'), 'DrkN': ('Dark nebula', 'nebula'), 'Cl+N': ('Cluster with nebula', 'nebula'),
         'SNR': ('Supernova remnant', 'snr'), '**': ('Double star', 'star'), '*': ('Star', 'star'), 'V*': ('Star', 'star'), 'SN': ('Supernova', 'star'),
         'Psr': ('Pulsar', 'star'), 'XB': ('X-ray binary', 'star'), 'BH': ('Black hole', 'other'), 'C?': ('Star cluster', 'open')}
GREEK = dict(zip('alpha beta gamma delta epsilon zeta eta theta iota kappa lambda mu nu xi omicron pi rho sigma tau upsilon phi chi psi omega'.split(), 'αβγδεζηθικλμνξοπρστυφχψω'))
LAT, LON = 42.7, -73.1


def tags():
    """{(key, tag): [content files]} from the front matter. Only the tag lines are read, so a slip elsewhere can't stop it."""
    found = {}
    for f in sorted((ROOT / 'content').rglob('*.md')):
        text = f.read_text(encoding='utf-8', errors='replace')
        if not text.startswith('---'):
            continue
        front = text[3:].split('\n---', 1)[0]
        for m in re.finditer(r'^(%s):(.*(?:\n[ \t]+.*|\n-.*)*)' % '|'.join(KEYS), front, re.M):
            try:
                vals = yaml.safe_load(m[0])[m[1]] or []
            except yaml.YAMLError:
                print('! Could not read the %s line in %s' % (m[1], f.relative_to(ROOT))); continue
            for v in vals if isinstance(vals, list) else [vals]:
                found.setdefault((m[1], str(v)), []).append(f)
    return found


def best(ra):
    """The month in which this right ascension is highest at 9 p.m. Eastern clock time."""
    def lst(mo):
        utc = 26 if mo in (1, 2, 11, 12) else 25  # 9 p.m. EST or EDT; mid-March to mid-November is EDT
        days = (time.mktime((2027, mo, 15, 12, 0, 0, 0, 0, 0)) - time.mktime((2000, 1, 1, 12, 0, 0, 0, 0, 0))) / 86400
        return (280.46061837 + 360.98564736629 * (round(days) + (utc - 12) / 24) + LON) % 360
    return min(range(1, 13), key=lambda m: min((lst(m) - ra) % 360, (ra - lst(m)) % 360))


def constellation(ra, dec):
    """IAU constellation of a J2000 position: precess to B1875, then the Roman (1987) boundary table."""
    T = (1875 - 2000) / 100
    z1, z2, th = [math.radians(x / 3600) for x in ((2306.2181 + .30188 * T) * T, (2306.2181 + 1.09468 * T) * T, (2004.3109 - .42665 * T) * T)]
    a, d = math.radians(ra) + z1, math.radians(dec)
    A, B, C = math.cos(d) * math.sin(a), math.cos(th) * math.cos(d) * math.cos(a) - math.sin(th) * math.sin(d), math.sin(th) * math.cos(d) * math.cos(a) + math.cos(th) * math.sin(d)
    h, dd = math.degrees(math.atan2(A, B) + z2) % 360 / 15, math.degrees(math.asin(C))
    for l in (HERE / 'constellation_bounds.dat').read_text().splitlines():
        if l.startswith('#') or not l.strip(): continue
        lo, hi, dmin, c = l.split()
        if dd >= float(dmin) and float(lo) <= h < float(hi):
            return c[:3]


class Facts:
    def __init__(self):
        c = json.loads((HERE / 'catalog.json').read_text(encoding='utf-8'))
        self.dso, self.index, self.stars = c['dso'], c['index'], c['stars']
        self.con = {k.lower(): 'Serpens' if v.startswith('Serpens') else v for k, v in c['con'].items()}  # the catalog splits Serpens in two; it's one constellation
        self.x = yaml.safe_load(EXTRA.read_text(encoding='utf-8')) or {}

    def catalog_id(self, key, tag):
        num = re.match(r'(\d+)([A-Z]?)$', tag)
        if key == 'dso_messier': n = 'M' + tag
        elif key == 'dso_caldwell': n = 'C' + tag
        elif key == 'dso_ngc': n = 'NGC%04d%s' % (int(num[1]), num[2]) if num else tag
        else:
            n = re.sub(r'^IC (\d+)$', lambda m: 'IC%04d' % int(m[1]), tag)
            for a, b in ((r'^(?:HCG|Hickson) (?=\d+$)', 'HCG'), (r'^(?:B|Barnard) (?=\d+$)', 'B'), (r'^(?:Cr|Collinder) (?=\d+$)', 'Cl'), (r'^Melotte (?=\d+$)', 'Mel'), (r'^Sh ?2-(?=\d+$)', 'Sh2-'), (r'^(LBN|PGC|UGC) (?=\d+$)', r'\1')):
                n = re.sub(a, b, n)
        n = self.index.get(n, n)
        return self.index.get(n, n)

    def get(self, key, tag):
        label = PRE.get(key, '') + tag
        same = (self.x.get('same_as') or {}).get(label)
        o = None
        mine = (self.x.get('objects') or {}).get(label)
        if mine and not mine.get('check'):
            ty = next((v for v in TYPES.values() if v[0] == mine['type']), (mine['type'], 'other'))
            o = {'id': 'at %s %s %s' % (mine['ra'], mine['dec'], ty[0]), 'type': ty[0], 'kind': ty[1], 'con': mine['constellation'], 'ra': mine['ra'], 'dec': mine['dec'], 'mag': mine.get('magnitude'), 'size': mine.get('size'), 'names': mine.get('name')}
        elif key in STARS and not same:
            w = tag.split(' '); q = ' '.join([GREEK.get(w[0].lower(), w[0])] + w[1:]).lower()
            r = next((self.stars[t] for t in (q, q.replace(' ', '¹ ', 1), q.replace(' ', '² ', 1), q.replace(' ', '1 ', 1), q.replace(' ', '2 ', 1)) if t in self.stars), None)
            if r: o = {'id': 'HIP' + r[0], 'type': 'Star', 'kind': 'star', 'con': self.con[r[1].lower()], 'ra': r[2], 'dec': r[3], 'mag': r[4]}
        else:
            i = self.catalog_id(*(('dso_ngc', same[4:]) if (same or '').startswith('NGC ') else ('dso_other', same) if same else (key, tag)))
            r = self.dso.get(i)
            if not r and same: r = None; o = self.get('stars_bright', same)
            if r: ty = TYPES.get(r['t'], ('Other', 'other')); o = {'id': i, 'type': ty[0], 'kind': ty[1], 'con': self.con[r['c'].lower()], 'ra': r['p'][0], 'dec': r['p'][1], 'mag': r.get('m'), 'size': r.get('s'), 'names': ','.join(r['n']) if 'n' in r else None}
        return o

    def polish(self, o, labels):
        """Your corrections apply to the object, whichever of its numbers you wrote them under."""
        for l in labels:
            if l in (self.x.get('constellations') or {}): o['con'] = self.x['constellations'][l]
        name = next((self.x['names'][l] for l in labels if l in (self.x.get('names') or {})), None)
        name = name if name is not None else (o.get('names') or '').split(',')[0].strip()
        if name: o['name'] = name
        o['best'] = best(o['ra'])
        return {k: v for k, v in sorted(o.items()) if v is not None}


# SIMBAD's object types, in our words. Any other kind of star is a Star.
SIMBAD = {'Pulsar': 'Pulsar', 'Supernova': 'Supernova', 'SNRemnant': 'Supernova remnant', 'HIIReg': 'Nebula', 'GalNeb': 'Nebula', 'Cloud': 'Nebula', 'ISM': 'Nebula', 'EmObj': 'Nebula',
          'RefNeb': 'Reflection nebula', 'DarkNeb': 'Dark nebula', 'MolCld': 'Dark nebula', 'denseCore': 'Dark nebula', 'PlanetaryNeb': 'Planetary nebula', 'Cluster*': 'Star cluster',
          'OpenCluster': 'Open cluster', 'GlobCluster': 'Globular cluster', 'Association': 'Star group', 'MouvGroup': 'Star group', 'QSO': 'Quasar', 'ClG': 'Galaxy cluster',
          'GroupG': 'Galaxy group', 'CompactGroupG': 'Galaxy group', 'PairG': 'Galaxy pair', 'InteractingG': 'Galaxy pair', 'HighMassXBin': 'X-ray binary', 'LowMassXBin': 'X-ray binary', 'BlackHole': 'Black hole'}


def simbad(label):
    q = 'output console=off script=off\nformat object "%MAIN_ID|%OTYPE(S)|%COO(d;A|D)"\nquery id ' + re.sub(r'^STF (?=\d)', '** STF ', re.sub(r'^B (?=\d+$)', 'Barnard ', label.replace('\n', ' ')))
    t = urllib.request.urlopen('https://simbad.cfa.harvard.edu/simbad/sim-script', urllib.parse.urlencode({'script': q}).encode(), timeout=20).read().decode('utf-8', 'replace')
    row = next((l.split('|') for l in t.splitlines() if l.count('|') == 3), None)
    if not row or not re.match(r'[\d.]+$', row[2].strip()): return None
    k = row[1].strip()
    ty = SIMBAD.get(k) or ('Star' if '*' in k or k in ('Star', 'Mira', 'WhiteDwarf', 'RRLyrae', 'Cepheid') else 'Galaxy' if k.endswith('G') or k.startswith('Galaxy') or 'Seyfert' in k else k or 'Other')
    return ' '.join(row[0].split()), ty, round(float(row[2]), 3), round(float(row[3]), 3)


def lookup(label, article='', con=lambda ra, dec: ''):
    """(where, name, type, ra, dec), or None. Raises only if nobody answered."""
    err = None
    # There are two Abell catalogs: planetary nebulas (PN A66 39) and galaxy clusters (ACO 39). The article's constellation says which.
    m = re.match(r'(?:Abell|ACO|PN A66|A66)\s+(\d+)$', label)
    if m and not re.search('A66|ACO', label):
        both = [r for r in (simbad('PN A66 ' + m[1]), simbad('ACO ' + m[1])) if r]
        fits = [r for r in both if con(r[2], r[3]) in article]
        if both: return ('SIMBAD',) + (fits or both)[0]
    for name, ask in (('SIMBAD', simbad), ('NED', ned)):
        try: r = ask(label)
        except Exception as e: err = e; continue
        if r: return (name,) + r
    if err: raise err


def ned(label):
    req = urllib.request.Request('https://ned.ipac.caltech.edu/srs/ObjectLookup', data=urllib.parse.urlencode({'json': json.dumps({'name': {'v': label}})}).encode())
    j = json.load(urllib.request.urlopen(req, timeout=15))
    p = j.get('Preferred') or {}
    if j.get('ResultCode') != 3 or (p.get('Position') or {}).get('RA') is None: return None
    t = (p.get('ObjType') or {}).get('Value')
    return p['Name'], TYPES.get(t, (t or 'Other',))[0], round(p['Position']['RA'], 3), round(p['Position']['Dec'], 3)


def cap(x):
    """Hugo capitalizes each word of a tag's title, so vdB 16 is VdB 16 there. The key has to match."""
    key, tag = x.split('/', 1)
    return key + '/' + ' '.join(w[:1].upper() + w[1:] for w in tag.split(' '))


def main():
    ap = argparse.ArgumentParser(description='Bring Astro Explorer up to date with the objects tagged in articles.')
    ap.add_argument('--check', action='store_true', help='only report, change nothing')
    ap.add_argument('--offline', action='store_true', help="don't look anything up on the web")
    a = ap.parse_args()
    T, F = tags(), Facts()
    extra = F.x.get('objects') or {}
    looked = set(F.x.get('not_found') or [])
    found, groups, missing = {}, {}, []
    for key, tag in T:
        o = F.get(key, tag)
        if o: found[key + '/' + tag] = o; groups.setdefault(o['id'], []).append((key, tag))
        else: missing.append((key, tag))
    data = {}
    for i, members in groups.items():
        members.sort(key=lambda m: (KEYS.index(m[0]), m[1]))
        labels = [PRE.get(k, '') + t for k, t in members]
        for k, t in members:
            r = F.polish(dict(found[k + '/' + t]), labels)
            if len(members) > 1: r['same'] = [x + '/' + y for x, y in members if (x, y) != (k, t)]
            data[k + '/' + t] = r
    old = json.loads(OUT.read_text(encoding='utf-8')) if OUT.exists() else {}
    where = lambda k, t: T[(k, t)][0].relative_to(ROOT / 'content').parent
    new = [x for x in data if cap(x) not in old]
    print('%d object tags in use, %d with facts.' % (len(T), len(data)))
    if new: print('\nNew, with facts:\n' + '\n'.join('  %s: %s in %s' % (x.split('/', 1)[1], data[x]['type'], data[x]['con']) for x in new[:40]) + ('\n  and %d more' % (len(new) - 40) if len(new) > 40 else ''))
    # Look up what is new and unknown, once each
    todo = {}
    for k, t in missing:
        l = PRE.get(k, '') + t
        if l not in extra and l not in looked: todo.setdefault(l, (k, t))
    known = [t for (k, t) in T if (k + '/' + t) in data and not t.isdigit()]
    if todo:
        print('\nNo facts for these. Check the spelling first:')
        add, nf = [], []
        ask = {}
        if not a.offline and not a.check:
            with ThreadPoolExecutor(4) as pool: ask = {l: pool.submit(lookup, l, T[kt][0].read_text(encoding='utf-8'), lambda ra, dec: F.con[constellation(ra, dec).lower()]) for l, kt in todo.items()}
        for l, (k, t) in todo.items():
            near = [n for n in difflib.get_close_matches(t, known, 3, .85) if re.findall(r'\d+', n) == re.findall(r'\d+', t)]
            line = '  %s (%s)%s' % (l, where(k, t), ' - did you mean %s?' % near[0] if near else '')
            if not a.offline and not a.check:
                try: r = ask[l].result()
                except Exception: r = None; line += ' - no answer from SIMBAD or NED, so it will be tried again next time'
                else:
                    if not r: nf.append(l)
                if r:
                    src, name, ty, ra, dec = r; c = F.con[constellation(ra, dec).lower()]
                    text = T[(k, t)][0].read_text(encoding='utf-8')
                    warn = '' if c in text else '; the article never mentions %s, so this may be the wrong object' % c
                    line += ' - %s has %s, %s in %s%s' % (src, name, ty, c, warn)
                    add.append('  %s:  # %s: %s%s\n    check: true\n    type: %s\n    constellation: %s\n    ra: %s\n    dec: %s\n' % (json.dumps(l, ensure_ascii=False), src, name, warn, json.dumps(ty), c, ra, dec))
            print(line)
        if add or nf:
            s = EXTRA.read_text(encoding='utf-8')
            s = s.replace('\nobjects:\n', '\nobjects:\n' + ''.join(add), 1).replace('\nnot_found:\n', '\nnot_found:\n' + ''.join('  - %s\n' % json.dumps(l, ensure_ascii=False) for l in nf), 1)
            EXTRA.write_text(s, encoding='utf-8')
            print('\nAdded to scripts/explorer/extra.yaml. Delete a "check: true" line to accept those facts, then run this again.')
    waiting = [l for l, o in extra.items() if o.get('check')]
    if waiting: print('\nWaiting for you to check in scripts/explorer/extra.yaml: ' + ', '.join(waiting))
    # One object, spelled two ways, in the same list
    by = {}
    for k, t in T: by.setdefault((k, re.sub(r'[^a-z0-9*]', '', t.lower().replace('hickson', 'hcg').replace('collinder', 'cr').replace('barnard', 'b'))), []).append(t)
    twins = [v for v in by.values() if len(v) > 1]
    if twins: print('\nOne object spelled more than one way:\n' + '\n'.join('  ' + ' / '.join(v) for v in twins))
    data = {cap(k): dict(o, same=[cap(x) for x in o['same']]) if 'same' in o else o for k, o in data.items()}
    house = [(t, re.sub(r'^Cr ?(?=\d)', 'Collinder ', re.sub(r'^HCG ?(?=\d)', 'Hickson ', re.sub(r'^Sh ?2-(?=\d)', 'Sh 2-', t)))) for k, t in T if k == 'dso_other']
    house = [(a_, b, where('dso_other', a_)) for a_, b in house if a_ != b]
    if house: print('\nOur usual spelling is different:\n' + '\n'.join('  %s, use %s (%s)' % h for h in house))
    text = json.dumps(data, ensure_ascii=False, indent=1, sort_keys=True) + '\n'
    if OUT.exists() and OUT.read_text(encoding='utf-8') == text: print('\nNothing to update.')
    elif a.check: print('\ndata/ae_objects.json is out of date. Run this without --check.'); sys.exit(1)
    else: OUT.write_text(text, encoding='utf-8'); print('\nUpdated data/ae_objects.json. Commit it with the article.')


if __name__ == '__main__':
    main()
