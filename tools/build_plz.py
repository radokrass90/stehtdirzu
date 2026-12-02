"""Build plz.json: Postleitzahl -> Mietenstufe (WoGV Anlage, ab 1.1.2023).

Inputs (argv): wogv.html  gv.xlsx  streets.csv  out.json
Output format: {"80331": 7, "01234": [["Ort A",2],["Ort B",3]], ...}
"""
import sys, re, html, csv, json, collections, openpyxl

wogv_path, gv_path, streets_path, out_path = sys.argv[1:5]
ROM = {'I': 1, 'II': 2, 'III': 3, 'IV': 4, 'V': 5, 'VI': 6, 'VII': 7}
LAND_ORDER = ['08', '09', '11', '12', '04', '02', '06', '13', '03', '05', '07', '10', '14', '15', '01', '16']

DROP = {'i', 'im', 'in', 'a', 'am', 'an', 'b', 'bei', 'd', 'der', 'dem', 'den', 'v', 'vor', 'o', 'ob', 'u'}
REGION = {'oberpfalz': 'opf', 'unterfranken': 'ufr', 'oberfranken': 'ofr', 'mittelfranken': 'mfr', 'sankt': 'st'}

def _key(s):
    s = s.lower().replace('ß', 'ss')
    words = [REGION.get(w, w) for w in re.findall(r'[a-zäöü]+', s)]
    return ''.join(w for w in words if w not in DROP)

def keys(s, gv_side=False):
    """Normalised keys for a place name: full base, base without (...), base before '/'."""
    if not s:
        return []
    base = s.replace('\u00a0', ' ').split(',')[0]
    out = [_key(base), _key(re.sub(r'\(.*?\)', ' ', base))]
    if gv_side:
        out.append(_key(base.split('/')[0]))
    return list(dict.fromkeys(k for k in out if k))

def norm(s):
    k = keys(s)
    return k[0] if k else ''

def aliases(s):
    """WoGV Kreis like 'Soltau-Fallingbostel (Heidekreis)' -> both names."""
    out = keys(s)
    for m in re.findall(r'\((.*?)\)', s):
        out += keys(m)
    return out

# Official GV name -> name used in the WoGV list (spelling differs)
ALIAS = {
    'Müllheim im Markgräflerland, Stadt': 'Müllheim, Stadt', 'Philippsburg, Stadt': 'Phillipsburg, Stadt',
    'Alzenau, St': 'Alzenau i. Ufr., Stadt', 'Weißenburg i.Bay., GKSt': 'Weißenburg i. Bayern, Stadt',
    'Ahrensfelde': 'Ahrensfelde-Blumberg', 'Lübben (Spreewald) / Lubin (Błota), Stadt': 'Lübben/Spreewald, Stadt',
    'Lübbenau/Spreewald / Lubnjow/Błota, Stadt': 'Lübbenau/Spreewald, Stadt',
    'Forst (Lausitz)/Baršć (Łužyca), Stadt': 'Forst (Lausitz), Stadt', 'Bad Arolsen, Stadt': 'Arolsen, Stadt',
    'Heppenheim (Bergstraße), Kreisstadt': 'Heppenheim (Bergstr.), Stadt', 'Höchst i. Odw.': 'Höchst i. Odenwald',
    'Mörlenbach': 'Moerlenbach', 'Rüsselsheim am Main, Stadt': 'Rüsselsheim, Stadt', 'Emsbüren': 'Emsbueren',
    'Oldenburg (Oldb), Stadt': 'Oldenburg (Oldenburg), Stadt', 'Gronau (Westf.), Stadt': 'Gronau (Westfalen), Stadt',
    'Halle (Westf.), Stadt': 'Halle (Westfalen), Stadt', 'Stolberg (Rhld.), Kupferstadt': 'Stolberg (Rheinland), Kupferstadt',
    'Neustadt an der Weinstraße, Stadt': 'Neustadt (a. d. Weinstr.), Stadt',
    'Frankenberg/Sa., Stadt, Garnisonsstadt': 'Frankenberg/Sachsen, Stadt', 'Neustadt in Sachsen, Stadt': 'Neustadt i. Sa., Stadt',
    'Oelsnitz/Vogtl., Stadt': 'Oelsnitz/Vogtland, Stadt', 'Reichenbach im Vogtland, Stadt': 'Reichenbach/Vogtl., Stadt',
    'Bad Frankenhausen/Kyffhäuser, Stadt': 'Bad Frankenhausen/Kyff',
}

def find(d, land, name):
    if name in ALIAS:
        name = ALIAS[name]
    for k in keys(name, gv_side=True):
        if (land, k) in d:
            return d[(land, k)]
    return None

# --- 1. WoGV Anlage ---
h = open(wogv_path, encoding='iso-8859-1').read()
cells = [html.unescape(re.sub(r'<[^>]+>', '', c)).strip() for c in re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>', h, re.S)]
gem = {}   # (land, normname) -> stufe
kreis = {} # (land, normname) -> stufe
land_i, mode, i = -1, None, 0
while i < len(cells):
    c = cells[i]
    if c in ('Gemeinde', 'Kreis') and i + 1 < len(cells) and cells[i + 1] == 'Mietenstufe':
        if c == 'Gemeinde':
            land_i += 1
        mode = c
        i += 2
        continue
    if c == 'Mietenstufe':
        i += 1; continue
    if i + 1 < len(cells) and cells[i + 1] in ROM and c and c not in ROM:
        if land_i < len(LAND_ORDER):
            land = LAND_ORDER[land_i]
            target = gem if mode == 'Gemeinde' else kreis
            for a in (aliases(c) if mode == 'Kreis' else keys(c)):
                target.setdefault((land, a), ROM[cells[i + 1]])
        i += 2; continue
    i += 1
assert land_i == 15, f'expected 16 Länder, got {land_i + 1}'
print('WoGV: Gemeinden', len(gem), 'Kreise', len(kreis))

# --- 2. Gemeindeverzeichnis (Destatis) ---
wb = openpyxl.load_workbook(gv_path, read_only=True)
ws = wb[wb.sheetnames[1]]
kreis_name, kreis_frei, gem_name = {}, set(), {}
for r in ws.iter_rows(values_only=True):
    if not r or r[0] not in ('40', '60'):
        continue
    land, rb, kr, vb, g, name = r[2], r[3], r[4], r[5], r[6], r[7]
    if r[0] == '40':
        kreis_name[f'{land}{rb}{kr}'] = name
        if r[1] in ('41', '42'):  # kreisfreie Stadt / Stadtkreis
            kreis_frei.add(f'{land}{rb}{kr}')
    else:
        gem_name[f'{land}{rb}{kr}{g}'] = name
print('GV: Kreise', len(kreis_name), 'Gemeinden', len(gem_name))

# Map every current Gemeinde (AGS) -> Mietenstufe
ags_stufe, src = {}, collections.Counter()
unmatched_kreis = set()
for ags, name in gem_name.items():
    land, k5 = ags[:2], ags[:5]
    kn = kreis_name.get(k5)
    # 1) the Gemeinde itself is listed (cities >= 10,000 inhabitants and kreisfreie Städte)
    st = find(gem, land, name)
    # 2) otherwise the Kreis value applies; a kreisfreie Stadt is listed under Gemeinden
    if st:
        ags_stufe[ags] = st; src['gemeinde'] += 1; continue
    if kn:
        st = find(gem, land, kn) if k5 in kreis_frei else find(kreis, land, kn)
        if st is None:
            # fuzzy: 'Eifelkreis Bitburg-Prüm' ~ 'Bitburg-Prüm', 'Landkreis Gießen' ~ 'Gießen'
            src_d = gem if k5 in kreis_frei else kreis
            cand = [v for (l, key), v in src_d.items() if l == land and (key in norm(kn) or norm(kn) in key)]
            if len(set(cand)) == 1:
                st = cand[0]
    if st:
        ags_stufe[ags] = st; src['kreis'] += 1
    else:
        unmatched_kreis.add((land, kn, name)); src['none'] += 1
print('Mapping:', dict(src))
print('  unmatched Kreise:', sorted({(u[0],u[1]) for u in unmatched_kreis}, key=str))

used_gem = {k for k in gem if any(ags[:2] == k[0] and norm(gem_name[ags]) == k[1] for ags in [])}
gem_hit = {(a[:2], k) for a, n in gem_name.items() for k in keys(ALIAS.get(n, n), gv_side=True)}
missing = [k for k in gem if k not in gem_hit]
print('WoGV-Gemeinden ohne Treffer im GV (Fusionen/Umbenennungen):', len(missing), missing[:20])

# --- 3. PLZ -> AGS (OpenPLZ, ODbL) ---
plz = collections.defaultdict(dict)  # plz -> {ags: locality}
with open(streets_path, encoding='utf-8', newline='') as f:
    for row in csv.DictReader(f):
        p, key, loc = row['PostalCode'], row['RegionalKey'], row['Locality']
        if len(p) == 5 and len(key) == 8:
            plz[p].setdefault(key, loc)
print('PLZ:', len(plz))

out, multi, nomap = {}, 0, 0
for p, ags_map in sorted(plz.items()):
    opts = {}
    for ags, loc in ags_map.items():
        st = ags_stufe.get(ags)
        if st:
            opts[gem_name.get(ags, loc)] = st
    if not opts:
        nomap += 1; continue
    vals = set(opts.values())
    if len(vals) == 1:
        out[p] = vals.pop()
    else:
        multi += 1
        out[p] = sorted([[n, s] for n, s in opts.items()])
print('PLZ out:', len(out), 'mit mehreren Stufen:', multi, 'ohne Zuordnung:', nomap)
json.dump(out, open(out_path, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))

