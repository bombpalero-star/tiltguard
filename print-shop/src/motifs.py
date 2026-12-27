"""Baltic folk motifs drawn from scratch as 2D shapes."""
from lib import *
def star8(R, gap=1.1):
    """Ausrine - eight-pointed star of eight rhombi."""
    a = R/(1+np.sqrt(.5))/np.sqrt(1+0)                   # rhombus side so the tip reaches R
    a = R/(2*np.cos(np.pi/8))
    d = [np.array([np.cos(t), np.sin(t)])*a for t in (0, np.pi/4)]
    r = Polygon([(0, 0), d[0], d[0]+d[1], d[1]]).buffer(-gap/2, join_style=2)
    return fan(r, 8)
def rays(r0, r1, n, w=.8):
    h = np.pi*r0/n*w
    return fan(Polygon([(r0, -h), (r1, 0), (r0, h)]), n)
def sunring(r0, r1, n): return rays(r0, r1, n)
def rosette(R, gap=1.3):
    a, b = Point(R/2, R*np.sqrt(3)/2).buffer(R, 128), Point(R/2, -R*np.sqrt(3)/2).buffer(R, 128)
    petal = a.intersection(b).buffer(-gap/2)
    inner = rot(petal, 30); inner = aff.scale(petal, .55, .55, origin=(0, 0))
    out = fan(petal, 6)
    between = rot(aff.scale(rhomb(5, 2.6, R*.80, 0), 1, 1), 30)
    return out.union(fan(between, 6))
def sun(R):
    return unary_union([Point(0, 0).buffer(R*.22, 64), ring(R*.42, R*.31), rays(R*.50, R*.80, 16, .86), ring(R, R*.89)])
def horned(R):
    w = R*.085; f = lambda k: rhomb(k, k).difference(rhomb(k-w*1.6, k-w*1.6))
    g = [rhomb(R*.16, R*.16), f(R*.40), f(R*.66)]
    k = R*.66-w*.55
    horn = line([(0, k), (R*.15, k+R*.15)], w).union(line([(0, k), (-R*.15, k+R*.15)], w))
    horn = horn.union(rhomb(R*.075, R*.075, 0, R*.92))
    dots = rot(rhomb(R*.10, R*.10, R*.66, 0), 45)
    return unary_union(g+[fan(horn, 4), fan(dots, 4)])
def spruce(R):
    w = R*.085; g = [line([(0, R*.12), (0, R*.97)], w)]
    for y, l in ((.22, .16), (.40, .27), (.58, .25), (.76, .17)):
        for s in (1, -1): g.append(line([(0, R*y), (s*R*l, R*(y+l*.8))], w))
    lim = Point(0, 0).buffer(R, 64)
    return fan(unary_union(g), 4).union(rhomb(R*.13, R*.13)).union(fan(rot(rhomb(R*.09, R*.09, R*.78, 0), 45), 4)).intersection(lim)
def serpent(R):
    """Zaltys - wave ring round a coiled serpent."""
    t = np.linspace(0, 1, 400)
    a = t*TAU*2.05; r = R*(.13+.42*t)
    coil = LineString(np.c_[r*np.cos(a), r*np.sin(a)])
    pts = [Point(x, y).buffer(R*(.035+.030*min(1, s*3))) for x, y, s in zip(r*np.cos(a), r*np.sin(a), t)]
    e = a[-1]; hx, hy = r[-1]*np.cos(e), r[-1]*np.sin(e)
    head = aff.rotate(aff.scale(Point(hx, hy).buffer(1), R*.10, R*.15), np.degrees(e), origin=(hx, hy))
    q = np.linspace(0, TAU, 721)
    z = 1-2*np.abs((q*16/TAU) % 1-.5)
    wave = Polygon(np.c_[R*(.80+.20*z)*np.cos(q), R*(.80+.20*z)*np.sin(q)]).difference(
        Polygon(np.c_[R*(.70+.20*z)*np.cos(q), R*(.70+.20*z)*np.sin(q)]))
    return unary_union(pts+[head, wave])
