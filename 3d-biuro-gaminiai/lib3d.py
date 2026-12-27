"""Pagalbinės funkcijos: formos, tekstas, eksportas. Matmenys mm. Priekis = -Y."""
import math, os, numpy as np
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
from manifold3d import Manifold as M, CrossSection as C, JoinType
SEG = 96
H = os.path.dirname(os.path.abspath(__file__))
R, V = JoinType.Round, JoinType.Miter
_F = {k: [TTFont(f"{H}/sriftai/{n}-latin{e}-{w}-normal.woff2") for e in ("", "-ext")]
      for k, n, w in (("J", "alfa-slab-one", 400), ("N", "josefin-sans", 700))}

def _glyph(font, ch):
    for f in _F[font]:
        g = f.getBestCmap().get(ord(ch))
        if g:
            gs = f.getGlyphSet(); p = DecomposingRecordingPen(gs); gs[g].draw(p)
            k = 1 / f["head"].unitsPerEm
            polys, cur = [], []
            def q(a, b, c, n=8):
                return [((1-t)**2*a[0]+2*t*(1-t)*b[0]+t*t*c[0], (1-t)**2*a[1]+2*t*(1-t)*b[1]+t*t*c[1]) for t in np.linspace(0, 1, n+1)[1:]]
            def cb(a, b, c, d, n=10):
                return [tuple((1-t)**3*a[i]+3*t*(1-t)**2*b[i]+3*t*t*(1-t)*c[i]+t**3*d[i] for i in (0, 1)) for t in np.linspace(0, 1, n+1)[1:]]
            for op, a in p.value:
                if op == "moveTo": cur = [a[0]]
                elif op == "lineTo": cur.append(a[0])
                elif op == "curveTo": cur += cb(cur[-1], *a)
                elif op == "qCurveTo":
                    pts = list(a)
                    if pts[-1] is None:
                        pts = pts[:-1]; s = ((pts[0][0]+pts[-1][0])/2, (pts[0][1]+pts[-1][1])/2); cur = [s]; pts.append(s)
                    for i in range(len(pts)-1):
                        e = pts[i+1] if i == len(pts)-2 else ((pts[i][0]+pts[i+1][0])/2, (pts[i][1]+pts[i+1][1])/2)
                        cur += q(cur[-1], pts[i], e)
                elif op in ("closePath", "endPath"): polys.append([(x*k, y*k) for x, y in cur])
            if ch == "Ž": polys = [[(x, y+.07) for x, y in p] if min(y for _, y in p) > .7 else p for p in polys]  # paukščiukas neliečia raidės
            return polys, gs[g].width * k
    raise ValueError(f"nėra raidės {ch!r}")

def text(s, font, h=None, w=None, track=0.04):
    """Centruotas tekstas; h – didžiosios raidės aukštis, w – didžiausias plotis."""
    x, out = 0, C()
    for ch in s:
        if ch == " ": x += .3; continue
        p, adv = _glyph(font, ch)
        out += C.non_zero(p).translate((x, 0)); x += adv + track
    cap = C.non_zero(_glyph(font, "H")[0]).bounds()[3]
    b = out.bounds(); W = b[2]-b[0]
    k = min([v for v in ((h or 1e9)/cap, (w or 1e9)/W)])
    o = out.translate((-(b[0]+b[2])/2, -cap/2)).scale((k, k))
    loss = 1-o.offset(-.21, V).offset(.21, V).area()/o.area()
    if loss > .05: print(f'  per plonas tekstas: {s} h={cap*k:.1f} praranda {loss:.0%}')
    return o

def rr(w, d, r=4):
    r = min(r, w/2-.01, d/2-.01)
    return C.square((w-2*r, d-2*r), True).offset(r, R, 2, 48)
def circ(d): return C.circle(d/2, SEG)
def poly(p): return C.non_zero([p])
def at(o, x=0, y=0, z=0): return o.translate((x, y, z))
def ex(cs, h, z=0, **k): return cs.extrude(h, **k).translate((0, 0, z))
def slab(cs, h, z=0, c=.8, top=True):
    """Iškili plokštė su nuožulnomis (apačios nuožulna saugo nuo „dramblio pėdos“)."""
    lo, hi = cs.offset(-c, V), cs
    ps = [ex(lo, .01), ex(hi, h-(2*c if top else c), c)]
    if top: ps.append(ex(lo, .01, h-.01))
    return M.batch_hull(ps).translate((0, 0, z))
def box(w, d, h, x=0, y=0, z=0): return M.cube((w, d, h), True).translate((x, y, z+h/2))
def cyl(d, h, x=0, y=0, z=0, d2=None): return M.cylinder(h, d/2, (d2 or d)/2, SEG).translate((x, y, z))
def U(*a):
    a = [i for i in a if not (isinstance(i, M) and i.is_empty())]
    o = a[0]
    for i in a[1:]: o = o + i
    return o
def xz(cs, t, y=0): return cs.extrude(t).rotate((90, 0, 0)).translate((0, y+t, 0))      # figūra XZ, storis +Y
def yz(cs, w): return cs.extrude(w).translate((0, 0, -w/2)).rotate((90, 0, 90))         # profilis (Y,Z), išilgai X
def front(cs, y, x=0, z=0, up=.8, dn=.6): return cs.extrude(up+dn).rotate((90, 0, 0)).translate((x, y+dn, z))
def back(cs, y, x=0, z=0, up=.8, dn=.6): return cs.extrude(up+dn).rotate((90, 0, 180)).translate((x, y-dn, z))
def ontop(cs, z, x=0, y=0, up=.8, dn=.6): return cs.extrude(up+dn).translate((x, y, z-dn))
def inlay(cs, x=0, y=0, t=.6): return cs.mirror((1, 0)).extrude(t).translate((x, y, 0))  # apačioje, prie stalo
def wrap(cs, rad, z, up=.8, dn=.6, a0=0):
    """Tekstas, užlenktas ant cilindro, žiūrint iš priekio."""
    m = front(cs, 0, up=up, dn=dn).refine_to_length(1.2)
    def f(p):
        p = np.asarray(p); a = p[:, 0]/rad + a0; r = rad - p[:, 1]
        return np.stack([r*np.sin(a), -r*np.cos(a), p[:, 2]+z], 1)
    return m.warp_batch(f)
def wavy(cs, amp, n, phase=0):
    """Banguotas kontūras: n bangų aplink perimetrą."""
    p = np.array(max(cs.to_polygons(), key=len)); q = np.vstack([p, p[:1]])
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; L = s[-1]
    t = np.linspace(0, L, max(360, n*14), endpoint=False)
    x, y = np.interp(t, s, q[:, 0]), np.interp(t, s, q[:, 1])
    dx, dy = np.roll(x, -2)-np.roll(x, 2), np.roll(y, -2)-np.roll(y, 2); l = np.hypot(dx, dy)
    a = amp*np.cos(2*math.pi*n*t/L+phase)
    return C.non_zero([np.stack([x+dy/l*a, y-dx/l*a], 1)])
def rings(r_out, step=5, w=1.0, seed=1, inner=4):
    """Medžio rievės: netaisyklingi koncentriniai žiedai."""
    g = np.random.default_rng(seed); ph = g.uniform(0, 6.28, 3); a = np.linspace(0, 2*math.pi, 160, endpoint=False)
    out, r = C(), r_out
    def blob(r):
        k = r*(1+.035*np.sin(2*a+ph[0])+.025*np.sin(3*a+ph[1])+.012*np.sin(5*a+ph[2])) - r*.03
        return C.non_zero([np.stack([k*np.cos(a), k*np.sin(a)], 1)])
    while r > inner:
        out += blob(r) - blob(r-w); r -= step*g.uniform(.75, 1.2)
    return out
def wave(w, amp=2, lam=16, t=1.6):
    x = np.linspace(-w/2, w/2, int(w)*2); y = amp*np.sin(2*math.pi*x/lam)
    return C.non_zero([np.r_[np.stack([x, y-t/2], 1), np.stack([x, y+t/2], 1)[::-1]]])
def arch(w, h):
    """Arka: stačiakampis su pusapvaliu viršumi, apačia ties 0."""
    return (C.square((w, max(h-w/2, .01))).translate((-w/2, 0)) + circ(w).translate((0, h-w/2))) ^ C.square((w, h)).translate((-w/2, 0))
def drop(w, h):
    """Smaili arka langui – spausdinasi be atramų."""
    return poly([(-w/2, 0), (w/2, 0), (w/2, h-w*.6), (0, h), (-w/2, h-w*.6)]).offset(-1.5, R, 2, 24).offset(1.5, R, 2, 24)
def rhombs(region, sx=16, gap=3.5, k=1.25):
    """Rombų raštas regione (45°+ kraštai – be atramų)."""
    a, b, c, d = region.bounds(); out = C(); sy = sx*k; in_ = region.offset(-3, V)
    for i in range(int((c-a)/(sx/2))+3):
        for j in range(int((d-b)/sy)+3):
            q = poly([(0, -(sy-gap)/2), ((sx-gap)/2, 0), (0, (sy-gap)/2), (-(sx-gap)/2, 0)]).translate((a+i*sx/2, b+j*sy+(i % 2)*sy/2))
            if (q-in_).area() < .01: out += q
    return out
def screw(x, y, t, d=4.4, dk=9): return U(cyl(d, t+2, x, y, -1), cyl(d, (dk-d)/2, x, y, t-(dk-d)/2+.01, dk))
def ybox(cs, floor, h):  # dėžutės ertmė
    return ex(cs, h, floor)
