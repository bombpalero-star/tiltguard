"""JUODELIAI – 22 gaminiai medienos įmonės biurui ir cechui. Motyvas: rievės, lentos, padėklai."""
from lib3d import *
B = "JUODELIAI"; T = lambda s=B, **k: text(s, "J", **k)
G = lambda pts, w: U(*[yz(poly([(y, z-w), (y+w*s, z), (y, z+w)]), 400) for y, z, s in pts])

def p01():  # segtuvų / A4 stovas
    w, d, h, t = 84, 240, 200, 2.6
    side = poly([(-d/2, 0), (d/2, 0), (d/2, h), (d/2-70, h), (-d/2, 85)])
    b = yz(side.offset(-5, R, 2, 32).offset(5, R, 2, 32), w)
    b -= at(box(w-2*t, d-2*t, h+20, z=t))
    b -= yz(rhombs(side ^ C.square((d-20, h-30)).translate((-d/2+10, 14)), 36, 7), w+10)
    return b, front(T(w=70), -d/2, z=55)
def p02():  # A4 rūšiuoklė
    b = slab(rr(230, 132, 6), 3.6)
    for i, h in enumerate((62, 88, 114, 140)):
        y = -58+i*37
        p = xz(poly([(-105, 0), (105, 0), (105, h-14), (91, h), (-91, h), (-105, h-14)]), 2.6, y)
        if i: p -= xz(rhombs(C.square((190, h-30)).translate((-95, 14)), 38, 8), 20, y-8)
        b = U(b, p)
        for x in (-1, 1): b = U(b, yz(poly([(y-9, 3), (y+11.6, 3), (y+2.6, 26), (y, 26)]), 2.6).translate((x*103.3, 0, 0)) ^ box(230, 124, 80))
    return b, front(T(w=170), -58, z=34)
def p03():  # sieninė A4 kišenė
    w, d, h, t = 236, 34, 150, 2.8
    b = U(slab(rr(w, d, 5), h, top=False), xz(rr(w, 200, 10).translate((0, 100)), t, d/2-t))
    b -= ex(rr(w-2*t, d-2*t, 3), 300, t) ^ box(400, 400, 300)
    b = U(b, xz(rr(w, 200, 10).translate((0, 100)), t, d/2-t))
    for x in (-80, 80): b -= U(cyl(4.4, 60).rotate((90, 0, 0)).translate((0, 40, 0)), M.cylinder(2.3, 4.5, 2.2).rotate((-90, 0, 0)).translate((0, d/2-t-.01, 0))).translate((x, 0, 180))
    b -= xz(rhombs(C.square((210, 34)).translate((-105, 100)), 20, 5), 20, -d/2-8)
    return b, front(T(w=195), -d/2, z=58)
def p04():  # rašiklių stovas „rąstas“
    a = np.linspace(0, 2*math.pi, 420, endpoint=False)
    r = 44+1.1*np.sin(15*a)+.9*np.sin(26*a+1)
    log = C.non_zero([np.stack([r*np.cos(a), r*np.sin(a)], 1)])
    b = U(ex(log, 96), M.batch_hull([cyl(88, .1, z=30), cyl(94, 28, z=33), cyl(88, .1, z=64)]))
    b -= ex(rings(42, 4.5, 1.0, 3), 5, 95.2)
    b -= cyl(34, 100, z=3)
    for i in range(6): b -= cyl(19, 100, 30*math.cos(i*math.pi/3), 30*math.sin(i*math.pi/3), 3)
    return b, wrap(T(w=88), 47, 47)
def p05():  # stalo organizatorius
    b = U(slab(rr(200, 110, 6), 42), at(slab(rr(200, 48, 6), 92), 0, 31))
    for x, w in ((-66, 60), (0, 64), (66, 60)): b -= at(ex(rr(w, 40, 3), 120, 3), x, 31)
    b -= at(ex(rr(92, 52, 3), 120, 3), -50, -24.4); b -= at(ex(rr(92, 52, 3), 120, 3), 50, -24.4)
    b -= G([(-55, z, 1) for z in (6, 36)], 1.2)
    return b, front(T(w=150), -55, z=21)
def _wedge(w, d, h1, h2, slot, depth, tilt, y0):
    b = yz(poly([(-d/2, 0), (d/2, 0), (d/2, h2), (-d/2+8, h2), (-d/2, h1)]).offset(-2, R).offset(2, R), w)
    return b - box(w+20, slot, 200).translate((0, 0, 0)).rotate((-tilt, 0, 0)).translate((0, y0, h2-depth))
def p06():  # vizitinių stovas
    b = _wedge(104, 46, 26, 30, 16, 22, 14, 2)
    for x in (-1, 1): b = U(b, at(slab(rr(5, 46, 2), 38), x*52))
    b -= ex(rings(60, 6, 1.1, 5, 30), 3, 28.9) ^ box(98, 46, 60)
    return b, front(T(w=88), -23, z=13)
def p07():  # vizitinių dėžutė su dangteliu
    ow, od, h = 95, 64, 24
    a = slab(rr(ow, od, 5), h, top=False) - ex(rr(ow-4.4, od-4.4, 3), 60, 2)
    a -= xz(circ(24).translate((0, h+3)), 100, -50)
    lid = U(slab(rr(ow, od, 5), 2.6, top=False), ex(rr(ow-4.8, od-4.8, 3)-rr(ow-8.4, od-8.4, 2), 4.5, 2.5))
    lid = at(lid, 0, 76)
    return U(a, lid), inlay(T(w=68), 0, 76)
def p08():  # lipnių lapelių dėžutė
    b = slab(rr(86, 104, 5), 34) - ex(rr(79, 79, 2), 60, 3).translate((0, -9, 0)) - box(74, 11, 60, 0, 42, 6)
    b -= yz(circ(34).translate((-9, 38)), 200)
    b -= G([(-52, 5, 1), (-52, 29, 1)], 1)
    return b, front(T(w=70), -52, z=17)
def p09():  # stalo lentelė
    b = yz(poly([(-26, 0), (26, 0), (5, 58), (-1, 58)]).offset(-1.5, R).offset(1.5, R), 210)
    a = math.degrees(math.atan2(25, 58))
    def f(cs, z): return cs.extrude(1.4).translate((0, 0, -.6)).rotate((90-a, 0, 0)).translate((0, -26+25*z/58, z))
    return b, U(f(T(w=180), 34), f(T("ADMINISTRACIJA", h=6.5), 10))
def p10():  # telefono stovas
    pr = poly([(-45, 0), (50, 0), (50, 6), (8, 9), (31, 98), (25, 100), (-9, 9), (-27, 9), (-27, 22), (-45, 22)]).offset(-1, R).offset(1, R)
    b = yz(pr, 78)
    for x in (-33, 33): b = U(b, yz(poly([(8, 5), (48, 5), (26.5, 82)]), 5).translate((x, 0, 0)))
    b -= box(16, 36, 60, 0, -10, 9.01)  # laido išpjova
    return b, U(front(T(w=70), -45, z=11))
def p11():  # brėžinių (ritinių) stovas
    s, W = 27, 3; hexa = C.non_zero([[(s*math.cos(math.radians(30+60*i)), s*math.sin(math.radians(30+60*i))) for i in range(6)]])
    px = s*math.sqrt(3)+W; cs = [(-px, 0), (0, 0), (px, 0), (-px/2, px*.866), (px/2, px*.866)]
    out = C(); inn = C()
    for x, y in cs: out += hexa.offset(W, V).translate((x, y)); inn += hexa.translate((x, y))
    b = ex(out.offset(-2, R).offset(2, R), 120) - ex(inn, 200, 3)
    y0 = -(s+W)-1
    b = U(b, at(slab(rr(150, 10, 2), 34), 0, y0+5) - ex(inn, 60, 3))
    return b, front(T(w=130), y0, z=17)
def p12():  # kabelių laikiklis
    b = slab(rr(120, 30, 4), 28)
    for x in range(-48, 49, 24): b -= U(xz(circ(7.4).translate((x, 20.5)), 60, -30), box(4.6, 60, 20, x, 0, 20), xz(poly([(x-2.3, 24), (x+2.3, 24), (x+5, 28.1), (x-5, 28.1)]), 60, -30))
    return b, front(T(w=82, h=9), -15, z=8.5)
def p13():  # raktų pakabukas – lentelė
    b = slab(rr(78, 24, 5), 3.6, c=.5) - cyl(5, 20, -33, 0, -2)
    b -= at(ex(rings(30, 3, .9, 4, 6), 5, 3.1), -33) ^ box(15, 23, 20, -32) - cyl(9, 20, -33, 0, -2)
    return b, ontop(T(w=52), 3.6, 9)
def p14():  # raktinė
    b = slab(rr(230, 78, 8), 5)
    for x in (-105, 105): b -= screw(x, 27, 5)
    for x in range(-88, 89, 44):
        b = U(b, U(cyl(15, 5, d2=10), cyl(9, 30), M.sphere(6.2, 48).translate((0, 0, 30))).rotate((-18, 0, 0)).translate((x, -20, 3)).trim_by_plane((0, 0, 1), 1))
    b -= ex(U2([C.square((214, 1.1), True).translate((0, y)) for y in (-3, 38-3)]), 5, 4.3)
    return b, ontop(T(w=180), 5, 0, 16)
def U2(l):
    o = l[0]
    for i in l[1:]: o += i
    return o
def p15():  # padėkliukas – rievės
    b = slab(circ(98), 5) - cyl(90, 9, z=3.4)
    b = U(b, ex((rings(44.5, 4.6, 1.5, 11, 5)) - C.square((88, 21), True), 1.4, 3.2))
    return b, ontop(T(w=74), 3.4, up=1.2)
def p16():  # sąvaržėlių dubenėlis
    o = C.non_zero([[(50*math.cos(math.radians(22.5+45*i)), 50*math.sin(math.radians(22.5+45*i))) for i in range(8)]]).scale((1.35, 1))
    b = slab(o, 30) - M.batch_hull([ex(o.scale((.55, .55)), .1, 3), ex(o.offset(-6, R), .1, 20), ex(o.offset(-3, R), 1, 30)])
    return b, front(T(w=45), -50*math.cos(math.radians(22.5)), z=15)
def p17():  # sukraunama dėžutė smulkmenoms
    w, d, h, t = 110, 150, 72, 2.4
    core = M.batch_hull([ex(rr(w-2*t-1, d-2*t-1, 3), 3), ex(rr(w, d, 5), h-6, 6)])
    b = core - ex(rr(w-2*t, d-2*t, 3), 200, 6)
    b -= yz(poly([(-200, 40), (-52, 40), (-24, h+1), (-200, h+1)]), 300)
    return b, front(T(w=92), -d/2, z=23)
def p18():  # dailidės pieštukų stovas „lentų rietuvė“
    b = U(*[at(slab(rr(120+(i % 2)*2, 62+(i % 2)*2, 2), 12.6, c=1.2), z=i*12.4) for i in range(6)])
    for i in range(5): b -= box(17, 9.5, 200, -44+i*22, 14, 4)
    for i in range(7): b -= cyl(9, 200, -45+i*15, -4, 4)
    b -= box(104, 9, 200, 0, -18.5, 48)
    b = U(b, M.batch_hull([box(96, .1, 26, 0, -30, 24), box(94, 1, 20, 0, -32.3, 27)]))
    return b, front(T(w=84), -32.8, z=37)
def p19():  # ausinių laikiklis po stalu
    pr = poly([(-30, 0), (30, 0), (30, -6), (6, -6), (6, -52), (46, -52), (46, -38), (52, -38), (52, -59), (-1, -59), (-1, -6), (-30, -6)]).offset(-1.2, R).offset(1.2, R)
    b = yz(pr, 34)
    for y in (-20, 20): b -= U(cyl(4.4, 30, 0, y, -20), cyl(9, 2.4, 0, y, -6.01, 4.4))
    b -= cyl(10, 20, 0, 20, -65)  # atsuktuvo prieiga
    t = front(T(w=44, h=16).rotate(90), -1, z=-32)
    f = lambda m: m.rotate((0, 90, 0)).translate((0, 0, 17))
    return f(b), f(t)
def p20():  # lentynų etiketės, 3 vnt.
    b, t = [], []
    for i in range(3):
        y = i*48; q = slab(rr(110, 44, 3), 2.4, c=.4)
        for yy, s in ((-19.5, 1), (8, -1)): q = U(q, yz(poly([(yy-1.6*s, 2), (yy-1.6*s, 5.6), (yy+2.6*s, 5.6), (yy+2.6*s, 5.2), (yy, 3.2), (yy, 2)]), 106))
        q = U(q, box(2, 28, 3.6, -52, -6, 2)); b.append(at(q, 0, y)); t.append(ontop(T(h=6.5), 2.4, 0, y+15.5))
    return U(*b), U(*t)
def p21():  # durų lentelė
    b = slab(rr(190, 90, 6), 4)
    b -= ex(rings(120, 7, 1.2, 9, 20).translate((95, 45)), 5, 3.3) ^ box(182, 82, 20)
    b = U(b, slab(rr(150, 56, 4), 4.6, c=.5)); 
    for x in (-85, 85): b -= screw(x, 0, 4)
    return b, U(ontop(T(w=134), 4.6, 0, 9), ontop(T("BIURAS", h=10), 4.6, 0, -15))
def p22():  # mini padėklas 1:8 – vizitinėms / puodeliui
    b = []
    for y in (-44, 0, 44): b.append(at(slab(rr(150, 12.5, .8), 2.8, c=.4), 0, y))
    for x in (-66, 0, 66):
        for y in (-44, 0, 44): b.append(box(18, 12.5, 10.5, x, y, 2.6))
        b.append(box(18, 100, 3, x, 0, 13))
    for y, w in ((-41, 18), (-20.5, 12.5), (0, 18), (20.5, 12.5), (41, 18)): b.append(box(150, w, 3, 0, y, 15.8))
    # spausdinamas apverstas: dentelis guli ant stalo, tekstas įleistas
    return U(*b).rotate((0, 180, 0)).translate((0, 0, 18.8)), inlay(T(w=110, h=13))

ITEMS = [
 (p01, "a4-segtuvu-stovas", "A4 dokumentų stovas", "juoda", "geltona"),
 (p02, "a4-rusiuokle-4-skyriai", "A4 rūšiuoklė, 4 skyriai", "juoda", "balta"),
 (p03, "sienine-a4-kisene", "Sieninė A4 kišenė", "pilka", "juoda"),
 (p04, "rasikliu-stovas-rastas", "Rašiklių stovas „Rąstas“", "geltona", "juoda"),
 (p05, "stalo-organizatorius", "Stalo organizatorius", "juoda", "geltona"),
 (p06, "viziciu-stovas", "Vizitinių kortelių stovas", "balta", "juoda"),
 (p07, "viziciu-dezute-su-dangteliu", "Vizitinių dėžutė su dangteliu", "juoda", "geltona"),
 (p08, "lipniu-lapeliu-dezute", "Lipnių lapelių dėžutė 76×76", "geltona", "juoda"),
 (p09, "stalo-lentele-administracija", "Stalo lentelė „Administracija“", "juoda", "balta"),
 (p10, "telefono-stovas", "Telefono stovas", "raudona", "balta"),
 (p11, "breziniu-stovas", "Brėžinių ritinių stovas", "pilka", "geltona"),
 (p12, "kabeliu-laikiklis", "Kabelių laikiklis, 5 vietos", "juoda", "geltona"),
 (p13, "raktu-pakabukas", "Raktų pakabukas „Lenta“", "geltona", "juoda"),
 (p14, "raktine-5-kabliukai", "Sieninė raktinė, 5 kabliukai", "juoda", "geltona"),
 (p15, "padekliukas-rieves", "Puodelio padėkliukas „Rievės“", "geltona", "juoda"),
 (p16, "savarzeliu-dubenelis", "Sąvaržėlių dubenėlis", "raudona", "balta"),
 (p17, "sukraunama-dezute", "Sukraunama dėžutė smulkmenoms", "pilka", "juoda"),
 (p18, "dailides-piestuku-stovas", "Dailidės pieštukų stovas", "geltona", "juoda"),
 (p19, "ausiniu-laikiklis", "Ausinių laikiklis po stalu", "juoda", "balta"),
 (p20, "lentynu-etiketes-3vnt", "Lentynų etiketės, 3 vnt.", "balta", "juoda"),
 (p21, "duru-lentele-biuras", "Durų lentelė „Biuras“", "juoda", "geltona"),
 (p22, "mini-padeklas", "Mini padėklas 150×100", "geltona", "juoda"),
]
