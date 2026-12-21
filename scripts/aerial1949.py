# The 1949 aerial photographs of the Port River (Aerial Imagery - Greater Adelaide 1949, Department for Environment and
# Water, Data.SA, CC BY 4.0; the Lefevre Peninsula and Port Adelaide 25 cm mosaic in GDA94 SA Lambert, EPSG:3107), cut
# to the river and reduced with OpenJPEG's own decoder (opj_decompress): the Inner Harbour and its bridges at 1 m a
# pixel, and the whole river from the Inner Harbour to Outer Harbor at 4 m. Each with its corners in latitude and
# longitude for a Plotlay overlay (tl, tr, bl). Writes work/overlays/aerial1949_<name>.jpg and work/overlays/aerial1949.json.
#   python3 -I py/aerial1949.py <build dir>
import sys, os, json, subprocess
from PIL import Image
from pyproj import Transformer
Image.MAX_IMAGE_PIXELS = None
B = sys.argv[1]; A = f'{B}/raw/aerial1949'; O = f'{B}/work/overlays'; os.makedirs(O, exist_ok=True)
T = Transformer.from_crs(3107, 7844, always_xy=True); F = Transformer.from_crs(7844, 3107, always_xy=True)
FILE, E, N = 'LefevrePeninsula-PtAdelaide_1949_25cm_SALambert.jp2', 1316965.1542452306, 1689586.672546051
def box(s, w, n, e):  # lat/lng box to SA Lambert
    x0, y0 = F.transform(w, s); x1, y1 = F.transform(e, n); return (x0, y0, x1, y1)
CUTS = [('harbour', box(-34.8535, 138.4865, -34.8320, 138.5180), 2, 'The Inner Harbour and its bridges from the air, 1949'),
        ('river', box(-34.8530, 138.4700, -34.7700, 138.5300), 4, 'The Port River from the Inner Harbour to Outer Harbor, 1949')]
out = []
for name, (e0, n0, e1, n1), red, title in CUTS:
    x0 = max(0, int((e0 - E) / 0.25)); x1 = int((e1 - E) / 0.25); y0 = max(0, int((N - n1) / 0.25)); y1 = int((N - n0) / 0.25)
    tmp = f'{O}/_{name}.png'
    subprocess.run(['opj_decompress', '-i', f'{A}/{FILE}', '-o', tmp, '-d', f'{x0},{y0},{x1},{y1}', '-r', str(red)], check=True, capture_output=True)
    im = Image.open(tmp); w, h = im.size; px = 0.25 * 2 ** red
    ex0 = E + x0 * 0.25; ny1 = N - y0 * 0.25; ex1 = ex0 + w * px; ny0 = ny1 - h * px
    im.convert('L').save(f'{O}/aerial1949_{name}.jpg', quality=80, optimize=True, progressive=True); os.remove(tmp)
    ll = lambda e, n: [round(v, 7) for v in T.transform(e, n)[::-1]]
    out.append({'name': name, 'file': f'aerial1949_{name}.jpg', 'title': title, 'w': w, 'h': h, 'm_per_px': px, 'corners': {'tl': ll(ex0, ny1), 'tr': ll(ex1, ny1), 'bl': ll(ex0, ny0)}, 'br': ll(ex1, ny0), 'sa_lambert': [ex0, ny0, ex1, ny1]})
    print(name, w, h, os.path.getsize(f'{O}/aerial1949_{name}.jpg') // 1000, 'KB', out[-1]['corners'])
json.dump(out, open(f'{O}/aerial1949.json', 'w'), indent=1)
