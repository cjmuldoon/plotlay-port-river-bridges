# The Port River's bridges, past and present, as the showcase uses them: each with its facts from research/bridges.json
# (every figure with its source there), its line from OpenStreetMap (ODbL: the bridge ways' farthest ends; a demolished
# bridge's line is approximate and marked so), and for the ones standing today the model drawn in 3D (core/bridges.js).
# Heights in the model are metres above low tide, the datum of the SA Government's bridge diagram (its "low tide"
# figures: Birkenhead 8.2 m, the Port River Expressway bridges 11.4 m; at HAT 5.4 m and 8.6 m, so HAT stands 2.8 m above
# that low tide). Two bridges have no published clearance (Jervois Bridge of 1969 and the rail bridge upstream): they are
# drawn at an ESTIMATED height for the picture, marked estimated everywhere, and left out of the clearance chart.
# Deck depths and the widths of bridges without a published width are drawn, not sourced: they carry no claim.
#   python3 -I py/bridges.py <build dir>  -> tables/bridges.json, tables/bridges.csv, tables/clearances.csv
import sys, json, csv, math
B = sys.argv[1]
R = json.load(open(f'{B}/research/bridges.json'))
SRC = R['sources']
by = {b['id']: b for b in R['bridges']}
HAT = 2.8          # HAT above the diagram's low tide: 5.4 against 8.2, and 8.6 against 11.4 (the same 2.8 m both times)
def src(*keys): return [{'title': SRC[k]['title'], 'url': SRC[k]['url']} for k in keys if k in SRC]
BR = [
    dict(id='port-bridge-1859', short='1859 Port Bridge', status='Gone', kind_words='Timber, with a drawbridge', opened='1859', carries_words='Road and foot',
         story='The first bridge over the river at the end of St Vincent Street: 216 m of timber with a hand-worked drawbridge 8.5 m wide in the middle. The drawbridge is recorded as used only once. Demolished in 1876.',
         line=[[-34.84612, 138.49770], [-34.84690, 138.49400]], approx=True, fit_m=216, sources=src('HUB_JERVOIS', 'SAM_FIRST')),
    dict(id='jervois-1878', short='1878 Jervois Bridge', status='Gone', kind_words='Swing (hydraulic, steam)', opened='1878', carries_words='Road, rail, then trams',
         story='An iron swing bridge, its 600 ton span turned by Armstrong hydraulics. The boilers needed two hours to raise steam and each opening stopped road, rail and foot traffic for up to 15 minutes. The opening gave ships 14.5 m. In use until August 1966; the keeper’s gantry and control box survive.',
         line=[[-34.84604, 138.49775], [-34.84682, 138.49398]], approx=True, fit_m=211, sources=src('HUB_JERVOIS', 'SAM_JERVOIS')),
    dict(id='port-river-rail-bridge-1911', short='Rail bridge', status='Fixed', kind_words='Fixed', opened='1911', carries_words='Rail (Outer Harbor line)',
         story='The railway to Lefevre Peninsula moved off Jervois Bridge onto its own bridge 500 m upstream in June 1911. Whether today’s structure is the 1911 bridge is not confirmed. No published clearance: drawn at an estimated height.',
         line=None, osm='rail1911', estimated=True,
         model=dict(kind='fixed', carries='rail', width_m=6, clearance_m=3.5, deck_m=5.0, pier_every_m=14), sources=src('HUB_JERVOIS', 'SAM_JERVOIS')),
    dict(id='jervois-1969', short='Jervois Bridge', status='Fixed', kind_words='Fixed', opened='1969', carries_words='Road',
         story='Sixteen spans of prestressed concrete girders, 340 m long, opened on 28 July 1969. Built fixed because ships no longer needed to reach the Old Port Reach. No published clearance: drawn at an estimated height.',
         line=None, osm='jervois', estimated=True,
         model=dict(kind='fixed', carries='road', width_m=18, clearance_m=4.5, deck_m=6.0, pier_every_m=21, approach_m=60), sources=src('HUB_JERVOIS', 'SAM_JERVOIS', 'SAM_PORT_U698')),
    dict(id='birkenhead-1940', short='Birkenhead Bridge', status='Opens', kind_words='Bascule, two leaves', opened='1940', carries_words='Road, foot and bike',
         story='Two 360 tonne steel leaves tip up from the middle to leave ships a 30.5 m gap; at the press of a switch they open fully in about a minute. 246 m between abutments, opened on 14 December 1940. Opens on request with two hours’ notice. On the SA Heritage Register.',
         line=None, osm='birkenhead', span=dict(length=55.5, centre='mid'),
         model=dict(kind='bascule2', carries='road', width_m=16.2, clearance_m=8.2, deck_m=9.8, span_length_m=55.5, open_width_m=30.5, angle=78, pier_every_m=25, colour='#b5523b'), sources=src('HUB_BIRKENHEAD', 'SAM_BIRKENHEAD', 'SAGOV_BRIDGES')),
    dict(id='tom-diver-derrick-2008', short='Tom ‘Diver’ Derrick Bridge', status='Opens', kind_words='Bascule, one leaf', opened='2008', carries_words='Road (Port River Expressway)',
         story='The Port River Expressway’s road bridge, about 300 m long. Its 58 m opening span weighs about 2,000 tonnes and leaves a 30 m opening for tall ships. 8.6 m clear at the highest tide; it opens at set times on request with 10 minutes’ notice, in step with the rail bridge beside it.',
         line=None, osm='road08', span=dict(length=58, centre=[-34.838263, 138.506862]),
         model=dict(kind='bascule', carries='road', width_m=22, clearance_m=11.4, deck_m=13.6, span_length_m=58, open_width_m=30, angle=80, pier_every_m=36, approach_m=90, colour='#b5523b'), sources=src('DTEI_FACTS', 'DTEI_STAGE23', 'DTEI_FAQ', 'SAGOV_BRIDGES', 'ABC_OPEN_2008', 'ABC_NAME_2008')),
    dict(id='mary-mackillop-2008', short='Mary MacKillop Bridge', status='Opens', kind_words='Bascule, one leaf', opened='2008', carries_words='Rail (freight, dual gauge)',
         story='The single track, dual gauge freight rail bridge beside the road bridge. Its 62 m opening span weighs 1,200 tonnes. It opens together with the road bridge: the two are called the Prexy bridges.',
         line=None, osm='rail08', span=dict(length=62, centre=[-34.837878, 138.506989]),
         model=dict(kind='bascule', carries='rail', width_m=7, clearance_m=11.4, deck_m=13.4, span_length_m=62, open_width_m=30, angle=80, pier_every_m=32, approach_m=160, colour='#b5523b'), sources=src('DTEI_FACTS', 'DTEI_STAGE23', 'SAGOV_BRIDGES', 'SAM_PORT_U698')),
]
# the OSM lines (bridge ways' farthest ends; one carriageway each where there are two)
d = json.load(open(f'{B}/raw/osm_bridges.json'))
W = {e['id']: e for e in d['elements']}
D = lambda a, b: math.hypot((a[0] - b[0]) * 110574, (a[1] - b[1]) * 111320 * math.cos(math.radians(a[0])))
OSM = {'jervois': [785868207, 23145341, 1083686556, 785868208, 29482679, 1083686557], 'rail1911': [54034550], 'birkenhead': [173113913], 'road08': [165739903, 742774529, 165739905, 742774531, 742774530, 742774528], 'rail08': [25949964, 742774532, 742774533]}
def ends(ids):
    P = [(p['lat'], p['lon']) for i in ids for p in W[i]['geometry']]
    a, b = max(((a, b) for a in P for b in P), key=lambda x: D(*x))
    # the middle of the two carriageways: each end averaged with the points of the other carriageway near it
    near = lambda q: [p for p in P if D(p, q) < 25]
    avg = lambda L: [round(sum(p[0] for p in L) / len(L), 6), round(sum(p[1] for p in L) / len(L), 6)]
    return [avg(near(a)), avg(near(b))]
out = []
for b in BR:
    if b.get('osm'): b['line'] = ends(OSM[b['osm']])
    if b.get('fit_m'):   # an approximate line shortened about its middle to the recorded length
        (a0, a1), (c0, c1) = b['line']; mid = ((a0 + c0) / 2, (a1 + c1) / 2); k = b['fit_m'] / D(*b['line']) / 2
        b['line'] = [[round(mid[0] + (a0 - c0) * k, 6), round(mid[1] + (a1 - c1) * k, 6)], [round(mid[0] - (a0 - c0) * k, 6), round(mid[1] - (a1 - c1) * k, 6)]]
    # (west or south end first, so every bridge is drawn the same way round)
    if b['line'][0][1] > b['line'][1][1]: b['line'] = b['line'][::-1]
    L = D(*b['line'])
    m = b.get('model')
    if m:
        m = {'name': b['short'], 'from': b['line'][0], 'to': b['line'][1], **m, 'year': int(b['opened'])}
        sp = b.get('span')
        if sp:
            m['span_m'] = round(L / 2, 1) if sp['centre'] == 'mid' else None
            if sp['centre'] != 'mid': m['span_at'] = sp['centre']
        if b.get('estimated'): m['note'] = 'Height estimated for the picture: no published clearance.'
        m['source'] = '; '.join(s['title'] for s in b['sources'])[:400]
        m = {k: v for k, v in m.items() if v is not None}
    out.append({**{k: v for k, v in b.items() if k not in ('model', 'osm', 'span', 'fit_m')}, 'length_m': round(L), 'model': m, 'in3d': bool(m)})
credit = 'Bridge lines © OpenStreetMap contributors (ODbL); facts: SA Government, DTEI, SA History Hub (History Trust of SA), SA Memory (SLSA), SA Heritage Register'
json.dump({'credit': credit, 'hat_above_low_m': HAT, 'bridges': out}, open(f'{B}/tables/bridges.json', 'w'), indent=1, ensure_ascii=False)
with open(f'{B}/tables/bridges.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['name', 'opened', 'status', 'kind', 'carries', 'length_m', 'clearance_shut_m', 'opening_span_m', 'height', 'story'])
    for b in out:
        m = b['model'] or {}
        w.writerow([b['short'], b['opened'], b['status'], b['kind_words'], b['carries_words'], b['length_m'], '' if b.get('estimated') or not m else m['clearance_m'], m.get('span_length_m', ''), 'estimated, not published' if b.get('estimated') else 'published' if m else '', b['story']])
with open(f'{B}/tables/clearances.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['bridge', 'at_low_m', 'at_high_m'])
    for b in out:
        m = b['model']
        if m and not b.get('estimated'): w.writerow([b['short'].replace(' Bridge', ''), m['clearance_m'], round(m['clearance_m'] - HAT, 1)])
for b in out: print(f"{b['short']:<32} {b['status']:<9} {b['length_m']:>5} m  {b['line']}")
