#!/usr/bin/env python3
"""33 personalizuoti vaiko kambario daiktai -> STL (mm, Z aukstyn, be atramu).
Naudojimas:  python3 generate.py --name "Elžbieta" --age 6 --out stl_elzbieta
Reikia:      pip install numpy manifold3d matplotlib trimesh
"""
import argparse, math, os, re, unicodedata
import numpy as np, trimesh
from manifold3d import Manifold as M, CrossSection as CS, JoinType
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties

Q = 96  # segmentai apskritime
HERE = os.path.dirname(os.path.abspath(__file__))
FONT = FontProperties(fname=os.path.join(HERE, "font.ttf"))
NAME, AGE = "MATAS", 5

# ---------- 2D ----------
def raw(txt):
    p = [q[:-1] if np.allclose(q[0], q[-1]) else q for q in TextPath((0, 0), txt, size=100, prop=FONT).to_polygons()]
    return CS([q[::-1] for q in p if len(q) > 2])  # TrueType: isoriniai konturai CW -> CCW
def center(c):
    a = c.bounds(); return c.translate([-(a[0]+a[2])/2, -(a[1]+a[3])/2])
def T(txt, w, h):
    c = raw(txt); a = c.bounds(); s = min(w/(a[2]-a[0]), h/(a[3]-a[1]))
    return center(c.scale([s, s]))
def joined(c, link=3.0):
    """Sujungia diakritinius zenklus (S, Z, E su tasku) su raide."""
    for _ in range(20):
        parts = c.decompose()
        parts.sort(key=lambda p: p.bounds()[1])
        hit = False
        for p in parts[1:]:
            a = p.bounds(); x = (a[0]+a[2])/2
            below = [q for q in parts if q is not p and q.bounds()[0] < x < q.bounds()[2] and q.bounds()[1] < a[1]-1]
            if below:
                strip = CS.square([link, a[1]+1-below[0].bounds()[1]]).translate([x-link/2, below[0].bounds()[1]])
                b = max((strip ^ q).bounds()[3] for q in below if not (strip ^ q).is_empty())
                c = c + CS.square([link, a[1]-b+3]).translate([x-link/2, b-1.5]); hit = True; break
        if not hit: break
    return c
def rr(w, h, r=5):
    r = min(r, w/2-.05, h/2-.05)
    return CS.square([w-2*r, h-2*r], True).offset(r, JoinType.Round, 2, 48)
def circ(r, x=0, y=0): return CS.circle(r, Q).translate([x, y])
def poly(p):
    p = np.array(p, float); x, y = p.T
    return CS([p if (x*np.roll(y, -1)-y*np.roll(x, -1)).sum() > 0 else p[::-1]])
def soft(c, r): return c.offset(-r, JoinType.Round, 2, 48).offset(2*r, JoinType.Round, 2, 48).offset(-r, JoinType.Round, 2, 48)
def star(R, k=.5, r=None):
    c = poly([((R if i % 2 == 0 else R*k)*math.sin(i*math.pi/5), (R if i % 2 == 0 else R*k)*math.cos(i*math.pi/5)) for i in range(10)])
    return soft(c, R*.06 if r is None else r)
def heart(s):
    t = np.linspace(0, 2*math.pi, 90, endpoint=False)
    return center(poly(np.c_[16*np.sin(t)**3, 13*np.cos(t)-5*np.cos(2*t)-2*np.cos(3*t)-np.cos(4*t)][::-1]*s/32))
def moon(r): return circ(r) - circ(r*.85, r*.5, r*.2)
def cloud(w):
    s = w/200
    c = rr(200, 60, 30).translate([0, -15]) + circ(42, -42, 14) + circ(52, 22, 18) + circ(28, 68, 4)
    return c.scale([s, s])
def ell(a, b): return CS.circle(1, Q).scale([a, b])
def cat(r): return circ(r) + poly([(-r*.98, 0), (-r*.2, r*.8), (-r*.9, r*1.45)]) + poly([(r*.98, 0), (r*.9, r*1.45), (r*.2, r*.8)])
def tooth(s):
    c = circ(9, -7, 6) + circ(9, 7, 6) + poly([(-15.8, 4), (-9, -18), (-5, -18), (0, -5), (5, -18), (9, -18), (15.8, 4), (0, 12)])
    return center(soft(c, 1.8).scale([s/32, s/32]))

# ---------- 3D ----------
def ex(c, h, z=0): return M.extrude(c, h).translate([0, 0, z])
def slab(c, h, z=0, r=.9, bottom=True):
    """Plokste suapvalintais krastais."""
    n = 4; lo = .3 if bottom else 0
    o = ex(c, h-r-lo, z+lo)
    if lo: o += ex(c.offset(-.3, JoinType.Round), lo+.01, z)
    for i in range(n):
        d = r-r*math.sqrt(1-((i+1)/n)**2) if i < n-1 else r*.75
        o += ex(c.offset(-d, JoinType.Round), r/n+(.01 if i < n-1 else 0), z+h-r+i*r/n)
    return o
def up(m): return m.rotate([90, 0, 0])           # XY -> stacia siena, skaitoma is -Y
def front(c, d, y, z): return up(ex(c, d+1)).translate([0, y+1, z])
def relief(c, grown, z): return up(ex(c, 90)).translate([0, 0, z]) ^ grown
def cyl(r, h, x=0, y=0, z=0, r2=-1): return M.cylinder(h, r, r2, Q).translate([x, y, z])
def shell(c, h, wall=2.4, floor=2.4): return slab(c, h, r=.9) - ex(c.offset(-wall, JoinType.Round), h, floor)
def screw(x, y, t): return cyl(2.2, t+2, x, y, -1) + cyl(2.2, 2.4, x, y, t-2.2, 4.6)
def peg(x, y, z, r=8, L=30, rise=9):
    a = M.hull(cyl(r, 1, x, y, z) + cyl(r, 1, x, y+rise, z+L-1) + cyl(r-3, 1, x, y+rise, z+L+2))
    return a + cyl(r+4, 4, x, y, z-.5, r)
def at(m, x=0, y=0, z=0): return m.translate([x, y, z])
def metai(n): return "METAI" if n % 10 and not 10 < n % 100 < 20 else "METŲ"

ITEMS = []
def item(title, tip, parts=1):
    def d(f): ITEMS.append((f.__name__, title, tip, parts, f)); return f
    return d

@item("Durų lentelė „Debesėlis“", "Klijuok dvipuse juosta arba kabink ant 2 varžtelių.")
def duru_lentele_debesis():
    c = cloud(195)
    o = slab(c, 4) + ex(c.offset(-4) - c.offset(-6.5), 1.6, 3.5) + ex(T(NAME, 145, 34).translate([0, -8]), 2.4, 3.5)
    o += ex(star(9).translate([22, 38]), 2, 3.5)
    return o - cyl(2.2, 9, -82, -13, -1) - cyl(2.2, 9, 82, -13, -1)

@item("Durų rankenos pakabukas", "Kabinamas ant durų rankenos (anga 60 mm).")
def duru_rankenos_pakabukas():
    c = rr(88, 205, 16) - circ(30, 0, 60) - poly([(0, 38), (60, 62), (60, 84), (0, 60)])
    o = slab(c, 3.2) + ex(T("ČIA ŽAIDŽIA", 70, 12).translate([0, 8]), 1.4, 3) + ex(T(NAME, 72, 24).translate([0, -20]), 2, 3)
    return o + ex(cat(17).translate([0, -68]) - circ(2.4, -6, -66) - circ(2.4, 6, -66) - ell(3, 2).translate([0, -74]), 1.4, 3)

@item("Stalinis 3D vardas", "Spausdink gulsčią, po to pastatyk ant pagrindo.")
def stalinis_vardas():
    t = raw(NAME); a = raw("H").bounds(); b = t.bounds()
    s = min(180/(b[2]-b[0]), 55/(a[3]-a[1]))
    t = t.scale([s, s]).translate([-(b[0]+b[2])/2*s, 0])
    bot = min(t.bounds()[1], 0); w = (b[2]-b[0])*s
    bar = rr(w+16, 9-bot, 3).translate([0, 2-(9-bot)/2])
    return slab(joined(t+bar, 4), 26, r=1.2)

@item("Kabliukas „Meškiukas“", "Lengviems drabužiams. Tvirtink 2 varžtais (4 mm).")
def kabliukas_meskiukas():
    c = circ(36) + circ(15, -28, 28) + circ(15, 28, 28)
    o = slab(c, 6) + ex(ell(17, 13).translate([0, -14]), 1.6, 5.8) + cyl(4, 2, -14, 8, 5.8) + cyl(4, 2, 14, 8, 5.8)
    o += ex(T(NAME, 34, 7).translate([0, 22]), 1.4, 5.8) + peg(0, -14, 7, 7.5, 28, 8)
    return o - screw(-29, 29, 6) - screw(29, 29, 6)

@item("Kabliukų juosta su vardu", "3 kabliukai lengviems drabužiams, 2 varžtai.")
def kabliuku_juosta():
    o = slab(rr(205, 72, 14), 6) + ex(T(NAME, 130, 22).translate([0, 17]), 2, 5.8)
    for x in (-65, 0, 65): o += peg(x, -17, 6, 8, 30, 8)
    return o - screw(-90, 17, 6) - screw(90, 17, 6)

@item("Pieštukinė „Pilis“", "Pieštukams, flomasteriams, žirklėms.")
def piestukine_pilis():
    o = slab(rr(84, 84, 8), 105, r=.6)
    o += front(T(NAME, 66, 20), 1.4, -42, 62)
    door = rr(24, 30, 3).translate([0, 0]) + circ(12, 0, 14)
    o += front((door - door.offset(-2.5)) + circ(1.8, 6, 2), 1.2, -42, 22)
    for a in (90, 180, 270): o += front(star(17), 1.2, -42, 55).rotate([0, 0, a])
    o -= ex(rr(78.8, 78.8, 5.5), 110, 3)
    for x in (-21, 21):
        o -= M.cube([13, 100, 14], True).translate([x, 0, 101]); o -= M.cube([100, 13, 14], True).translate([0, x, 101])
    return o

@item("Knygų atrama „Namelis“", "Knygos stovi ant plokštelės ir prilaiko atramą.")
def knygu_atrama():
    h = poly([(-55, 0), (55, 0), (55, 95), (0, 145), (-55, 95)])
    w = up(ex(soft(h, 3), 6)) - up(ex(star(17).translate([0, 97]), 20)).translate([0, 5, 0])
    base = slab(rr(110, 125, 5).translate([0, 32]), 3)
    o = w.translate([0, 0, 0]) + base + front(T(NAME, 92, 28), 2, -6, 50)
    for x in (-52, 52): o += M.extrude(poly([(-28, 0), (0, 0), (0, 40)]), 5).rotate([90, 0, 90]).translate([x-2.5, -2, 1])
    return (o ^ M.cube([300, 300, 300]).translate([-150, -150, 0]))

@item("Knygos skirtukas „Katinas“", "Plonas ir lankstus; per skylutę verk juostelę.")
def knygos_skirtukas():
    c = rr(38, 150, 8) + cat(24).translate([0, 78])
    o = ex(c, 1.2) + ex(T(NAME, 105, 22).rotate(90).translate([0, -8]), .8, 1)
    o += ex(circ(2.6, -9, 82) + circ(2.6, 9, 82) + ell(3, 2).translate([0, 73]), .8, 1)
    return o - cyl(2.5, 4, 0, -67, -1)

@item("Žibintas „Namelis“", "TIK LED žvakutei. Apačia atvira, uždedamas ant viršaus.")
def led_zibintas():
    W, H = 90, 85
    def body(w, top, h): return M.hull(ex(rr(w, w, 6), h) + ex(rr(top, top, 5), 1, h+(w-top)/2*1.45))
    o = body(W, 22, H) + front(T(NAME, 74, 18), 1.4, -W/2, 20) - body(W-4.8, 17.2, H).translate([0, 0, -.01]) - ex(circ(7), 250)
    win = star(15).translate([0, 57])
    for a in (0, 90, 180, 270): o -= front(win, 8, -W/2+4, 0).rotate([0, 0, a])
    for a in (90, 180, 270): o -= front(star(8).translate([-22, 25])+star(8).translate([22, 25])+moon(9).translate([0, 24]), 8, -W/2+4, 0).rotate([0, 0, a])
    return o

@item("Taupyklė", "Dangtelis užspaudžiamas; plyšys tinka ir 2 € monetai.", 2)
def taupykle():
    c = rr(100, 78, 14)
    o = slab(c, 85) + front(T(NAME, 70, 22), 1.6, -39, 48) + front(T("TAUPO", 40, 9), 1.2, -39, 24)
    o -= ex(c.offset(-2.6), 90, 3)
    lid = slab(c, 3.4, bottom=False).rotate([180, 0, 0]).translate([0, 0, 3.4]) 
    lip = c.offset(-2.95); lid += ex(lip - lip.offset(-2.2), 7, 3.2)
    lid -= ex(rr(34, 4.4, 2), 20, -1)
    return at(o, 0, 42) + at(lid, 0, -42)

@item("Dantų šepetėlių laikiklis", "3 vietos, apačioje nubėgimo skylutės.")
def sepeteliu_laikiklis():
    o = slab(rr(118, 50, 16), 72) + front(T(NAME, 76, 20), 1.4, -25, 44) + front(tooth(17), 1.4, -25, 18)
    for x in (-36, 0, 36): o = o - cyl(11.5, 80, x, 0, 4) - cyl(3, 10, x, 0, -1)
    return o

@item("Muilinė su grotelėmis", "Grotelės apverčiamos kojelėmis žemyn; vanduo lieka dėkle.", 2)
def muiline():
    c = rr(124, 88, 20)
    o = slab(c, 24) + front(T(NAME, 74, 13), 1.4, -44, 12.5) - ex(c.offset(-2.6), 30, 2.4)
    g = c.offset(-3.6)
    slots = CS()
    for i in range(-5, 6): slots += rr(4.5, 56 if abs(i) < 5 else 40, 2.2).translate([i*9, 0])
    gr = slab(g, 3) - ex(slots, 9, -1)
    for x in (-40.5, 40.5):
        for y in (-33, 33): gr += cyl(3.4, 11, x, y, 0)
    return at(o, 0, 46) + at(gr, 0, -46)

@item("Ūgio žymeklis", "Klijuok ant sienos ties ūgio žyma; datą užrašyk įduboje.")
def ugio_zymeklis():
    c = soft(poly([(-75, -27), (45, -27), (78, 0), (45, 27), (-75, 27)]), 3)
    o = slab(c, 3.2) + ex(T(NAME, 105, 17).translate([-13, 12]), 1.6, 3) + ex(T(f"{AGE} {metai(AGE)}", 46, 10).translate([-44, -12]), 1.4, 3)
    return o - ex(rr(58, 14, 3).translate([17, -12]), 5, 2.4)

@item("Kuprinės žyma", "Vieta telefono lipdukui; dirželis iki 25 mm.")
def kuprines_zyma():
    c = rr(100, 56, 10) - rr(6, 28, 2.9).translate([-41, 0])
    o = slab(c, 3.6) + ex(T(NAME, 72, 20).translate([6, 11]), 1.6, 3.4) + ex(T("TEL.", 14, 6).translate([-23, -14]), 1.2, 3.4)
    return o - ex(rr(54, 14, 2).translate([15, -14]), 5, 2.8)

@item("Raktų pakabukas su raide", "Pirmoji vardo raidė ant žvaigždės.")
def raktu_pakabukas():
    c = star(34, .62, 4) + circ(8, 0, 34)
    o = slab(c, 4) + ex(T(NAME[0], 24, 25).translate([0, -1]), 1.8, 3.8)
    return o - cyl(3.2, 9, 0, 35, -1)

@item("Liniuotė 15 cm", "Padalos kas 5 mm. Po spausdinimo patikrink su tikra liniuote.")
def liniuote():
    o = slab(rr(168, 38, 4), 2.4, r=.5)
    t = CS()
    for i in range(31):
        x = -75+i*5; L = 8 if i % 2 == 0 else 5
        t += CS.square([.8, L]).translate([x-.4, 18.2-L])
        if i % 2 == 0: t += T(str(i//2), 7, 4.6).translate([x, 6.6])
    return o + ex(t, .8, 2.2) + ex(T(NAME, 110, 12).translate([0, -9]), 1, 2.2)

@item("Piešimo trafaretas", "8 formos piešimui.")
def trafaretas():
    o = slab(rr(190, 125, 10), 1.8, r=.5)
    S = [circ(17), star(20), heart(35), moon(18), rr(31, 31, 2), soft(poly([(-19, -15), (19, -15), (0, 18)]), 1.5), cloud(38), cat(14)]
    for i, s in enumerate(S): o -= ex(center(s).translate([-69+46*(i % 4), 15-45*(i//4)]), 9, -1)
    return o + ex(T(NAME, 120, 14).translate([0, 49]), 1, 1.6)

@item("Planšetės stovas", "Spausdinamas ant šono. Tinka iki 14 mm storio įrenginiui.")
def plansetes_stovas():
    p = poly([(0, 0), (110, 0), (110, 6), (0, 6)]) + poly([(0, 0), (6, 0), (6, 24), (0, 24)]) + poly([(20, 2), (27, 2), (67, 122), (60, 122)])
    p += poly([(103, 2), (110, 2), (62, 100), (56, 100)])
    o = M.extrude(soft(p, 1.4), 140)
    t = ex(T(NAME, 110, 14).translate([70, 13]), 2.4, -1)
    t = t.transform(np.array([[0, 0, -1, 0], [0, 1, 0, 0], [1, 0, 0, 0]], float))
    return o + t

@item("Dailininko stovas", "Vandens indeliui iki 68 mm skersmens ir 8 teptukams.")
def teptuku_stovas():
    o = slab(rr(150, 90, 16), 46) + front(T(NAME, 110, 22), 1.6, -45, 23) - cyl(35, 60, -33, 0, 4)
    for i in range(8): o -= cyl(5 if i % 2 else 6.5, 60, 24+(i % 4)*13.5, -16 if i < 4 else 16, 4)
    return o

@item("Spintos skirtukai (4 vnt.)", "Kabinami ant spintos skersinio iki 32 mm.", 4)
def spintos_skirtukai():
    o = M()
    for i, w in enumerate(["DARŽELIS" if AGE < 7 else "MOKYKLA", "NAMAI", "SPORTAS", "ŠVENTĖ"]):
        c = circ(49) - circ(18) - CS.square([60, 33], True).translate([30, 0])
        d = slab(c, 2.6, r=.6) + ex(T(w, 62, 11).translate([0, -28]), 1.2, 2.4) + ex(T(NAME, 52, 10).translate([0, 29]), 1.2, 2.4)
        o += at(d, -51+102*(i % 2), 51-102*(i//2))
    return o

@item("Medalis „Šaunu!“", "Juostelė iki 22 mm. Įteik už pasiekimą.")
def medalis():
    c = circ(40) + rr(36, 20, 5).translate([0, 42]) - rr(24, 5, 2.4).translate([0, 45])
    o = slab(c, 4) + ex(circ(38) - circ(35.5), 1.6, 3.8) + ex(star(12).translate([0, 19]), 1.6, 3.8)
    return o + ex(T(NAME, 60, 14).translate([0, -3]), 1.8, 3.8) + ex(T("ŠAUNU!", 40, 9).translate([0, -21]), 1.4, 3.8)

@item("Mokomasis laikrodis", "Kaištį kišk iš nugaros, uždėk rodykles, dangtelį priklijuok lašeliu klijų.", 5)
def mokomasis_laikrodis():
    R = 82; o = slab(circ(R), 4)
    t = circ(R-1.5) - circ(R-3.5)
    for h in range(1, 13):
        a = math.radians(30*h); t += T(str(h), 17, 13).translate([(R-15)*math.sin(a), (R-15)*math.cos(a)])
    for m in range(60):
        t += CS.square([1.2, 3], True).translate([0, R-4.5]).rotate(-6*m)
    o = o + ex(t, 1.2, 3.8) - ex(T(NAME, 74, 13).translate([0, -28]), 2, 3) - cyl(5, 9, 0, 0, -1)
    def hand(L, w): return slab(soft(circ(10) + poly([(0, -w/2), (L-8, -w/2), (L-8, -w), (L, 0), (L-8, w), (L-8, w/2), (0, w/2)]), .8), 3) - cyl(5, 9, 0, 0, -1)
    pin = slab(circ(9), 3) + cyl(4.7, 17, z=0)
    cap = slab(circ(9), 6) - cyl(4.85, 9, z=2.5)
    return o + at(hand(74, 9), -82, -97) + at(hand(48, 12), 15, -97) + at(pin, 74, 74) + at(cap, -74, 74)

@item("Vardo dėlionė", "Raidės įstatomos į lentą. Nuo 3 metų.", None)
def vardo_delione():
    L = [ch for ch in NAME if ch.isalnum()]; n = len(L)
    a = raw("H").bounds(); capH = a[3]-a[1]
    g = [raw(ch) for ch in L]; ws = [c.bounds()[2]-c.bounds()[0] for c in g]
    gap = 6; s = min((194-gap*(n+1))/sum(ws), 46/capH)
    g = [joined(c.scale([s, s]).translate([-c.bounds()[0]*s, 0]), 3.5) for c in g]
    lo = min(c.bounds()[1] for c in g); hi = max(c.bounds()[3] for c in g)
    tot = sum(ws)*s+gap*(n+1); x = -tot/2+gap; tray = slab(rr(tot+6, hi-lo+20, 7), 7); out = M()
    for c, w in zip(g, ws):
        c = c.translate([x, -(hi+lo)/2]); x += w*s+gap
        tray -= ex(c.offset(.45, JoinType.Round), 9, 2.4)
        out += at(slab(c.offset(-.05), 11), 0, -(hi-lo)/2-9)
    return at(tray, 0, (hi-lo)/2+9) + out

@item("Žvaigždučių lenta", "10 žvaigždučių už gerus darbus. Nuo 3 metų.", 11)
def zvaigzduciu_lenta():
    o = slab(rr(196, 118, 10), 6) + ex(T(NAME, 150, 17).translate([0, 44]), 1.6, 5.8)
    S = star(16); out = M()
    for i in range(10):
        x, y = -74+37*(i % 5), 13-38*(i//5)
        o -= ex(S.offset(.45).translate([x, y]), 9, 2.6); out += at(slab(S, 6), x, -78-35*(i//5)+9)
    return at(o, 0, 45) + at(out, 0, 45-8)

@item("Veiklų kauliukas", "Mesk ir daryk, ką rodo kauliukas.")
def veiklu_kauliukas():
    a, c = 46, 4
    o = M.hull(M.cube([a, a-2*c, a-2*c], True) + M.cube([a-2*c, a, a-2*c], True) + M.cube([a-2*c, a-2*c, a], True))
    faces = [("ŠOKAM", (0, 0, 0)), ("PIEŠIAM", (90, 0, 0)), ("SKAITOM", (90, 0, 90)), ("DAINUOJAM", (90, 0, 180)), ("STATOM", (90, 0, 270)), (None, (180, 0, 0))]
    for w, r in faces:
        t = T(w, 34, 12) if w else T(NAME, 34, 11).translate([0, 7]) + T("RENKASI", 32, 8).translate([0, -8])
        o -= ex(t, 5, a/2-1).rotate(r)
    return at(o, 0, 0, a/2)

@item("Smėlio formelė", "Raidė ant smėlio atsispaudžia teisingai.")
def smelio_formele():
    def f(R, h, k): return M.extrude(star(R, .6, 5), h, scale_top=(k, k))
    o = f(42, 38, 1.16) - at(f(39.4, 38, 1.16), z=2.6)
    return o + ex(T(NAME[0], 28, 28).mirror([1, 0]), 3, 2.4)

@item("Plastilino antspaudas", "Atspaudžia vardą teisinga kryptimi.")
def antspaudas():
    t = T(NAME, 76, 20); b = t.bounds(); w, h = b[2]-b[0]+10, max(b[3]-b[1]+10, 26)
    o = slab(rr(w*.62, h*.8, 6), 24) + M.hull(ex(rr(w*.62, h*.8, 6), 1, 22) + ex(rr(w, h, 5), 4, 22+w*.21))
    return o + ex(t.mirror([1, 0]), 2.6, 25.8+w*.21)

@item("Plastilino volelis", "Ridenant lieka vardas ir žvaigždutės. Skylė pieštukui-ašiai.")
def plastilino_volelis():
    r, H = 21, 120; g = cyl(r+1.5, H-6, z=3)
    o = slab(circ(r), H)
    o += relief(T(NAME, 98, 20).mirror([1, 0]).rotate(90), g, H/2)
    for a in (90, 180, 270):
        for k in range(5):
            s = [star(8), heart(14), star(6)][(k+a//90) % 3]
            o += relief(s, g, 18+21*k).rotate([0, 0, a])
    return o - cyl(5, H+2, z=-1)

@item("Puodelio padėkliukas", "Puodeliui iki 88 mm skersmens dugnu.")
def puodelio_padekliukas():
    o = slab(circ(52), 5.5) - cyl(45.5, 9, z=2.6)
    t = T(NAME, 74, 22) + star(9).translate([0, 27]) + star(9).translate([0, -27])
    for x in (-19, 19):
        for y in (-25, 25): t += star(5).translate([x, y])
    return o + ex(t, 1.4, 2.4)

@item("Kiaušinio laikiklis „Zuikis“", "Dekoratyvus; maistui naudok tik su maistui tinkamu plastiku / danga.")
def kiausinio_laikiklis():
    o = M.hull(cyl(27, 1) + cyl(28.5, 41, z=1)); g = cyl(29.8, 40, z=1)
    o += relief(T(NAME, 38, 9), g, 11) + relief(circ(2.6, -9, 0) + circ(2.6, 9, 0) + ell(3.4, 2.4).translate([0, -6]), g, 31)
    for x in (-13, 13):
        e = ell(9, 26).translate([x, 62]) + CS.square([14, 62]).translate([x-7, 0])
        o += up(ex(e, 7)).translate([0, 30, 0]) - up(ex(ell(5, 18).translate([x, 64]), 3)).translate([0, 25.2, 0])
    return o - M.sphere(23, Q).translate([0, 0, 43])

@item("Nuotraukos rėmelis 10×15", "Nuotrauka dedama iš priekio; rėmelis įstatomas į 2 kojeles.", 3)
def nuotraukos_remelis():
    c = rr(186, 142, 10)
    o = slab(c, 5) - ex(rr(151.5, 101.5, .6).translate([0, 8]), 9, 3.6) - ex(circ(9, 0, 58.7), 9, 3.2)
    o += ex(T(NAME, 100, 15).translate([0, -56]), 1.6, 4.8)
    for s in (-1, 1): o += ex(star(8).translate([s*75, -56]) + heart(10).translate([s*84.5, 30]), 1.6, 4.8)
    slot = CS.square([5.7, 60]).translate([-2.85, 0]).rotate(-12).translate([-6, 6])
    foot = slab(soft(poly([(-28, 0), (32, 0), (32, 7), (6, 24), (-20, 24), (-28, 7)]) - slot, .8), 14, r=.6)
    return at(o, 0, 32) + at(foot, -45, -72) + at(foot, 45, -72)

@item("Pieninių dantukų dėžutė", "Dantukų fėjai. Dangtelis užspaudžiamas.", 2)
def dantuku_dezute():
    r, H = 32, 28; g = cyl(r+1.2, H-3, z=1.5)
    o = slab(circ(r), H) + relief(T(NAME, 44, 13), g, 14) - cyl(r-2.6, 40, z=2.4)
    lid = slab(circ(r), 3.4, bottom=False) - ex(tooth(36) - tooth(36).offset(-2.4), 5, 2.6)
    lid = lid.rotate([180, 0, 0]).translate([0, 0, 3.4]) + ex(circ(r-2.9) - circ(r-5.1), 6, 3.2)
    return at(o, -34) + at(lid, 34)

@item("Vazonėlis su veideliu ir lėkštute", "Vaikas prižiūri savo augalą. Yra drenažo skylutės.", 2)
def vazonelis():
    o = cyl(38, 84, r2=48); g = cyl(39.4, 84, r2=49.4)
    smile = (circ(13) - circ(10)) ^ CS.square([40, 20], True).translate([0, -13])
    o += relief(circ(4, -15, 7) + circ(4, 15, 7) + smile + circ(1.8, -11.5, -3) + circ(1.8, 11.5, -3), g, 58) + relief(T(NAME, 50, 14), g, 24)
    o -= cyl(35.2, 84, z=3, r2=45.4)
    for i in range(5): o -= cyl(3, 9, 18*math.cos(i*1.2566), 18*math.sin(i*1.2566), -1)
    sau = slab(circ(52), 12) - cyl(49.4, 20, z=2.4)
    return at(o, -53) + at(sau, 53)

def to_mesh(m):
    k = m.to_mesh(); return trimesh.Trimesh(k.vert_properties[:, :3], k.tri_verts, process=False)

def main():
    global NAME, AGE
    ap = argparse.ArgumentParser(); ap.add_argument("--name", default=NAME); ap.add_argument("--age", type=int, default=AGE); ap.add_argument("--out", default="stl")
    a = ap.parse_args(); NAME, AGE = a.name.strip().upper(), a.age
    if not NAME or raw(NAME).is_empty() or not NAME[0].isalnum(): ap.error("reikia vardo")
    os.makedirs(a.out, exist_ok=True); bad = 0
    assert len(ITEMS) == 33
    for i, (fn, title, tip, parts, f) in enumerate(ITEMS, 1):
        m = f(); m = m.translate([0, 0, -m.bounding_box()[2]]); path = os.path.join(a.out, f"{i:02d}_{fn}.stl")
        to_mesh(m).export(path)
        t = trimesh.load(path); d = t.extents; comps = t.split(only_watertight=False)
        want = parts or len([c for c in NAME if c.isalnum()])+1
        err = []
        if not t.is_watertight or t.volume <= 0: err.append("nesandarus")
        if len(comps) != want: err.append(f"daliu {len(comps)}, laukta {want}")
        if any(c.bounds[0][2] > .05 for c in comps): err.append("kabo ore")
        if max(d[0], d[1]) > 215 or d[2] > 215: err.append("netelpa 220 mm")
        bad += bool(err)
        print(f"{i:02d} {fn:28s} {d[0]:6.0f} x{d[1]:4.0f} x{d[2]:4.0f} mm  {t.volume/1000:6.0f} cm3  {'KLAIDA: '+', '.join(err) if err else 'OK'}")
    print("Klaidu:", bad); raise SystemExit(bool(bad))
if __name__ == "__main__": main()
