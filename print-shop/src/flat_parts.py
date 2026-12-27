"""Flat-printed products: coasters, weathervane, straw-garden ornaments, jewellery tree, key rack, house number."""
from lib import *
import motifs as mo, sys

def coasters():                                         # 05 - six coasters + holder
    R = 46; k = 37.5
    for n, g in dict(rozete=mo.rosette(k), ausrine=mo.star8(k), saule=mo.sun(k), rombas=mo.horned(k),
                     eglute=mo.spruce(k), zaltys=mo.serpent(k)).items():
        d = Point(0, 0).buffer(R, 96)
        rim = ring(R-.4, R-4.2)
        save(f"05_coaster_{n}", ext(d.buffer(-.4), 3.0)+ext(d, 2.6, .4)+ext(unary_union([g.intersection(Point(0, 0).buffer(R-5.2, 96)), rim]), 1.2, 3.0))
    o, i = 50, 47.2
    b = cyl(o, 34, n=192)-cyl(i, 40, z=2.4, n=192)
    gate = Polygon([(-19, 9), (19, 9), (27, 17), (27, 60), (-27, 60), (-27, 17)])
    g3 = ext(gate, 140).rotate([90, 0, 0]).translate([0, 70, 0])
    dia = [M.hull_points(np.array([[q*np.cos(a)-s*u*np.sin(a), q*np.sin(a)+s*u*np.cos(a), 18+v] for q, s in ((40, 1), (56, 1)) for u, v in ((9, 0), (0, 9), (-9, 0), (0, -9))])) for a in (0, np.pi)]
    save("05_coaster_holder", cut(b, [g3]+dia))

def tree_shape(x, y, h, w):                              # small spruce silhouette
    return unary_union([Polygon([(x-w*s, y+h*a), (x+w*s, y+h*a), (x, y+h*b)]) for s, a, b in ((.5, .12, .55), (.40, .36, .78), (.28, .60, 1))]+[box(x-1.6, y-1, x+1.6, y+h*.2)])

def vane():                                             # 06 Vetrunge - Curonian weathervane
    px = 34
    pole = box(px-4, -14, px+4, 100)
    fl = box(20, 24, 128, 70)
    g = [fl.difference(fl.buffer(-3.6, join_style=2))]
    for cx in (45.5, 74, 102.5):                         # carved panels
        c = rhomb(16.5, 21, cx, 47)
        g += [c.difference(rhomb(12, 15.3, cx, 47)), rhomb(7.4, 9.4, cx, 47)]
        g += [line([(cx-13, 47), (cx+13, 47)], 2.4), line([(cx, 30), (cx, 64)], 2.4)]
    g += [box(58, 25, 61.6, 69), box(87, 25, 90.6, 69)]
    tail = Polygon([(127, 26), (168, 34), (150, 47), (168, 60), (127, 68)])
    g += [tail.difference(Polygon([(131.5, 31), (155, 35.6), (143.5, 47), (155, 58.4), (131.5, 63)])), rhomb(9.5, 7, 135, 47)]
    g += [Polygon([(20+i*9, 25), (29+i*9, 25), (24.5+i*9, 16)]) for i in range(12)]   # fringe
    y = 69                                              # skyline on the ridge
    g += [mv(mo.sun(11.5), px, 107), mv(mo.rays(11, 17, 12, .9), px, 107), mv(fan(line([(0, 0), (11, 0)], 1.8), 6), px, 107)]
    hx = 66; house = Polygon([(hx-13, y), (hx-13, y+13), (hx-16, y+13), (hx, y+27), (hx+16, y+13), (hx+13, y+13), (hx+13, y)])
    g += [house.difference(unary_union([box(hx-9.5, y+4, hx-3.5, y+11), box(hx+3.5, y+4, hx+9.5, y+11), rhomb(3, 3.4, hx, y+17.5)]))]
    g += [line([(hx-3, y+23.5), (hx+6, y+32)], 2.6), line([(hx+3, y+23.5), (hx-6, y+32)], 2.6)]
    g += [tree_shape(91, y, 25, 17)]
    bx = 115                                            # kurenas boat
    g += [Polygon([(bx-15, y+9.5), (bx-10, y), (bx+9, y), (bx+17, y+11), (bx+8, y+7.5), (bx-8, y+7.5)]), box(bx-1.3, y+6, bx+1.3, y+35),
          Polygon([(bx+2.6, y+11), (bx+2.6, y+32), (bx+16, y+15)]), Polygon([(bx-2.6, y+11), (bx-2.6, y+29), (bx-12, y+13)]),
          line([(bx, y+12), (bx+5, y+12.5)], 2.2), line([(bx, y+13), (bx-5, y+13.8)], 2.2), line([(bx, y+28), (bx+5, y+27)], 2.2), line([(bx, y+25), (bx-5, y+24)], 2.2),
          Polygon([(bx, y+31), (bx+8, y+33), (bx, y+35)])]
    s = unary_union(g+[pole]).buffer(.35).buffer(-.35)
    assert len(polys(s)) == 1, [p.bounds for p in polys(s)]
    save("06_vetrunge_vane", ext(s, 3.6)+ext(s.buffer(-.4), 4.0))
    L, B = 58, 27                                       # wave base, slot under the pole, weight under the flag
    def r(t, z):
        n = 2.6; q = (np.abs(np.cos(t)/L)**n+np.abs(np.sin(t)/B)**n)**(-1/n)
        return q-.32*z+.9*np.sin(TAU*z/4.5)*(z > .1)
    base = revolve(r, np.linspace(0, 18, 73), 240)
    slot = M.cube([8.4, 4.3, 30]).translate([-28-4.2, -2.15, 3.2])
    save("06_vetrunge_base", base-slot)

def strut_ornament(H, W, t, kind):
    w = 2.4; a, b = W/2, H/2
    f = lambda k, y=0: rhomb(a*k, b*k, 0, y).difference(rhomb(a*k, b*k, 0, y).buffer(-w, join_style=2))
    g = [f(1)]
    if kind == 0: g += [f(.62), rhomb(a*.24, b*.24), line([(-a+1, 0), (a-1, 0)], w)]
    if kind == 1: g += [f(.42, b*.52), f(.42, -b*.52), f(.42), line([(-a*.98, 0), (a*.98, 0)], w)]
    if kind == 2: g += [f(.5, b*.40), f(.5, -b*.40), line([(-a*.98, 0), (a*.98, 0)], w)]+[rhomb(a*.17, a*.17, s*a*.62, 0) for s in (1, -1)]
    g += [rhomb(a*.13, a*.13, s*a, 0) for s in (1, -1)]
    sp = box(-4, -b+2, 4, b-2)
    s = unary_union(g+[sp]).buffer(.3).buffer(-.3)
    sl = t+.3
    A = s.union(ring(4.6, 2.2, 0, b+2.2)).difference(box(-sl/2, -b-9, sl/2, .15))
    Bp = s.difference(box(-sl/2, -.15, sl/2, b+9))
    return A, Bp

def sodas():                                            # 07 Sodas - slot-together straw-garden ornaments
    for i, (H, W) in enumerate(((104, 74), (92, 62), (78, 74))):
        t = 2.4; A, B = strut_ornament(H, W, t, i)
        for g in (A, B): assert len(polys(g)) == 1, (i, len(polys(g)))
        save(f"07_sodas_{'abc'[i]}", ext(A, t)+ext(mv(B, W*1.13+3, 0), t))

def egle():                                             # 08 Egle - jewellery tree
    t = 3.2; H = 150
    tiers = [(12, 72, 34), (46, 60, 32), (78, 47, 29), (107, 33, 25)]
    g = [box(-7, -14, 7, 138)]
    for y, hw, h in tiers:
        for s in (1, -1):
            arm = Polygon([(0, y), (s*hw*.6, y-9), (s*(hw-4), y-9), (s*hw, y+1), (s*(hw-5), y-1.5), (s*hw*.6, y+.5), (0, y+h)])
            hol = [Point(s*(12+7.5*i), y+3.6-9*min((12+7.5*i)/(hw*.6), 1)*.88).buffer(1.25, 16) for i in range(int((hw-19)/7.5)+1)]
            win = Polygon([(s*10, y+8.5), (s*hw*.46, y+5.5), (s*10, y+h-10)]).buffer(-.3)
            g.append(arm.difference(unary_union(hol+[win])))
    g += [mv(mo.star8(11, 0), 0, 143), Point(0, 143).buffer(3)]
    s = unary_union(g).buffer(.4).buffer(-.4)
    sl = t+.3; mid = 66
    A = s.difference(box(-sl/2, -30, sl/2, mid+.15)); B = s.difference(box(-sl/2, mid-.15, sl/2, 200))
    B = B.difference(box(-30, 132, 30, 200))              # only one half carries the star
    for k, p in (("a", A), ("b", B)):
        assert len(polys(p)) == 1, (k, [q.bounds for q in polys(p)]); save(f"08_egle_tree_{k}", bev(p, t, .4))
    zs = np.concatenate([np.linspace(0, 16, 40)])
    R = 62; dish = revolve(lambda T, z: R-6+.55*z+1.3*np.sin(16*T)*np.minimum(z/6, 1), zs, 320)
    dish = dish-revolve(lambda T, z: R-9.4+.55*z, np.linspace(3, 17, 30), 192)
    dish = dish+cyl(15, 11, r2=12)
    c = [M.cube([14.5, sl+.1, 40], True).translate([0, 0, 23]).rotate([0, 0, a]) for a in (0, 90)]
    save("08_egle_base", cut(dish, c))

def snake_hooks():                                      # 10 Zalciu raktine - serpent key rack
    s = np.linspace(0, 1, 150); X = -78+156*s; per = 39
    Y = 12*np.cos(TAU*(X+78)/per)*np.minimum(1, (1-s)*6+.35)
    w = np.interp(s, [0, .3, .88, .93, .965, 1], [1.8, 6.6, 7.0, 6.2, 9.6, 5.0]); w = np.convolve(np.pad(w, 3, "edge"), np.ones(7)/7, "valid")
    ball = [M.sphere(1, 32).scale([a, a, max(4.5, a*.95)]).translate([x, y, 0]) for x, y, a in zip(X, Y, w)]
    body = union([M.batch_hull([ball[i], ball[i+1]]) for i in range(len(ball)-1)])
    dY = np.gradient(Y, X); parts = [body]; cuts = [M.cube([400, 400, 50], True).translate([0, 0, -25])]; diam = []
    for i in range(24, 128, 6):                          # diamond back pattern
        a = np.degrees(np.arctan(dY[i])); ext_h = ext(rhomb(4.0, 2.7), 20).rotate([0, 0, a]).translate([X[i], Y[i], w[i]*.95-.7])
        if min(abs(X[i]+78-per*(k+.5)) for k in range(4)) > 6.5: diam.append(ext_h)
    hx, hy = X[144], Y[144]
    for q in (1, -1): cuts.append(cyl(1.3, 9, hx+2, hy+q*4.2, 5.0, n=24))
    crown = Polygon([(-6, 0), (-7.5, 11), (-3.6, 6.5), (0, 13), (3.6, 6.5), (7.5, 11), (6, 0)])
    parts.append(bev(crown, 6, .6).translate([hx-3, hy+7, 0]))
    pegs = []                                           # up-swept fin hooks at the lower bends, no supports
    prof = Polygon([(-7.5, -3), (5.5, -3), (3.8, 14), (6, 20), (13.5, 28), (13.5, 32), (9.5, 32), (0, 23.5), (-3.6, 15)]).buffer(1.5).buffer(-1.5).buffer(-.8).buffer(.8)
    for k in range(4):
        x = -78+per*(k+.5); y = -12*np.interp((x+78)/156, s, np.minimum(1, (1-s)*6+.35))
        half = bev(prof, 4.2, 1.0); fin = half+half.mirror([0, 0, 1])
        pegs.append(fin.rotate([90, 0, 90]).translate([x, y, 0]))   # profile x->Y, y->Z
    body = cut(body, diam)
    parts[0] = body
    for x in (-78+per, -78+3*per):                         # screws at two upper bends
        parts.append(cyl(8.2, 6.2, x, 12, n=64)); cuts += [cyl(2.3, 60, x, 12, -1, n=32), cyl(2.3, 2.6, x, 12, 3.7, r2=4.9, n=48), cyl(4.9, 30, x, 12, 6.2, n=48)]
    m = cut(union(parts+pegs), cuts)
    save("10_zalciu_raktine", m)

def text_shape(t, h):
    from matplotlib.textpath import TextPath; from matplotlib.font_manager import FontProperties
    f = os.path.join(ROOT, "..", "unwritten-tribes", "assets", "Montserrat800.ttf")
    q = [np.asarray(c) for c in TextPath((0, 0), t, size=100, prop=FontProperties(fname=f)).to_polygons()]
    turn = lambda c: np.sum(c[:-1, 0]*c[1:, 1]-c[1:, 0]*c[:-1, 1])
    main = np.sign(turn(max(q, key=lambda c: abs(turn(c)))))   # glyph contours may overlap: union the outlines, then cut the counters
    r = unary_union([Polygon(c).buffer(0) for c in q if turn(c)*main > 0]).difference(unary_union([Polygon(c).buffer(0) for c in q if turn(c)*main < 0]))
    r = r.buffer(-.15).buffer(.3).buffer(-.15)
    k = h/(r.bounds[3]-r.bounds[1]); r = aff.scale(r, k, k, origin=(0, 0)); b = r.bounds
    return mv(r, -(b[0]+b[2])/2, -(b[1]+b[3])/2)

def horse():
    """Gable horse head; origin at the board end, x along the board, y up."""
    from scipy.interpolate import splprep, splev
    p = np.array([(-2, -6), (4, -6.5), (12, -4.5), (19, -4), (25, -8), (30, -13), (34, -14), (37, -11), (35, -5), (31, 3), (27, 10), (24, 14)])
    q = np.array([(20, 14.5), (13, 15.5), (6, 13), (-2, 6)])
    def sp(a): u = splprep(a.T, s=0, k=3)[0]; return np.stack(splev(np.linspace(0, 1, 80), u), -1)
    ears = [(24.5, 22), (20, 14.5)]
    return Polygon(np.vstack([sp(p), ears, sp(q)])).buffer(0)

def house(text="27"):                                   # 11 Zirgeliai - personalised house number
    W, wall, rise = 164, 82, 42; a = np.degrees(np.arctan2(rise, W/2))
    body = Polygon([(-72, 0), (72, 0), (72, wall-4), (0, wall+rise-4), (-72, wall-4)])
    L = np.hypot(W/2, rise)
    beam = box(0, -6, L+13, 6).union(mv(horse(), L+13, 0))
    r = mv(rot(beam, a), -W/2, wall-4); l = mirx(r)
    end = unary_union([rhomb(6.5, 6.5, s*(W/2-1), wall-4) for s in (1, -1)])
    base = unary_union([body, r, l, end]).buffer(1.2, join_style=1)
    over = l.difference(r.buffer(1.1))                  # right board crosses over the left one
    eyes = [mv(rot(Point(L+13+25.5, 4.5).buffer(1.5), a, (0, 0)), -W/2, wall-4)]; eyes.append(mirx(eyes[0]))
    frame = body.buffer(-3.2, join_style=2).difference(body.buffer(-5.8, join_style=2)).difference(unary_union([r, l]).buffer(1.5)).intersection(box(-99, 0, 99, wall-15))
    n = text_shape(text, 50); lim = 116
    if n.bounds[2]-n.bounds[0] > lim: n = aff.scale(n, *(2*[lim/(n.bounds[2]-n.bounds[0])]), origin=(0, 0))
    n = mv(n, 0, 39)
    s = mv(mo.sun(12.5), 0, 84)
    top = unary_union([r, over, frame, n, s]).difference(unary_union(eyes))
    m = ext(base, 4)+bev(top, 3.0, .4, 4)
    h = [f for x in (-60, 60) for f in (cyl(2.4, 30, x, 71, -1, n=32), cyl(2.4, 2.4, x, 71, 1.6, r2=4.8, n=48), cyl(4.8, 9, x, 71, 4, n=48))]
    m = cut(m, h)
    save("11_zirgeliai_number_"+"".join(c for c in text if c.isalnum()), m)

if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "house": house(*a[1:2])
    else:
        for k in a or ["coasters", "vane", "sodas", "egle", "snake_hooks", "house"]: globals()[k]()
