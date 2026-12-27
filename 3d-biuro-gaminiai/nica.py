"""NICA – 22 gaminiai kavinei. Motyvas: Viduržemio bangos ir arkos."""
from lib3d import *
B = "NICA"; T = lambda s=B, **k: text(s, "N", **k)
def flute(w, d, h, n, r=10, amp=1.1): return ex(wavy(rr(w-2*amp, d-2*amp, r), amp, n), h)

def p01():  # meniu stovas
    b = slab(rr(160, 56, 12), 24, c=1.5) - box(200, 3.4, 60).rotate((-10, 0, 0)).translate((0, 4, 6))
    b -= ex(U2([wave(130, 1.6, 16, 1.2).translate((0, y)) for y in (19.5, 24)]), 5, 23.2)
    return b, front(T(h=13), -28, z=12)
def U2(l):
    o = l[0]
    for i in l[1:]: o += i
    return o
def p02():  # staliukų numeriai 1–6
    b, t = [], []
    for i in range(6):
        x, y = (i % 3-1)*58, (i//3)*34
        q = xz(arch(46, 72), 16, -8) - xz(arch(37, 67).translate((0, 11)) ^ C.square((60, 56)).translate((-30, 11)), 2, -9)
        b.append(at(q, x, y)); t += [at(U(front(T(str(i+1), h=28), -7, z=38), front(T(h=5.6), -8, z=5.6)), x, y)]
    return U(*b), U(*t)
def p03():  # QR kodo stovas
    f = xz(rr(98, 128, 8).translate((0, 64)), 4, 0)
    f = U(f, *[xz(rr(5, 92, 1).translate((x, 78)), 3, -2.4) for x in (-45.5, 45.5)], *[xz(poly([(x, 32), (x+s*8.5, 35), (x+s*8.5, 121), (x, 124)]), 1.6, -3.9) for x, s in ((-48, 1), (48, -1))],
          M.batch_hull([box(96, 2.6, 5, 0, -1, 32), box(96, .2, .1, 0, .1, 29)]))
    f = f.rotate((-12, 0, 0)).translate((0, -10, 3)); t = front(T(h=15), 0, z=17).rotate((-12, 0, 0)).translate((0, -10, 3))
    b = U(f, slab(rr(110, 62, 12), 6), yz(poly([(-8, 5), (24, 5), (9, 70)]), 6)).trim_by_plane((0, 0, 1), 0)
    return b, t
def p04():  # servetėlių laikiklis
    b = slab(rr(150, 62, 12), 6)
    for y in (-25, 20):
        s = arch(136, 100) 
        w = xz(s, 5, y)
        if y > 0: w -= xz(U2([drop(20, k).translate((x, 14)) for x, k in ((-44, 42), (-22, 62), (0, 70), (22, 62), (44, 42))]), 30, y-10)
        else: w -= xz(U2([wave(200, 2.5, 22, 1.6).translate((0, z)) for z in (70, 77, 84, 91)]) ^ s.offset(-4, V), 1, y-.2)
        b = U(b, w)
    return b, front(T(h=30), -25, z=36)
def p05():  # cukraus pakelių dėžutė
    b = U(flute(116, 76, 52, 44), at(slab(rr(74, 8, 2), 52, top=False), 0, -35))
    b -= ex(rr(108, 68, 8), 100, 2.6)
    return b, front(T(h=18), -39, z=26)
def p06():  # maišiklių / šiaudelių stovas
    b = U(ex(wavy(circ(74), 1.4, 28), 96), M.batch_hull([cyl(74, .1, z=26), cyl(78.4, 34, z=30), cyl(74, .1, z=68)]))
    b -= cyl(67, 200, z=3)
    return b, wrap(T(h=21), 39.2, 47)
def p07():  # sąskaitos padėklas
    b = slab(rr(210, 120, 16), 14) - ex(rr(202, 112, 12), 40, 2.6)
    b = U(b, ex(U2([wave(196, 2.2, 28, 1.4).translate((0, y)) for y in (30, 37, 44)]), 1.2, 2.2))
    b = U(b, slab(rr(84, 10, 4), 12, 0).translate((-50, 14, 0)) - box(100, 1.6, 40, -50, 14, 4))
    return b, ontop(T(h=28), 2.6, 38, -20, up=1)
def p08():  # arbatpinigių dėžutė su dangčiu
    a = U(flute(92, 92, 98, 40), at(slab(rr(76, 8, 2), 98, top=False), 0, -43)) - ex(rr(84, 84, 8), 200, 2.8)
    l = U(slab(rr(94, 94, 11), 3, top=False), ex(rr(83.5, 83.5, 8)-rr(79, 79, 6), 6, 2.9)) - ex(rr(36, 4.5, 2), 20, -1)
    return U(a, at(l, 106)), U(front(T(h=20), -47, z=60), front(T("ARBATPINIGIAI", w=68), -47, z=30))
def p09():  # padėkliukas – banga
    o = wavy(circ(96), 1.8, 20)
    b = ex(o.offset(-.6), .6)+ex(o, 4.6, .6) - cyl(86, 9, z=3.4)
    k = U2([wave(100, 2.4, 20, 1.6).translate((0, y)) for y in (-34, -26, -18, 18, 26, 34)]) ^ circ(86.4)
    return U(b, ex(k, 1.4, 3.2)), ontop(T(h=21), 3.4, 0, 0, up=1.2)
def p10():  # padėkliukų laikiklis
    b = slab(circ(112), 48) - cyl(103, 90, z=3) 
    b -= xz(drop(44, 90).translate((0, 9)), 60, 10)
    b -= yz(drop(44, 90).translate((0, 9)), 200)
    return b, wrap(T(h=20), 56, 25)
def p11():  # „Rezervuota“
    b = yz(poly([(-26, 0), (26, 0), (3, 62), (-3, 62)]).offset(-1.5, R).offset(1.5, R), 160); a = math.degrees(math.atan2(23, 62))
    def f(cs, z): return cs.extrude(1.4).translate((0, 0, -.6)).rotate((90-a, 0, 0)).translate((0, -26+23*z/62, z))
    t = U(f(T("REZERVUOTA", w=138), 37), f(T(h=9), 13)); 
    return b, U(t, f(T(h=26), 32).rotate((0, 0, 180)))
def p12():  # atidaryta / uždaryta
    s = rr(190, 84, 14)
    b = slab(s, 4.4, c=.6)
    for x in (-72, 72): b -= cyl(6, 20, x, 32, -3)
    b = U(b, ex((s.offset(-3)-s.offset(-4.6)) - circ(12).translate((-72, 32)) - circ(12).translate((72, 32)), .8, 4.4))
    t = U(ontop(T("ATIDARYTA", w=160), 4.4, 0, 6), ontop(T(h=9), 4.4, 0, -26))
    return b, t, U(inlay(T("UŽDARYTA", w=160), 0, 4), inlay(T(h=9), 0, -26))
def p13():  # Wi-Fi lentelė
    b = U(slab(rr(116, 48, 12), 6), xz(arch(104, 124), 7, -3.5))
    k = circ(8)
    for r in (13, 22, 31): k += (circ(2*r+5)-circ(2*r-3)) ^ poly([(0, 0), (60, 60), (-60, 60)])
    b = U(b, xz(rr(88, 22, 4).translate((0, 24)) - rr(84, 18, 3).translate((0, 24)), 1.4, -4.7))
    return b, U(front(k.translate((0, 72)), -3.5), front(T("WI-FI", h=9), -3.5, 0, 56), front(T(h=6), -3.5, 0, 43.5))
def p14():  # užsakymų lapelių laikiklis
    b = yz(poly([(-30, 0), (30, 0), (30, 40), (4, 40), (4, 24), (-30, 24)]).offset(-1.5, R).offset(1.5, R), 210)
    for y, z in ((-12, 24), (16, 40)): b -= box(300, 1.8, 60).rotate((-12, 0, 0)).translate((0, y, z-14))
    for x in (-1, 1): b = U(b, at(slab(rr(6, 62, 2), 42), x*105))
    return b, front(T(h=14), -30, z=12)
def p15():  # sąskaitų rūšiuoklė A5
    b = slab(rr(180, 100, 14), 5)
    for y, h in ((-44, 92), (-6, 112), (32, 132)):
        s = arch(160, h) if h > 81 else C(); w = xz(s, 3.6, y)
        if h > 92: w -= xz(U2([drop(24, k).translate((x, 16)) for x, k in ((-52, h-62), (-26, h-42), (0, h-34), (26, h-42), (52, h-62))]), 20, y-8)
        b = U(b, w)
    return b, U(front(T("SĄSKAITOS", w=116), -44, z=26), front(T(h=20), -44, z=56))
def p16():  # rašiklių stovas – susukta banga
    o = wavy(circ(74), 3.2, 9)
    b = o.extrude(100, 60, 70) - o.offset(-2.8).extrude(100, 60, 70).trim_by_plane((0, 0, 1), 3)
    b = U(b, M.batch_hull([cyl(83, 24), cyl(74, .1, z=28)]) - cyl(65, 60, z=3))
    return b, wrap(T(h=14), 41.5, 12.5)
def p17():  # lojalumo kortelių stovas, 2 aukštų
    b = yz(poly([(-32, 0), (32, 0), (32, 46), (0, 46), (0, 26), (-32, 26)]).offset(-1.5, R).offset(1.5, R), 102)
    for y, z in ((-14, 26), (17, 46)): b -= box(93, 13, 90).rotate((-10, 0, 0)).translate((0, y, z-20)) 
    return b, front(T(h=15), -32, z=13)
def p18():  # raktų pakabukas – puodelis
    cup = poly([(-19, 15), (19, 15), (14, -15), (-14, -15)]).offset(-4, R).offset(4, R)
    h = (circ(22)-circ(11.5)).translate((20, 2))
    b = ex((cup+h).offset(-.4), .4)+ex((h-cup.offset(-.5))+cup, 3.2, .4)
    b = U(b, ex(rr(44, 4, 2).translate((0, -19))+C.square((16, 8), True).translate((0, -16)), 3.6))
    return b, ontop(T(w=27), 3.6, 0, 0)
def p19():  # planšetės stovas užsakymams
    pr = poly([(-50, 0), (78, 0), (78, 7), (16, 11), (66, 128), (59, 131), (3, 11), (-26, 11), (-26, 24), (-50, 24)]).offset(-1.2, R).offset(1.2, R)
    b = yz(pr, 170)
    for x in (-70, 70): b = U(b, yz(poly([(14, 6), (76, 6), (60, 112)]), 6).translate((x, 0, 0)))
    b -= xz(U2([drop(30, 92).translate((x, 24)) for x in (-38, 0, 38)]), 300, 5) ^ yz(poly([(3, 11), (16, 11), (66, 130), (56, 130)]).offset(8), 160)
    b = U(b, *[yz(poly([(14, 6), (76, 6), (60, 112)]), 6).translate((x, 0, 0)) for x in (-70, 70)])
    return b, front(T(h=14), -50, z=12.5)
def p20():  # stalo dėtuvė su rankena
    b = U(flute(190, 116, 44, 60, 14), at(slab(rr(110, 8, 2), 44, top=False), 0, -55))
    for x, y, w, d in ((-46.5, -28, 87, 48), (46.5, -28, 87, 48), (0, 28, 180, 48)): b -= at(ex(rr(w, d, 8), 90, 2.8), x, y)
    b = U(b, xz(arch(104, 132), 7, -3.5) - xz(drop(60, 42).translate((0, 82)), 30, -15))
    return b, front(T(h=22), -59, z=22)
def p21():  # vazelė
    z = np.linspace(0, 120, 90); r = 34+7*np.sin(z/120*math.pi*1.15)+1.5*np.sin(z/120*2*math.pi*8)*np.clip((z-42)/8, 0, 1)
    pr = lambda k, z0: C.non_zero([[(0, z0)]+[(a-k, max(c, z0)) for a, c in zip(r, z)]+[(0, 120)]]).revolve(120)
    b = pr(0, 0) - pr(2.6, 3) - cyl(50, 10, z=118)
    b = U(b, M.batch_hull([cyl(66, .1), cyl(82, 24, z=11), cyl(76, .1, z=39)]) - pr(2.6, 3))
    return b, wrap(T(h=16), 41, 23)
def p22():  # erdvinis ženklas
    b = slab(rr(190, 50, 3), 12, c=1.2)
    b -= ex(U2([wave(170, 1.6, 17, 1.2).translate((0, y)) for y in (-17, -12, -7)]), 5, 11.2)
    c = T(h=64, w=160, track=.06); z = c.bounds()[1]
    f = lambda m: m.rotate((-90, 0, 0))  # spausdinama paguldžius ant nugaros – be atramų
    return f(b), f(xz(c.translate((0, 10-z)), 18, 7))

ITEMS = [
 (p01, "meniu-stovas", "Meniu stovas A5/A4", "balta", "mėlyna"),
 (p02, "staliuku-numeriai-1-6", "Staliukų numeriai 1–6", "turkio", "balta"),
 (p03, "qr-kodo-stovas", "QR kortelės stovas", "balta", "turkio"),
 (p04, "serveteliu-laikiklis", "Servetėlių laikiklis", "mėlyna", "balta"),
 (p05, "cukraus-pakeliu-dezute", "Cukraus pakelių dėžutė", "turkio", "balta"),
 (p06, "maisikliu-stovas", "Maišiklių / šiaudelių stovas", "geltona", "mėlyna"),
 (p07, "saskaitos-padeklas", "Sąskaitos padėklas", "mėlyna", "geltona"),
 (p08, "arbatpinigiu-dezute", "Arbatpinigių dėžutė su dangčiu", "geltona", "mėlyna"),
 (p09, "padekliukas-banga", "Puodelio padėkliukas „Banga“", "turkio", "balta"),
 (p10, "padekliuku-laikiklis", "Padėkliukų laikiklis", "balta", "turkio"),
 (p11, "rezervuota", "Lentelė „Rezervuota“", "mėlyna", "balta"),
 (p12, "atidaryta-uzdaryta", "Durų lentelė „Atidaryta / Uždaryta“", "turkio", "balta"),
 (p13, "wifi-lentele", "Wi-Fi lentelė", "balta", "mėlyna"),
 (p14, "uzsakymu-lapeliu-laikiklis", "Užsakymų lapelių laikiklis", "raudona", "balta"),
 (p15, "saskaitu-rusiuokle", "Sąskaitų rūšiuoklė, A5", "turkio", "balta"),
 (p16, "rasikliu-stovas-banga", "Rašiklių stovas „Banga“", "violetinė", "balta"),
 (p17, "lojalumo-korteliu-stovas", "Lojalumo kortelių stovas", "geltona", "mėlyna"),
 (p18, "raktu-pakabukas-puodelis", "Raktų pakabukas „Puodelis“", "mėlyna", "balta"),
 (p19, "plansetes-stovas", "Planšetės stovas užsakymams", "balta", "mėlyna"),
 (p20, "stalo-detuve", "Stalo dėtuvė su rankena", "turkio", "balta"),
 (p21, "vazele", "Vazelė sausoms gėlėms", "violetinė", "balta"),
 (p22, "erdvinis-zenklas", "Erdvinis stalo ženklas", "turkio", "geltona"),
]
