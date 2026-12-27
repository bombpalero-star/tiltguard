"""Shared geometry helpers. Units: mm, Z up, every part is exported lying on the bed."""
import os, numpy as np, manifold3d as m3, trimesh
from shapely.geometry import Polygon, MultiPolygon, Point, LineString, box
from shapely.geometry.polygon import orient
from shapely.ops import unary_union
from shapely import affinity as aff
M, CS = m3.Manifold, m3.CrossSection
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STL = os.environ.get("STL_OUT", os.path.join(ROOT, "stl"))
TAU = 2*np.pi

def mani(v, f):
    m = M(m3.Mesh(np.asarray(v, np.float32), np.asarray(f, np.uint32)))
    assert m.status() == m3.Error.NoError, m.status()
    return m

def revolve(rf, zs, nt=240):
    """Closed solid with radius rf(theta, z); rf takes broadcast arrays."""
    zs = np.asarray(zs, float); th = np.arange(nt)*TAU/nt
    T, Z = np.meshgrid(th, zs); R = np.broadcast_to(rf(T, Z), T.shape)
    v = np.stack([R*np.cos(T), R*np.sin(T), Z], -1).reshape(-1, 3)
    n = len(zs); i = np.arange(n-1)[:, None]*nt; j = np.arange(nt)[None]; k = (j+1) % nt
    a, b, c, d = i+j, i+k, i+nt+k, i+nt+j
    f = [np.stack([a, b, c], -1).reshape(-1, 3), np.stack([a, c, d], -1).reshape(-1, 3)]
    lo, hi = n*nt, n*nt+1
    v = np.vstack([v, [0, 0, zs[0]], [0, 0, zs[-1]]]); j = j[0]; k = k[0]; t = (n-1)*nt
    f += [np.stack([np.full(nt, lo), k, j], -1), np.stack([np.full(nt, hi), t+j, t+k], -1)]
    return mani(v, np.vstack(f))

def cyl(r, h, x=0, y=0, z=0, r2=None, n=96):
    return M.cylinder(h, r, r if r2 is None else r2, n).translate([x, y, z])

def polys(g):
    if g.is_empty: return []
    return [p for p in getattr(g, "geoms", [g]) if isinstance(p, Polygon)]

def ext(g, h, z=0):
    out = []
    for p in polys(g):
        p = orient(p.simplify(.004)); c = CS([np.asarray(q.coords)[:-1] for q in (p.exterior, *p.interiors)])  # CCW outside, CW holes
        out.append(c.extrude(h).translate([0, 0, z]))
    return union(out)

def bev(g, h, c=.6, z=0):
    """Extrude with a stepped top chamfer of c mm (0.2 mm steps = one layer)."""
    n = max(1, round(c/.2))
    return union([ext(g.buffer(-c*i/n, join_style=2), h-c+c*i/n, z) for i in range(n+1)])

def union(l): return M.batch_boolean(l, m3.OpType.Add) if len(l) else M()
def cut(a, l): return M.batch_boolean([a]+list(l), m3.OpType.Subtract)
def rot(g, a, o=(0, 0)): return aff.rotate(g, a, origin=o)
def mv(g, x, y): return aff.translate(g, x, y)
def mirx(g, x=0): return aff.scale(g, -1, 1, origin=(x, 0))
def ring(r1, r0, x=0, y=0): return Point(x, y).buffer(r1, 64).difference(Point(x, y).buffer(r0, 64))
def rhomb(a, b, x=0, y=0): return Polygon([(x+a, y), (x, y+b), (x-a, y), (x, y-b)])
def line(pts, w, cap=2, join=2): return LineString(pts).buffer(w/2, cap_style=cap, join_style=join)
def fan(g, n, a0=0): return unary_union([rot(g, a0+360*i/n) for i in range(n)])

def save(name, m):
    b = m.bounding_box(); m = m.translate([-(b[0]+b[3])/2, -(b[1]+b[4])/2, -b[2]])
    for tol in (.02, .01, .03, .005, .04, .002, .05):     # STL welds equal points, so retry until the welded mesh is closed
        d = m.simplify(tol); g = d.to_mesh()
        t = trimesh.Trimesh(g.vert_properties[:, :3], g.tri_verts, process=True)
        if t.is_watertight and t.is_winding_consistent: break
    else: raise SystemExit(f"{name}: mesh is not watertight, nothing written")
    t.export(os.path.join(STL, name+".stl"))
    e = t.extents
    print(f"{name:34s} {e[0]:6.1f} x{e[1]:6.1f} x{e[2]:6.1f}  tris {len(t.faces):7d}  bodies {len(d.decompose())}")
