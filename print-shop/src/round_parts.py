"""Volumetric products: lantern, vase, planter, tray, box."""
from lib import *
from scipy.interpolate import PchipInterpolator as Spl
tri = lambda x: 1-2*np.abs(x-np.floor(x)-.5)          # 0..1..0 triangle wave
sm = lambda x: np.clip(x, 0, 1)**2*(3-2*np.clip(x, 0, 1))

def lantern():                                          # 01 Saule - LED tea-light lantern
    H, W, N = 124, 1.8, 30
    prof = Spl([0, 14, 62, 110, H], [41, 45, 50, 45, 41])
    zs = np.linspace(0, H, 90)
    body = revolve(lambda t, z: prof(z), zs, 180) - revolve(lambda t, z: prof(z)-W, np.linspace(2.4, H+1, 90), 180)
    body += (cyl(22, 7.4)-cyl(20.2, 9, z=2.4))
    cuts, p = [], TAU*49/N/2                            # half pitch of the 45-degree lattice
    rows = int((H-26)/p)
    for j in range(rows+1):
        z = 62+(j-rows/2)*p
        for i in range(N):
            if (i+j) % 2 and False: continue
            th = (i+.5*(j % 2))*TAU/N
            x = ((2*i+(j % 2)) % 20)-10; y = j-rows//2  # 3 repeats of a nested-rhombus sun
            d = abs(x)+abs(y)
            s = {0: 1, 1: 1, 2: .45, 3: .45, 4: 1, 5: 1, 6: .4, 7: .4, 8: .85, 9: .85}.get(d, .4)
            if min(abs(x), abs(y)) == 0 and d > 1: s = max(s, .8)
            r = prof(z); a = (p*r/49-.75)*s; b = (p-.75)*s
            pts = []
            for q, k in ((r-6, 1), (r+6, 1)):
                for du, dz in ((a, 0), (0, b), (-a, 0), (0, -b)):
                    c, sn = np.cos(th), np.sin(th)
                    pts.append([q*c-du*sn, q*sn+du*c, z+dz])
            cuts.append(M.hull_points(np.array(pts)))
    save("01_saule_lantern", cut(body, cuts))

def vase():                                             # 02 Zaltys - serpent vase
    H = 178
    prof = Spl([0, 12, 70, 128, 152, H], [33, 38, 48, 31, 26, 33])
    S = np.linspace(0, 1, 700)
    sth = TAU*1.75*S; sz = 14+118*S+7*np.sin(TAU*5*S)*sm(S/.15)*sm((1-S)/.12)   # slithers up round the vase
    def r(t, z):
        b = prof(z); u = t*18/TAU; v = z/15
        sc = np.minimum(tri(u+v), tri(u-v))
        out = b+2.0*sc*sm(z/14)*sm((H-6-z)/25)
        best = np.full(t.shape, 9.); at = np.zeros(t.shape); side = np.zeros(t.shape)
        for i in range(len(S)):
            s, a, c = S[i], sth[i], sz[i]; bb = float(prof(c))
            e = max((s-.925)/.075, 0)                    # 0..1 along the head: neck, jaw, blunt snout
            w = 1.6+6.2*sm(s/.45)**.7
            if e: w = np.interp(e, [0, .18, .45, .75, 1], [7.8, 7.2, 11.2, 8.6, 5.2])
            d = (t-a+np.pi) % TAU-np.pi
            q = np.hypot(d*b, z-c)/w
            m = q < best; best[m] = q[m]; at[m] = s
            side[m] = (z-c)[m]/w
        k = np.clip(1-best**2, 0, 1)
        flat = np.where(at > .935, .42, .7)              # head is flatter on top than the body
        hump = 5.0*k**flat*(.35+.65*sm(at/.3))
        L = at*1.75*TAU*42                                # arc length, for the zig-zag back stripe
        zig = np.abs(side-.34*(2*tri(L/15)-1))
        hump -= 1.0*(zig < .17)*(at > .12)*(at < .915)*(k > .3)
        def dot(s0, off, rad):                           # eye: ring groove with a raised pupil
            i = int(s0*(len(S)-1)); a, c = sth[i], sz[i]
            dt = np.arctan2(sz[i+4]-sz[i-4], (sth[i+4]-sth[i-4])*float(prof(c)))
            d = ((t-a+np.pi) % TAU-np.pi)*b; x = d+off*np.sin(dt); y = z-c-off*np.cos(dt)
            return np.hypot(x, y)/rad
        for o in (5.0, -5.0):
            q = dot(.964, o, 2.3); hump = np.where(q < 1, np.where(q < .55, hump+.5, hump-1.0), hump)
        margin = 1-sm((best-1)/.3)
        return np.maximum(b+hump, out*(1-margin)+b*margin)
    nt, nz = 600, 360
    th = np.arange(nt)*TAU/nt; zs = np.linspace(0, H, nz)
    T, Z = np.meshgrid(th, zs); R = r(T, Z); dz = zs[1]
    for i in range(nz-2, -1, -1): R[i] = np.maximum(R[i], R[i+1]-1.05*dz)   # fill undersides to 46 degrees: no supports
    outer = revolve(lambda t, z: R, zs, nt)
    inner = revolve(lambda t, z: prof(z)-1.3, np.linspace(2.0, H+1, 120), 180)
    save("02_zaltys_vase", outer-inner); save("02_zaltys_vase_SPIRAL", outer)

def planter():                                          # 03 Rasa - self-watering planter
    H, N = 96, 24
    base = Spl([0, 40, H], [55, 62, 67])
    r = lambda t, z: base(z)-2.6+5.2*tri(t*N/TAU+.95*tri(z/48+.0))*(.55+.45*sm(z/10))
    nz = np.unique(np.concatenate([np.linspace(0, H, 97), [24, 48, 72]]))
    def cav(t, z):                                       # follows the pleats (2 mm wall), round only at the rim
        k = sm((z-78)/13); return (r(t, z)-2.0)*(1-k)+(base(np.minimum(z, H))-4.7)*k
    outer = revolve(r, nz, 24*20)-revolve(cav, np.unique(np.concatenate([np.linspace(2.4, H+1, 96), [24, 48, 72]])), 24*20)
    rt = float(base(H))-4.7                              # cavity radius at the rim
    # inner pot, own z: foot on the bed at 0, seat height 88
    D = 91; ro = Spl([0, 20, 46, 82, 90], [25, 25, 50, rt-1.1, rt-.9])
    pts = [0, 20, 45, 82, D]
    def po(t, z): return np.where(z <= 20, 25, np.where(z <= 45, 25+(z-20)*1.0, 50+(z-45)*(rt-1.0-50)/(D-45)))
    zz = np.linspace(0, D, 89)
    env = revolve(po, zz, 180)
    fl = revolve(lambda t, z: rt-1+np.minimum(z-D, 4.6)*1.0, np.linspace(D, D+7, 36), 180)  # 45-degree self-centring flange
    env = env+fl
    ci = revolve(lambda t, z: np.where(z <= 21, 23, np.where(z <= 46, 23+(z-21)*1.0, 48+(z-46)*(rt-3-48)/(D-46)))
                 , np.linspace(2, D+8, 95), 180)
    cx = rt-9
    pot = (env-ci)+(env ^ cyl(12.4, 200, x=cx, z=-50))
    pot = pot-cyl(10.8, 200, x=cx, z=-50)
    sl = []
    for i in range(12):                                  # wick slots with 45-degree roofs
        g = Polygon([(-1.4, 3), (1.4, 3), (1.4, 14), (0, 15.4), (-1.4, 14)])
        sl.append(ext(g, 12).rotate([90, 0, 0]).translate([0, 31, 0]).rotate([0, 0, 30*i+15]))
    holes = [cyl(1.4, 5, 14*np.cos(a), 14*np.sin(a), -1, n=24) for a in np.arange(6)*TAU/6]
    pot = cut(pot, sl+holes)
    save("03_rasa_planter_outer", outer); save("03_rasa_planter_inner", pot)

def tray():                                             # 04 Kopos - dune valet tray
    A, B, nt, nr = 86, 56, 360, 110
    th = np.arange(nt)*TAU/nt; n = 3.2
    rad = (np.abs(np.cos(th)/A)**n+np.abs(np.sin(th)/B)**n)**(-1/n)
    rho = np.linspace(0, 1, nr+1)[1:]
    P, T = np.meshgrid(rho, th, indexing="ij")
    X = P*rad*np.cos(T); Y = P*rad*np.sin(T)
    def h(X, Y, P, T):
        w = X*.9+Y*.45+6*np.sin(Y/17+.6)+3*np.sin(X/23)
        rip = tri(w/7.5+.18*np.sin(w/7.5*TAU))           # wind ripples
        c = X-22-10*np.sin(Y/26)-.12*Y                   # main dune crest
        dune = 10*np.where(c < 0, np.exp(-(c/20)**2), np.exp(-(c/8)**2))
        fl = 3+dune+1.5*sm(rip)*(1-.6*np.exp(-(c/7)**2))
        rim = 19+3.2*np.sin(2*T+.7)+1.8*np.sin(3*T-1)
        k = sm((P-.80)/.145)
        z = fl*(1-k)+np.maximum(rim, fl)*k
        return z-1.6*sm((P-.965)/.035)
    Zt = h(X, Y, P, T)
    top = np.stack([X, Y, Zt], -1).reshape(-1, 3)
    bot = np.stack([rad*.9*np.cos(th), rad*.9*np.sin(th), 0*th], -1)
    c = np.array([[0, 0, Zt[0].mean()], [0, 0, 0]])
    v = np.vstack([top, bot, c]); o = nr*nt; j = np.arange(nt); k = (j+1) % nt; f = []
    f.append(np.stack([np.full(nt, o+nt), j, k], -1))
    for i in range(nr-1):
        a = i*nt; f += [np.stack([a+j, a+nt+j, a+nt+k], -1), np.stack([a+j, a+nt+k, a+k], -1)]
    a = (nr-1)*nt; f += [np.stack([a+j, o+j, o+k], -1), np.stack([a+j, o+k, a+k], -1)]
    f.append(np.stack([np.full(nt, o+nt+1), o+k, o+j], -1))
    save("04_kopos_tray", mani(v, np.vstack(f)))

SASH = """
.......X.......X
X.....XXX.....X.
.X...XX.XX...X..
X.X.XX.X.XX.X.X.
.X.XX.XXX.XX.X..
X.XX.XX.XX.XX.X.
.XX.XX.X.XX.XX..
X.XX.XX.XX.XX.X.
.X.XX.XXX.XX.X..
X.X.XX.X.XX.X.X.
.X...XX.XX...X..
X.....XXX.....X.
.......X.......X""".split()

def grooves(g, w):                                       # outline only: 1.5 mm bridges print cleanly on the bed side
    return g.difference(g.buffer(-w, join_style=2))

def chest():                                            # 09 Skrynele - lidded keepsake box
    R, H, W = 42, 92, 2.6
    neck = 39.0
    body = cyl(R, H-10, n=192)+cyl(neck, H, n=192)-cyl(neck-W, H, z=2.6, n=192)
    n = 48; c = TAU*R/n; z0 = 4.5; px = []
    for i, row in enumerate(SASH):
        for j in range(n):
            if row[j % 16] != "X": continue
            z = z0+(len(SASH)-1-i)*c; t = j*TAU/n; q = []
            hw = c/2+.02
            for u in (-hw, hw):                          # sloped underside: no supports
                solid = i+1 < len(SASH) and SASH[i+1][j % 16] == "X"
                for x, y in ((R-.8, z), (R+1.3, z if solid else z+2.2), (R+1.3, z+c+.02), (R-.8, z+c+.02)):
                    a = t+u/R; q.append([x*np.cos(a), x*np.sin(a), y])
            px.append(M.hull_points(np.array(q)))
    body = union([body]+px+[cyl(R+1.3, 2.4, n=192), cyl(R+1.3, 1.5, z=H-11.5, n=192), cyl(R, 1.5, z=H-13, r2=R+1.3, n=192)])
    body = body-cyl(neck-W, H, z=2.6, n=192)
    from motifs import star8, sunring
    cap = cyl(R+1.3, 12.5, n=192)-cyl(neck+.3, 20, z=3, n=192)
    cap = cap-ext(grooves(star8(31, .2), 1.5).union(grooves(sunring(32.5, 40, 16), 1.3)), .8)
    save("09_skrynele_box", body); save("09_skrynele_lid", cap)

if __name__ == "__main__":
    import sys
    for k in sys.argv[1:] or ["lantern", "vase", "planter", "tray", "chest"]: globals()[k]()
