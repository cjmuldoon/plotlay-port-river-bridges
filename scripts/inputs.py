# The showcase's inputs besides the bridges: numbers.json (headline figures, labels, credits), tables/history.json (the
# dated events, each with its sources, and a place where one is known: bridge lines from tables/bridges.json, buildings
# from OpenStreetMap; places marked approximate are within about 100 m) and views.json (plan views, 3D cameras, the
# tour and the key dates). Every figure is from research/facts.md, which quotes its source.
#   python3 -I py/inputs.py <build dir>
import sys, json
B = sys.argv[1]
R = json.load(open(f'{B}/research/bridges.json'))['sources']
BR = {b['id']: b for b in json.load(open(f'{B}/tables/bridges.json'))['bridges']}
def s(*k): return [{'title': R[x]['title'], 'url': R[x]['url']} for x in k]
FP = {'title': 'Port Adelaide (Flinders Ports)', 'url': 'https://www.flindersports.com.au/port-adelaide/'}
U699 = {'title': 'Developing trade and port histories: Port Adelaide, recent times (SA Memory, archived)', 'url': 'https://web.archive.org/web/2024/https://www.samemory.sa.gov.au/site/page.cfm?u=699'}
mid = lambda i: [round((BR[i]['line'][0][0] + BR[i]['line'][1][0]) / 2, 6), round((BR[i]['line'][0][1] + BR[i]['line'][1][1]) / 2, 6)]
E = [
    dict(year=1840, date='1840-10-14', title='The new port opens on Gawler Reach', short='New port opens', at=None, text='The South Australian Company’s McLaren Wharf and the Government wharf open on 14 October 1840, replacing the first landing place far up the river that had earned the name Port Misery.', sources=s('SAM_PORT_U622')),
    dict(year=1855, date='1855', title='Hart’s Mill is completed', short='Hart’s Mill', at=[-34.84435, 138.49892], text='John Hart’s flour mill beside the river, milling from 1855 to 1980. Now on the SA Heritage Register.', sources=s('SAHR_DATA')),
    dict(year=1857, date='1857', title='The first steam dredge', short='First steam dredge', at=None, text='A newly bought steam dredge removes 60,000 tons of silt from the harbour.', sources=s('SAM_PORT_U622')),
    dict(year=1859, date='1859-01', title='The first bridge to Lefevre Peninsula', short='First bridge', at=mid('port-bridge-1859'), text=BR['port-bridge-1859']['story'], sources=s('HUB_JERVOIS', 'SAM_FIRST')),
    dict(year=1878, date='1878-02-07', title='Jervois Bridge opens: an iron swing bridge', short='Jervois swing bridge', at=mid('jervois-1878'), text=BR['jervois-1878']['story'], sources=s('HUB_JERVOIS', 'SAM_JERVOIS')),
    dict(year=1908, date='1908-01-16', title='Outer Harbor opens', short='Outer Harbor', at=[-34.7795, 138.4810], text='275 m of wharf and a channel 60 m wide and 10 m deep, near the river mouth. Today Outer Harbor takes ships up to 350 m long, in a channel kept 14.2 m deep. Position approximate.', sources=[U699, FP]),
    dict(year=1911, date='1911-06', title='The railway moves to its own bridge', short='Rail bridge', at=mid('port-river-rail-bridge-1911'), text=BR['port-river-rail-bridge-1911']['story'], sources=s('HUB_JERVOIS', 'SAM_JERVOIS')),
    dict(year=1940, date='1940-12-14', title='Birkenhead Bridge opens', short='Birkenhead Bridge', at=mid('birkenhead-1940'), text=BR['birkenhead-1940']['story'], sources=s('HUB_BIRKENHEAD', 'SAM_BIRKENHEAD', 'SAGOV_BRIDGES')),
    dict(year=1950, date='1950', title='Third busiest port in Australia', short='Busiest year', at=None, text='Berths for 41 ships along 6 km of wharves.', sources=s('SAM_PORT_U698')),
    dict(year=1969, date='1969-07-28', title='A fixed Jervois Bridge replaces the swing bridge', short='Jervois Bridge, fixed', at=mid('jervois-1969'), text=BR['jervois-1969']['story'], sources=s('HUB_JERVOIS', 'SAM_JERVOIS', 'SAM_PORT_U698')),
    dict(year=1972, date='1972', title='Container terminal at Outer Harbor', short='Containers', at=None, text='The Outer Harbor container terminal is built for $8.7 million; Adelaide’s first container gantry crane follows in March 1977.', sources=s('DOCK2_ASSESS')),
    dict(year=2001, date='2001-10', title='Flinders Ports takes over the port', short='Flinders Ports', at=None, text='Port operations pass to a private consortium, Flinders Ports.', sources=[U699] + s('DOCK2_ASSESS')),
    dict(year=2008, date='2008-08-01', title='The Port River Expressway’s opening bridges', short='Expressway bridges', at=mid('tom-diver-derrick-2008'), text='The Tom ‘Diver’ Derrick road bridge and the Mary MacKillop rail bridge open together, between Docks 1 and 2: $178 million for both. Each has one leaf that lifts to leave a 30 m gap.', sources=s('DTEI_FACTS', 'DTEI_STAGE23', 'ABC_OPEN_2008')),
    dict(year=2017, date='2017', title='Dock One building begins', short='Dock One', at=[-34.8407, 138.5099], text='Homes on the old dock’s waterfront, part of the Our Port renewal launched in 2012. The first residents move in during 2020.', sources=s('RENEWAL_2023')),
    dict(year=2025, date='2025', title='A footbridge at Dock One', short='Dock One footbridge', at=[-34.84111, 138.50747], text='Ityamaiitpinna Waadlakatha (King Rodney Bridge), an 80 m fixed footbridge across the western end of Dock One.', sources=s('RENEWAL_2023', 'RENEWAL_2024', 'DOCKONE_OPEN')),
]
json.dump({'events': E}, open(f'{B}/tables/history.json', 'w'), indent=1, ensure_ascii=False)
N = {
    'origin': [-34.842, 138.502],
    'water': {'level_m': 0, 'datum': 'lowest astronomical tide (chart datum)', 'low_label': 'Lowest tide', 'high_label': 'Highest tide'},
    'credits': {'bridges': 'Facts: SA Government, DTEI, SA History Hub, SA Memory (SLSA). Lines © OpenStreetMap contributors (ODbL)',
                'clear': 'Source: SA Government, Opening the Port River bridges (clearance diagram: HAT 2.8 m above chart datum)'},
    'charts': {'clear_title': 'The most a boat can stand above the water and pass under, bridge shut',
               'clear_sub': 'Metres clear under each opening bridge of the Port River, at the lowest and the highest tide',
               'time_title': 'The Port River: wharves, bridges and where the ships went', 'time_sub': 'Key dates since 1840',
               'map_title': 'Five bridges cross the Port River at Port Adelaide', 'map_sub': 'Three open for ships. Two are fixed'},
    'map_view': {'sq': {'center': [-34.8430, 138.5030], 'zoom': 14.7}, 'wide': {'center': [-34.8428, 138.5035], 'zoom': 14.9}},
    'headline': {'big': '8.6 m', 'line': 'The most a boat can stand above the highest tide and pass under the Port River’s newest bridges shut'},
    'span_km': 2.2,
    'hat_m': 2.8, 'mhws_m': 2.4, 'msl_m': 1.3, 'pass_m': 29.5, 'inner_beam_m': 32.2, 'inner_loa_m': 206, 'inner_depth_m': 9.3, 'outer_depth_m': 14.2,
}
json.dump(N, open(f'{B}/numbers.json', 'w'), indent=1, ensure_ascii=False)
V = {
    'views': [
        dict(key='bridges', name='The five bridges across the Port River today', center=[-34.8430, 138.5030], zoom=14.8, layers=['bridges'], note='Red: they open. Grey: fixed. Pale: gone'),
        dict(key='harbour49', name='1949: the Inner Harbour and its bridges from the air', center=[-34.8425, 138.5025], zoom=15.3, layers=[], overlays=['harbour'], note='Aerial photograph, 1949 (DEW, CC BY 4.0), lined up on today’s map'),
        dict(key='river49', name='1949: the Port River to Outer Harbor', center=[-34.812, 138.497], zoom=12.6, layers=[], overlays=['river'], note='Aerial photograph, 1949 (DEW, CC BY 4.0)'),
        dict(key='history', name='Where it happened', center=[-34.8430, 138.5030], zoom=15, layers=['history'], note='Dated events with their sources'),
        dict(key='prexy3d', name='3D: the expressway bridges from the river, a boat 10 m tall waiting', center=[-34.8382, 138.5069], zoom=16, cam={'eye': [-34.83888, 138.50652, 1.5], 'target': [-34.83826, 138.50686, 2.5], 'fov': 50}),
        dict(key='birk3d', name='3D: Birkenhead Bridge from the river', center=[-34.8421, 138.5016], zoom=16, cam={'eye': [-34.8423, 138.5001, 3.5], 'target': [-34.8421, 138.5016, 4], 'fov': 50}),
        dict(key='jervois3d', name='3D: Jervois Bridge from the river', center=[-34.8463, 138.4959], zoom=16, cam={'eye': [-34.84576, 138.49613, 3.5], 'target': [-34.8464, 138.4959, 0], 'fov': 50}),
    ],
    'tour': {'name': 'The Port River and its bridges', 'stops': [
        {'view': 'bridges', 'title': 'Five bridges in 2.2 km', 'text': 'From the expressway bridges to the rail bridge, five bridges cross the Port River in 2.2 km. Three of them open for ships.'},
        {'view': 'prexy3d', 'title': 'The expressway bridges, 2008', 'text': '11.4 m clear at the lowest tide, 8.6 m at the highest. A boat 10 m tall fits at low tide and waits at high tide; both bridges lift one leaf each, leaving a 30 m channel.'},
        {'view': 'birk3d', 'title': 'Birkenhead Bridge, 1940', 'text': 'Two 360 tonne leaves, 5.4 m clear at the highest tide. Opens on two hours’ notice.'},
        {'view': 'jervois3d', 'title': 'Jervois Bridge, 1969', 'text': 'Built fixed: ships no longer needed the reach above it. The swing bridge before it opened from 1878 to 1966.'},
        {'view': 'harbour49', 'title': 'The Inner Harbour in 1949', 'text': 'The 1949 aerial photograph lined up on today’s map: ships at the wharves, the swing bridge still in use.'},
    ]},
    'timeline': [
        {'date': '1840-10-14', 'label': 'New port on Gawler Reach', 'theme': 'Wharves'},
        {'date': '1859', 'label': 'First bridge, a drawbridge', 'theme': 'Bridges'},
        {'date': '1878-02-07', 'label': 'Jervois swing bridge', 'theme': 'Bridges'},
        {'date': '1908-01-16', 'label': 'Outer Harbor opens', 'theme': 'Wharves'},
        {'date': '1940-12-14', 'label': 'Birkenhead Bridge, two leaves', 'theme': 'Bridges'},
        {'date': '1950', 'label': 'Third busiest port in Australia', 'theme': 'Wharves'},
        {'date': '1969-07-28', 'label': 'Jervois Bridge built fixed', 'theme': 'Bridges'},
        {'date': '1972', 'label': 'Containers at Outer Harbor', 'theme': 'Wharves'},
        {'date': '2008-08-01', 'label': 'Expressway bridges open', 'theme': 'Bridges'},
        {'date': '2017', 'label': 'Homes on Dock One', 'theme': 'Wharves'},
    ],
}
json.dump(V, open(f'{B}/views.json', 'w'), indent=1, ensure_ascii=False)
print('ok', len(E), 'events')
