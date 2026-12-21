# The Port River's centre line from OpenStreetMap (waterway=river, ODbL), joined from the Inner Harbour at Jervois
# Bridge to the river mouth by Outer Harbor, resampled every 60 m: the line the 3D view's Fly along follows, and its length.
#   python3 -I py/river.py <build dir>  -> tables/river_line.json
import sys, json, math
B = sys.argv[1]
d = json.load(open(f'{B}/raw/osm_water.json'))
ways = {e['id']: [(p['lat'], p['lon']) for p in e['geometry']] for e in d['elements'] if e['type'] == 'way' and e.get('tags', {}).get('name') == 'Port River' and e['tags'].get('waterway') == 'river'}
D = lambda a, b: math.hypot((a[0] - b[0]) * 110574, (a[1] - b[1]) * 111320 * math.cos(math.radians(a[0])))
# join end to end, starting at the southern end (the Inner Harbour)
pieces = list(ways.values()); start = min(pieces, key=lambda l: min(l[0][0], l[-1][0]))
line = start if start[0][0] < start[-1][0] else start[::-1]; pieces.remove(start)
while pieces:
    e = line[-1]; best = min(pieces, key=lambda l: min(D(e, l[0]), D(e, l[-1])))
    if min(D(e, best[0]), D(e, best[-1])) > 50: break
    line += (best if D(e, best[0]) <= D(e, best[-1]) else best[::-1])[1:]; pieces.remove(best)
L = sum(D(line[i - 1], line[i]) for i in range(1, len(line)))
out, acc, step = [line[0]], 0.0, 60.0
for i in range(1, len(line)):
    a, b = line[i - 1], line[i]; seg = D(a, b); t = step - acc
    while t <= seg: out.append((a[0] + (b[0] - a[0]) * t / seg, a[1] + (b[1] - a[1]) * t / seg)); t += step
    acc = (acc + seg) % step
json.dump({'source': 'OpenStreetMap contributors, ODbL (waterway=river, name Port River)', 'length_m': round(L), 'points': [[round(a, 6), round(b, 6)] for a, b in out]}, open(f'{B}/tables/river_line.json', 'w'))
print('river line', round(L), 'm,', len(out), 'points, from', out[0], 'to', out[-1])
