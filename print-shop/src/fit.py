"""Assembly check: parts are put together in their working pose; overlap volume must be ~0."""
from lib import *
def L(n):
    t = trimesh.load(os.path.join(STL, n+".stl")); return mani(t.vertices, t.faces)
def rep(n, a, b):
    v = (a ^ b).volume(); g = a.min_gap(b, 5) if v < 1e-3 else 0
    print(f"{n:42s} overlap {v:8.2f} mm3   min gap {g:.2f} mm")
o, i = L("03_rasa_planter_outer"), L("03_rasa_planter_inner")
for z in (3, 4, 5, 6): rep(f"planter, pot floor {z} mm above bed", o, i.translate([0, 0, z]))
rep("box + lid", L("09_skrynele_box"), L("09_skrynele_lid").rotate([180, 0, 0]).translate([0, 0, 95.02]))
h = L("05_coaster_holder"); rep("holder + coaster", h, L("05_coaster_saule").translate([0, 0, 2.45]))
v = L("06_vetrunge_vane"); b = v.bounding_box()
f = trimesh.load(os.path.join(STL, "06_vetrunge_vane.stl")); low = f.vertices[f.vertices[:, 1] < b[1]+.01]; cx = (low[:, 0].min()+low[:, 0].max())/2
rep("vane in base", L("06_vetrunge_base"), v.translate([-cx, -b[1], -2]).rotate([90, 0, 0]).translate([-28, 0, 3.25]))
ms = trimesh.load(os.path.join(STL, "06_vetrunge_base.stl")); com = f.center_mass[0]-cx-28
tot = (f.volume*com+ms.volume*.35*ms.center_mass[0])/(f.volume+ms.volume*.35); print(f"vane: centre of mass x={tot:.1f}, base reaches x=+/-58")
a, c = L("08_egle_tree_a"), L("08_egle_tree_b"); ba, bc = a.bounding_box(), c.bounding_box()
A = a.translate([0, -ba[1], -1.6]).rotate([90, 0, 0]); B = c.translate([0, -bc[1], -1.6]).rotate([90, 0, 0]).rotate([0, 0, 90])
rep("tree halves", A, B); base = L("08_egle_base")
rep("tree in base", base, (A+B).translate([0, 0, 3.05]))
for k in "abc":
    p = sorted(L(f"07_sodas_{k}").decompose(), key=lambda m: m.bounding_box()[0]); q = []
    for m in p:
        t = m.bounding_box(); q.append(m.translate([-(t[0]+t[3])/2, 0, -1.2]).rotate([90, 0, 0]))
    rep(f"ornament {k}", q[0], q[1].rotate([0, 0, 90]))

zs = np.linspace(2.4, 19, 60); ml = 0                       # water between the shell and the pot, up to the slot tops
for z in zs:
    P = [Polygon(q) for q in o.slice(z).to_polygons()]; inner_a = min(p.area for p in P)
    Q = i.translate([0, 0, 4]).slice(z).to_polygons(); foot = max((Polygon(q).area for q in Q), default=0)
    ml += (inner_a-foot)*(zs[1]-zs[0])/1000
print(f"water between shell and pot up to slot tops: {ml:.0f} ml")
