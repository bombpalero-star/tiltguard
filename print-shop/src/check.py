"""Printability check: mesh sanity, overhangs, real slicing with PrusaSlicer. Usage: check.py [glob]"""
from lib import *
import glob, subprocess, re, sys, tempfile, json
from concurrent.futures import ThreadPoolExecutor
PET = ("03_", "10_", "11_")                              # humidity / load / outdoors -> PETG
def one(f):
    n = os.path.basename(f)[:-4]; t = trimesh.load(f); a = t.area_faces; c = t.triangles_center[:, 2]; z = t.face_normals[:, 2]
    down = c > .35
    o50 = a[down & (z < -np.sin(np.radians(50)))].sum(); flat = a[down & (z < -.98)].sum()
    bed = a[(z < -.99) & (c < .05)].sum()
    petg = n.startswith(PET); g = tempfile.mktemp(".gcode")
    heavy = n.startswith("06_vetrunge_base")
    args = ["prusa-slicer", "--export-gcode", "-o", g, "--layer-height", ".2", "--first-layer-height", ".2", "--nozzle-diameter", ".4", "--filament-diameter", "1.75",
            "--perimeters", "3" if n.startswith(("03_", "10_")) else "2", "--top-solid-layers", "4", "--bottom-solid-layers", "4", "--fill-density", "15%", "--fill-pattern", "grid",
            "--filament-density", "1.27" if petg else "1.24", "--temperature", "240" if petg else "210", "--bed-shape", "0x0,180x0,180x180,0x180", "--center", "90,90",
            "--perimeter-speed", "120", "--external-perimeter-speed", "80", "--infill-speed", "150", "--solid-infill-speed", "120", "--travel-speed", "250",
            "--gap-fill-speed", "80", "--small-perimeter-speed", "60", "--default-acceleration", "3000", "--skirts", "0", "--max-print-height", "180", f]
    if "SPIRAL" in n: args[1:1] = ["--spiral-vase", "--external-perimeter-extrusion-width", "0.8"]; args[args.index("--perimeters")+1] = "1"; args[args.index("--fill-density")+1] = "0%"; args[args.index("--top-solid-layers")+1] = "0"
    p = subprocess.run(args, capture_output=True, text=True); s = open(g).read() if os.path.exists(g) else ""
    grams = float(re.search(r"filament used \[g\] = ([\d.]+)", s).group(1)) if s else -1
    time = re.search(r"printing time \(normal mode\) = (.*)", s).group(1) if s else p.stderr[-200:]
    q = p.stdout+p.stderr; i = q.find("print warning"); w = re.search(r"\.stl\s+(.*?)\s+Consider", q[i:i+300], re.S) if i >= 0 else None; warn = " ".join(w.group(1).split()) if w else ""
    if s: os.remove(g)
    return dict(name=n, size=[round(float(x), 1) for x in t.extents], watertight=bool(t.is_watertight), bodies=int(t.body_count), bed_cm2=round(bed/100, 1),
                over50_cm2=round(o50/100, 2), flat_cm2=round(flat/100, 2), grams=round(grams, 1), time=time, warn=warn[:300])
if __name__ == "__main__":
    fs = sorted(glob.glob(os.path.join(STL, (sys.argv[1] if len(sys.argv) > 1 else "*")+".stl")))
    with ThreadPoolExecutor(4) as e: R = list(e.map(one, fs))
    for r in R: print(f"{r['name']:28s}{str(r['size']):24s}wt={r['watertight']!s:6}b={r['bodies']} bed={r['bed_cm2']:6} o50={r['over50_cm2']:6} flat={r['flat_cm2']:5} {r['grams']:6}g {r['time']:12s} {r['warn']}")
    if len(sys.argv) < 2: json.dump(R, open(os.path.join(ROOT, "print_report.json"), "w"), indent=1)
