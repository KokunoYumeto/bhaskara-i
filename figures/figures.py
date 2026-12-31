# -*- coding: utf-8 -*-
"""The 58 figures of Bhāskara I's commentary (77 drawings), calculated from the numbers in the text and drawn to scale as TikZ, with our numerals (en) and with Devanagari ones (zh, the name that the builder uses for the original).
figs() -> {number: dict(en, zh, h=height in mm, cap, place, remark)}       python -B -X utf8 figs.py  sets a sheet of all of them 
Claude Opus 5.6 at effort max, 31 December 2026"""
from math import cos, sin, radians as rd, sqrt, atan2, degrees as dg
DN = str.maketrans('0123456789', '०१२३४५६७८९'); f2 = lambda v: '0' if abs(v) < .005 else ('%.2f' % v).rstrip('0').rstrip('.')
class Fig:
    def __init__(s): s.L = []; s.T = []; s.box = []; s.dx = 0.0
    def p(s, z): z = complex(z) + s.dx; s.box.append(z); return '(%s,%s)' % (f2(z.real), f2(z.imag))
    def line(s, *z, dash=False, w=.5, arrow='', close=False):
        o = ['line width=%spt' % f2(w)] + (['dash pattern=on 1.6pt off 1.4pt'] if dash else []); s.L.append('\\draw[%s%s] %s%s;' % (arrow + ',' if arrow else '', ','.join(o), ' -- '.join(s.p(q) for q in z), ' -- cycle' if close else '')); return s
    def poly(s, *z, **k): return s.line(*z, close=True, **k)
    def circle(s, o, r, fill='', w=.5):
        for a in (0, 90, 180, 270): s.p(o + r * complex(cos(rd(a)), sin(rd(a))))
        s.L.append('\\%s[line width=%spt%s] %s circle[radius=%s];' % ('filldraw' if fill else 'draw', f2(w), ',fill=' + fill if fill else '', s.p(o), f2(r))); return s
    def arc(s, o, r, a, b, w=.5):
        q = o + r * complex(cos(rd(a)), sin(rd(a))); s.p(o + r * complex(cos(rd(b)), sin(rd(b)))); s.L.append('\\draw[line width=%spt] %s arc[start angle=%s,end angle=%s,radius=%s];' % (f2(w), s.p(q), f2(a), f2(b), f2(r))); return s
    def raw(s, t): s.L.append(t); return s
    def t(s, z, en, sa=None, rot=0): z = complex(z) + s.dx; s.T.append((z, str(en), sa if sa is not None else str(en).translate(DN), rot)); k = 1.1 * max(1, len(str(en)) * .6); s.box += [z + complex(k, 1.5), z - complex(k, 1.5)]; return s
    def side(s, a, b, en, sa=None, d=2.7):      # a number beside the middle of the line ab, on its left side seen from a to b
        a, b = complex(a), complex(b); n = (b - a) / abs(b - a) * 1j; k = d + .55 * max(0, len(str(en)) - 1) * abs(n.real); return s.t((a + b) / 2 + n * k, en, sa)
    def shift(s, gap=11):      # the next drawing stands to the right of this one
        s.dx = max(z.real for z in s.box) + gap; return s
    def out(s, sa=False):
        g = lambda e, d: '\\FZ{%s}' % d if sa else '\\FN{%s}' % e
        return '\\begin{tikzpicture}[x=1mm,y=1mm,line cap=round,line join=round,>=stealth]\n' + '\n'.join(s.L) + '\n' + '\n'.join('\\node[inner sep=0pt%s] at (%s,%s) {%s};' % (',rotate=%s' % f2(r) if r else '', f2(z.real), f2(z.imag), g(e, d)) for z, e, d, r in s.T) + '\n\\end{tikzpicture}'
    def h(s): return max(z.imag for z in s.box) - min(z.imag for z in s.box)
    def w(s): return max(z.real for z in s.box) - min(z.real for z in s.box)
def apex(l, r, b): x = (l * l - r * r + b * b) / (2 * b); return complex(x, sqrt(l * l - x * x))      # the top of a triangle with left side l, right side r, base b
def tri(F, l, r, b, k, lab=(1, 1, 1), x0=0):
    A = apex(l, r, b) * k + x0; B, C = complex(x0), complex(x0 + b * k); F.poly(A, B, C)
    if lab[0]: F.side(B, A, l)
    if lab[1]: F.side(A, C, r)
    if lab[2]: F.side(C, B, b)
    return A, B, C
def trap(top, l, r, base, k, F, heights=True, mid=None):
    d = base - top; x = (l * l - r * r + d * d) / (2 * d); h = sqrt(l * l - x * x); A, B, C, D = 0j, complex(x, h) * k, complex(x + top, h) * k, complex(base) * k; F.poly(A, B, C, D, w=.6); F.line(A, C, w=.35); F.line(B, D, w=.35)
    t = base / (base + top); m = A + (C - A) * t; F.line(complex(m.real), complex(m.real, h * k), w=.35)
    if heights: F.line(complex(x * k), B, w=.35); F.line(complex((x + top) * k), C, w=.35)
    F.side(B, C, top).side(A, B, l).side(C, D, r).side(D, A, base)
    if mid: F.t(complex(m.real + 2.6, h * k * .5), mid)
def lamp(F, H, base, g, x, k, labH=True):      # a lamp of height H, its light down to the end of the base, a gnomon g at x
    F.poly(0, complex(0, H * k), complex(base * k)); F.line(complex(x * k), complex(x * k, g * k)); F.t(complex(x * k - 2.6, g * k * .5), g)
    if labH: F.side(0, complex(0, H * k), H)
def span(F, a, b, y, en, sa=None):      # a dashed measure with arrows, the number in the middle
    a, b = sorted((a, b)); m = (a + b) / 2; g = 1.6 + .5 * len(str(en))
    if b - a > 2 * g + 3: F.line(complex(m - g, y), complex(a, y), dash=True, arrow='->', w=.4); F.line(complex(m + g, y), complex(b, y), dash=True, arrow='->', w=.4); F.t(complex(m, y), en, sa)
    else: F.line(complex(a, y), complex(b, y), arrow='<->', w=.4); F.t(complex(m, y - 2.8), en, sa)
def vspan(F, x, a, b, en):
    m = (a + b) / 2; F.line(complex(x, m - 2.4), complex(x, a), dash=True, arrow='->', w=.4); F.line(complex(x, m + 2.4), complex(x, b), dash=True, arrow='->', w=.4); F.t(complex(x, m), en)
def lotus(F, z): F.p(z + 2.2j); F.raw('\\begin{scope}[shift={(%s,%s)}]\\filldraw[fill=white,line width=.35pt] (0,0) .. controls (-1.7,.7) and (-1.4,2) .. (0,2.7) .. controls (1.4,2) and (1.7,.7) .. (0,0);\\draw[line width=.3pt] (0,0) .. controls (-2.6,.2) and (-2.4,1.5) .. (-1.7,2) (0,0) .. controls (2.6,.2) and (2.4,1.5) .. (1.7,2);\\end{scope}' % (f2((z + F.dx).real), f2((z + F.dx).imag)))
def figs():
    O = {}
    def put(n, F, cap, page, remark='', dy=0): O[str(n)] = dict(en=F.out(), zh=F.out(True), h=F.h() + dy, w=F.w(), cap=cap, place='p.\u00a0%s' % page, place_zh='', remark=remark, F=F)
    F = Fig(); a, b = 21, 7.2; F.poly(-a, b * 1j, a, -b * 1j); [F.side(x, y, 4) for x, y in ((-a, b * 1j), (b * 1j, a), (a, -b * 1j), (-b * 1j, -a))]; put(1, F, 'Four equal sides, but no square', 48)
    F = Fig(); a, b = 9.5, 9.5 * sqrt(3); F.poly(-a, b * 1j, a, -b * 1j); F.line(-a, a); [F.side(x, y, 4) for x, y in ((-a, b * 1j), (b * 1j, a), (a, -b * 1j), (-b * 1j, -a))]; F.t(2.4j, 4); put(2, F, 'Two triangles with equal sides, set against each other', 48)
    F = Fig(); k = 5.6; z = lambda x, y: complex(x * k, -y * k); F.poly(z(0, 0), z(8, 0), z(8, 8), z(0, 8), w=.6); F.poly(z(0, 0), z(7, 0), z(7, 7), z(0, 7), w=.6); F.poly(z(3, 0), z(7, 3), z(4, 7), z(0, 4), w=.6)
    F.line(z(3, 0), z(3, 4)); F.line(z(3, 3), z(7, 3)); F.line(z(4, 3), z(4, 7)); F.line(z(0, 4), z(4, 4)); F.t(z(1.5, -.5), 3); F.t(z(5.2, -.5), 4); F.t(z(-.5, 2), 4); F.t(z(-.5, 5.5), 3); F.t(z(7.5, 1.5), 3); F.t(z(7.5, 5), 4); F.t(z(2, 7.5), 4); F.t(z(5.5, 7.5), 3); F.t(z(8.5, 4), 8); F.t(z(4, 8.55), 8)
    F.t(z(1.15, 1.6), 5); F.t(z(5.45, 1.15), 5); F.t(z(5.9, 5.5), 5); F.t(z(1.6, 5.85), 5); put(3, F, 'Four rectangles, 3 by 4, with their diagonals of 5, around a square of 1', 48)
    F = Fig()
    for n in (7, 8, 9): tri(F, n, n, n, 2.6); F.shift(9)
    put(4, F, 'Three triangles with equal sides', 55); F = Fig(); tri(F, 5, 5, 6, 3.6); put(5, F, 'A triangle with two equal sides', 56); F = Fig(); tri(F, 10, 10, 16, 2.5); put(6, F, 'A triangle with two equal sides', 56); F = Fig(); tri(F, 15, 13, 14, 1.9); put(7, F, 'A triangle with unequal sides', 57)
    F = Fig(); A, B, C = tri(F, 20, 37, 51, 1.0); F.line(A, complex(A.real), dash=True, w=.4); put(8, F, 'A triangle with unequal sides and its perpendicular', 57); F = Fig(); tri(F, 12, 12, 12, 2.4); put(9, F, 'A face of the first pyramid', 58)
    F = Fig(); k = 3.2; A, B, C = tri(F, 12, 12, 12, k, (0, 0, 0)); M = complex(6 * k); G = complex(6 * k, 6 * k / sqrt(3)); F.line(A, M); F.line(G, C); F.side(A, C, 'ka 144', 'क १४४', d=5.4); F.t(complex(M.real - 5.2, A.imag * .42), 'ka 108', 'क १०८'); F.t(complex(M.real + 5.6, 2.9), 'ka 48', 'क ४८'); span(F, M.real, C.real, -3.4, 'ka 36', 'क ३६'); put(10, F, 'The face of the pyramid, and in it the triangle with the corner of the ground', 59, 'The sign *ka* stands for *karaṇī*, surd: ka 144 is the square root of 144.')
    F = Fig(); tri(F, 18, 18, 18, 1.75); put(11, F, 'A face of the second pyramid', 59)
    F = Fig()
    for n in (8, 12, 6): r = n * 1.35; F.circle(complex(r, 0), r); F.line(0, 2 * r); F.t(complex(r, 2.3), n); F.shift(8)
    put(12, F, 'Three circles with their diameters', 60); F = Fig()
    for n in (2, 5, 10): r = n * 1.9; F.circle(complex(r, 0), r); F.line(0, 2 * r, arrow='<->', w=.4); F.t(complex(r, 2.3 if n > 2 else 1.6), n); F.shift(8)
    put(13, F, 'Three spheres with their diameters', 62)
    for n, a, cap, pg in ((14, (4, 13, 13, 14, 2.5), 'The lines from the crossing of the diagonals', 64), (15, (9, 10, 10, 21, 2.3), 'Face 9, ground 21', 64), (16, (17, 17, 17, 33, 1.6), 'Three equal sides', 65), (17, (5, 13, 15, 19, 2.6), 'Two unequal sides', 66)): F = Fig(); trap(*a[:4], a[4], F, heights=n != 14, mid=12 if n == 17 else None); put(n, F, cap, pg)
    F = Fig()
    for w, b in ((8, 16), (5, 12), (10, 14)): k = 1.75; F.poly(0, b * k, complex(b, w) * k, complex(0, w) * k); F.t(complex(2.6, w * k / 2), w); F.t(complex(b * k / 2, -2.8), b); F.shift(9)
    put(18, F, 'Three rectangles', 67); F = Fig(); tri(F, 7, 7, 7, 3.0); put(19, F, 'The triangle whose area is checked', 68); F = Fig(); k = 3.0; F.poly(0, 7 * sqrt(3) / 2 * k, complex(7 * sqrt(3) / 2, 3.5) * k, 3.5j * k); put(20, F, 'The same triangle, laid together as a rectangle', 68)
    F = Fig(); tri(F, 13, 15, 14, 1.9); put(21, F, 'A triangle with unequal sides', 68); F = Fig(); k = 2.3; F.poly(0, 12 * k, complex(12, 7) * k, 7j * k); F.t(complex(12 * k + 2.4, 3.5 * k), 7); F.t(complex(6 * k, -2.8), 12); put(22, F, 'The rectangle into which it goes', 69)
    F = Fig(); k = 2.1; F.poly(0, 14 * k, complex(14, 12) * k, 12j * k); F.line(0, complex(5, 12) * k, 14 * k, w=.7); F.line(5 * k, complex(5, 12) * k); F.t(complex(-2.6, 6 * k), 12); F.t(complex(14 * k + 2.8, 6 * k), 12); F.t(complex(2.5 * k, -2.8), 5); F.t(complex(9.5 * k, -2.8), 9); put(23, F, 'The triangle as two halves of rectangles', 69)
    F = Fig(); k = 2.1; F.poly(0, 11j * k, complex(20, 10) * k, complex(20, 1) * k, w=.6); F.line(1j * k, complex(20, 1) * k, dash=True, w=.4); F.line(10j * k, complex(20, 10) * k, dash=True, w=.4); F.t(complex(2.8, 5.5 * k), 11); F.t(complex(20 * k - 2.2, 5.5 * k), 9); F.t(complex(10 * k, 10 * k - 2.6), 20); F.t(complex(10 * k, 1 * k + 2.6), 20); put(24, F, 'Two mouths of 11 and 9, length 20', 69)
    F = Fig(); k = 2.5; s = 3.0; R = (64 + s * s) / (2 * s); F.line(0, 8j * k); F.line(16 * k, complex(16, 8) * k); F.line(0, 16 * k, dash=True, w=.4); F.line(8j * k, complex(16, 8) * k, dash=True, w=.4); a = dg(atan2(8, R - s)); F.arc(complex(8, s - R) * k, R * k, 90 + a, 90 - a); F.arc(complex(8, 8 - s + R) * k, R * k, 270 - a, 270 + a); F.line(complex(8, s) * k, complex(8, 8 - s) * k, w=.35)
    F.t(complex(8 * k, 8 * k + 2.6), 16); F.t(complex(8 * k, -2.8), 16); F.t(complex(-2.4, 4 * k), 8); F.t(complex(16 * k + 2.4, 4 * k), 8); F.t(complex(8 * k + 2.2, 4 * k), 2); put(25, F, 'The drum called *paṇava*', 70)
    F = Fig(); k = 2.5; T = complex(8.2, 6.2) * k; F.line(0, 5j * k); F.p(T); F.raw('\\draw[line width=.5pt] (0,%s) .. controls (%s,%s) and (%s,%s) .. (%s,%s);' % tuple(f2(v) for v in (5 * k, 3.4 * k, 5.2 * k, 6.4 * k, 6.6 * k, T.real, 10.4 * k))).raw('\\draw[line width=.5pt] (0,0) .. controls (%s,%s) and (%s,%s) .. (%s,%s);' % tuple(f2(v) for v in (6.6 * k, .3 * k, 7.6 * k, 5.4 * k, T.real, 10.4 * k))); F.p(complex(T.real, 10.4 * k)); F.t(complex(-2.4, 2.5 * k), 5); F.t(complex(3.6 * k, 7.2 * k), 9); F.t(complex(7.9 * k, 4.2 * k), 15); put(26, F, 'An elephant’s tusk', 70, 'The print has 14 at the back; the verse and the working have 15.')
    F = Fig(); k = 3.4; F.circle(0, 5 * k); F.line(-5 * k, 5 * k); F.line(-5j * k, 5j * k); F.poly(complex(-3, -4) * k, complex(3, -4) * k, complex(3, 4) * k, complex(-3, 4) * k); F.t(complex(0, 5 * k + 3), 'E', 'पू'); F.t(complex(5 * k + 2.8, 0), 'S', 'द'); F.t(complex(0, -5 * k - 3), 'W', 'प'); F.t(complex(-5 * k - 2.8, 0), 'N', 'उ'); F.t(complex(1.7, 4.5 * k), 1); F.t(complex(1.7, -4.5 * k), 1); F.t(complex(-4 * k, -2.2), 2); F.t(complex(4 * k, -2.2), 2)
    span(F, -3 * k + .6, 3 * k - .6, 3.2 * k, ''); F.L.pop(); F.T.pop(); F.L.pop(); F.line(complex(-3 * k + .6, 3.2 * k), complex(3 * k - .6, 3.2 * k), dash=True, arrow='<->', w=.4); F.t(complex(-1.4 * k, 3.2 * k - 2.3), 6); F.line(complex(-2.3 * k, -4 * k + .6), complex(-2.3 * k, 4 * k - .6), dash=True, arrow='<->', w=.4); F.t(complex(-1.75 * k, -1.4 * k), 8); put(27, F, 'A circle of diameter 10 cut into a rectangle and four bows', 73, 'In his drawings east is above.')
    F = Fig()
    for n in (2, 4, 7, 8): r = n * 1.7; F.circle(complex(r, 0), r); F.line(0, 2 * r); F.raw('\\fill (%s,0) circle[radius=.35];' % f2(r + F.dx)); F.t(complex(r, -2.3 if n > 2 else -1.8), n); F.shift(7)
    put(28, F, 'Four circles with their diameters', 76)
    F = Fig(); r = 25; q = lambda a: r * complex(cos(rd(a)), sin(rd(a))); F.circle(0, r); F.line(-r, r, w=.4); F.line(-r * 1j, r * 1j, w=.4); F.poly(q(60), q(120), q(240), q(300), w=.4); F.poly(q(30), q(150), q(210), q(330), w=.4); [F.line(q(a), q(a + 180), w=.4) for a in (30, 60, 120, 150)]; F.line(q(90), q(0), w=.4); F.line(0, q(45), w=.4); F.t(complex(0, r + 3), 'E', 'पू'); F.t(complex(r + 2.8, 0), 'S', 'द'); F.t(complex(0, -r - 3), 'W', 'प'); F.t(complex(-r - 2.8, 0), 'N', 'उ'); put(29, F, 'The Sines for half signs, from triangles and quadrilaterals', 79)
    F = Fig(); F.line(0, 32, w=.8); F.p(1j); F.p(-1j); put(30, F, 'The first line', 85)
    def fish(F, ext=1.0): a = 11.5; R = 14.5; h = sqrt(R * R - (a - 5.2) ** 2) ; t = dg(atan2(h, a - 5.2)); F.arc(complex(-a + 5.2, 0), R, -t - 4, t + 4); F.arc(complex(a - 5.2, 0), R, 180 - t - 4, 180 + t + 4); F.line(-17, 17); F.line(complex(0, -h - 1.5), complex(0, h + 1.5)); return h
    F = Fig(); fish(F); put(31, F, 'The “fish” of two arcs, and the perpendicular through its mouth and tail', 86); F = Fig(); h = fish(F); F.line(-17, complex(0, h), 17, w=.7); put(32, F, 'The triangle', 86); F = Fig(); F.line(complex(0, 17), 20, w=.8); put(33, F, 'The first diagonal', 86); F = Fig(); F.line(complex(0, 15), 22, w=.8); F.line(0, complex(22, 15), w=.8); put(34, F, 'The second one across it', 86); F = Fig(); F.poly(0, 24, complex(24, 16), 16j); F.line(0, complex(24, 16)); F.line(16j, 24); put(35, F, 'The sides filled in', 87)
    F = Fig(); k = 2.1; F.poly(0, 12j * k, 5 * k); F.side(0, 12j * k, 12); F.side(12j * k, 5 * k, 13); F.t(complex(2.5 * k, -2.8), 5); put(36, F, 'Gnomon, shadow, and the radius of its own circle', 90)
    F = Fig(); k = .55; lamp(F, 72, 96, 12, 80, k); span(F, 0, 80 * k, -3.6, 80); put(37, F, 'A lamp of 72, a gnomon 80 away', 91); F = Fig(); k = 1.1; lamp(F, 30, 100 / 3, 12, 20, k); span(F, 0, 20 * k, -3.6, 20); put(38, F, 'A lamp of 30, a gnomon 20 away', 91); F = Fig(); k = .55; lamp(F, 72, 96, 12, 80, k); F.t(complex(88 * k, -2.8), 16); put(39, F, 'The shadow is known', 92); F = Fig(); k = .62; lamp(F, 72, 60, 12, 50, k, labH=False); span(F, 0, 50 * k, -3.6, 50); F.t(complex(55 * k, -3.6), 10); put(40, F, 'The height of the lamp is asked', 93)
    def two(F, H, g1, s1, g2, s2, d, k): F.poly(0, complex(0, H * k), complex((g2 + s2) * k)); F.line(complex(0, H * k), complex((g1 + s1) * k)); [F.line(complex(g * k), complex(g * k, 12 * k)) for g in (g1, g2)]; span(F, (g1 + s1) * k, (g2 + s2) * k, -3.8, d)
    F = Fig(); k = .8; two(F, 60, 40, 10, 64, 16, 30, k); F.t(complex(40 * k - 2.5, 6 * k), 12); F.t(complex(64 * k - 2.5, 6 * k), 12); F.t(complex(45 * k - .6, 2.2), 10); F.t(complex(71 * k, 2.2), 16); put(41, F, 'Two gnomons, and the distance between the tips of their shadows', 94)
    F = Fig(); k = 1.35; two(F, 48, 15, 5, 21, 7, 8, k); F.t(complex(15 * k - 2.5, 7 * k), 12); F.t(complex(19.2 * k, 6.2 * k), 12); F.t(complex(16.9 * k, 1.9), 5); F.t(complex(23.6 * k, 1.9), 7); put(42, F, 'Two gnomons nearer to each other', 94)
    F = Fig()
    for a, b in ((3, 4), (6, 8), (12, 9)): k = 2.7; F.poly(0, complex(0, a * k), b * k); F.t(complex(-2.5, a * k / 2), a); F.t(complex(b * k / 2, -2.8), b); F.shift(9)
    put(43, F, 'Base and upright; the hypotenuse is asked', 97); F = Fig()
    for s in (2, 1): k = 3.2; c = 5 - s; w = sqrt(25 - c * c); F.circle(5 * k, 5 * k); F.line(complex(5 * k, -5 * k), complex(5 * k, 5 * k)); F.line(complex((5 - w) * k, c * k), complex((5 + w) * k, c * k)); F.t(complex(5 * k + 2.1, (c + s / 2) * k), s); F.t(complex(5 * k + 2.1, (c - 5) / 2 * k), 10 - s); F.t(complex(5 * k - 2.8, 0), 10); F.shift(9)
    put(44, F, 'Two arrows of a circle, 2 and 8, 1 and 9', 97); F = Fig(); r = 17; x = -11.5; y = sqrt(r * r - x * x); F.circle(0, r); F.line(-r, r, w=.4); F.line(complex(x), r, w=.9); F.line(complex(x, -y), complex(x, y), w=.9); F.line(0, complex(x, y), w=.9); put(45, F, 'The hawk and the mouse in the circle', 98, 'The hawk sits at the upper end of the chord, the mouse runs along the diameter from its right end, and they meet in the center.')
    F = Fig(); k = 1.9; F.line(12j * k, 0, 24 * k, w=.6); F.line(12j * k, 9 * k, w=.6); F.t(complex(-2.8, 6 * k), 12); span(F, 0, 24 * k, -3.6, 24); put(46, F, 'The hawk on the wall and the mouse', 99); F = Fig(); k = .72; F.line(18j * k, 0, 81 * k, w=.6); F.line(18j * k, 38.5 * k, w=.6); F.t(complex(-2.8, 9 * k), 18); span(F, 0, 81 * k, -3.6, 81); put(47, F, 'The hawk on the pillar and the mouse', 99)
    for n, H, b, c in ((48, 18, 6, 8), (49, 16, 8, 6)): F = Fig(); k = 2.2; F.line(complex(0, H * k), 0, b * k, complex(0, c * k), w=.6); vspan(F, -4.6, 0, H * k, H); F.t(complex(b * k / 2, -2.8), b); put(n, F, 'The bamboo of %d' % H, 100)
    for n, v, c, y, pg in ((50, 8, 24, .8, 101), (51, 6, 48, .8, 102)): F = Fig(); r = 21; x = sqrt(1 - y * y); F.circle(0, r, fill='black!12'); F.line(-r, r, w=.35); F.line(complex(-x * r, y * r), complex(x * r, y * r), w=.35); F.line(0, 1j * r, w=.8); F.line(0, complex(x, y) * r, w=.8); lotus(F, 1j * r - 1.2j); lotus(F, complex(x, y) * r - .8j); F.t(complex(-2.6, (1 + y) / 2 * r), v); F.t(complex(x * r * .5, y * r - 2.4), c); put(n, F, 'The lotus that goes under at a distance of %d' % c, pg, '' if n == 50 else 'Not to scale: the lotus is 195 fingerbreadths long.')
    F = Fig(); k = 3.2; F.poly(0, 12 * k, complex(12, 6) * k, 6j * k, w=.6); F.line(complex(12, 6) * k, 4 * k, w=.5); F.line(complex(12, 6) * k, complex(7.7, 6 * 3.7 / 8) * k, arrow='->', w=.5); F.line(6j * k, 3j * k, arrow='->', w=.5); F.line(0, 2.1 * k, arrow='->', w=.5); F.t(complex(-2.4, 3 * k), 6); F.t(complex(6 * k, 6 * k + 2.6), 12); F.t(complex(6 * k, 6 * k + 6.6), 'N', 'उ'); F.t(complex(12 * k + 3.4, 3 * k), 'E', 'पू'); F.t(complex(6 * k, -3.4), 'S', 'द'); put(52, F, 'The fish swims across, the heron walks along two sides', 102)
    F = Fig(); k = 2.9; X = 12 - 36 / 11; F.poly(0, 12 * k, complex(12, 10) * k, 10j * k, w=.6); F.line(10j * k, X * k, w=.5); F.line(10j * k, complex(X * .5, 5) * k, arrow='->', w=.5); F.line(complex(12, 10) * k, complex(12, 5) * k, arrow='->', w=.5); F.line(12 * k, 10.3 * k, arrow='->', w=.5); F.t(complex(6 * k, 10 * k - 2.6), 12); F.t(complex(12 * k - 3.2, 4.2 * k), 10); F.t(complex(6 * k, 10 * k + 3.2), 'E', 'पू'); F.t(complex(12 * k + 3.2, 5 * k), 'S', 'द'); F.t(complex(6 * k, -3.4), 'W', 'प'); F.t(complex(-3.2, 5 * k), 'N', 'उ'); put(53, F, 'The second pond', 103)
    F = Fig(); k = .62; F.circle(16 * k, 16 * k); F.circle((24 + 40) * k, 40 * k); F.line(0, 104 * k, w=.4); F.t(complex(12 * k, 2.4), 32); F.t(complex(28 * k, 2.4), 8); F.t(complex(64 * k, 2.4), 80); put(54, F, 'The darkness of diameter 80 and the Moon of 32, with a bite of 8', 104)
    F = Fig()
    for n in (5, 8, 14): k = 1.9; A = complex(n / 2, n * sqrt(3) / 2) * k; G = complex(n / 2, n / (2 * sqrt(3))) * k; F.poly(0, n * k, A); [F.line(G, q, w=.4) for q in (0, n * k, A)]; F.t(complex(n * k / 2, -2.8), n); F.shift(9)
    put(55, F, 'Piles on a triangular ground, from above', 110); F = Fig()
    for n in (7, 8, 17): k = 1.7; F.poly(0, n * k, complex(n, n) * k, n * 1j * k); F.line(0, complex(n, n) * k, w=.4); F.line(n * k, n * 1j * k, w=.4); F.t(complex(n * k / 2, -2.8), n); F.shift(9)
    put(56, F, 'Piles of squares, from above', 111)
    def nest(F, n, k, lab):
        c = complex(n, n) * k / 2 * 1
        for j in range(1, n + 1): d = complex(j, j) * k / 2; F.poly(c - d, c + d.conjugate(), c + d, c - d.conjugate(), w=.4)
        F.line(0, 2 * c, w=.4); F.line(2 * c.real, 2j * c.imag, w=.4); F.t(complex(c.real, -2.8), lab)
    F = Fig(); nest(F, 5, 5.2, 5); F.shift(13); nest(F, 4, 5.2, 4); put(57, F, 'Piles of cubes, from above, with 5 and 4 layers', 111); F = Fig(); nest(F, 9, 4.6, 9); put(58, F, 'A pile of cubes with 9 layers', 112)
    return O
if __name__ == '__main__':
    import subprocess; from pathlib import Path
    H = Path(__file__).resolve().parent; B = H / 'figs_try'; B.mkdir(exist_ok=True); O = figs(); print(len(O), 'figures; highest', max((round(v['h']), k) for k, v in O.items()))
    t = r'\documentclass[10pt]{article}\usepackage[a4paper,margin=9mm]{geometry}\usepackage[T1]{fontenc}\usepackage{tikz}\usepackage{multicol}\newcommand{\FN}[1]{{\fontsize{8.6}{8.6}\selectfont #1}}\pagestyle{empty}\begin{document}\begin{multicols}{3}\centering' + '\n'.join('\\par\\vskip 3mm\\begin{minipage}{\\linewidth}\\centering\\resizebox{%s}{!}{%s}\\par{\\tiny %s}\\end{minipage}' % ('\\ifdim\\width>\\linewidth\\linewidth\\else\\width\\fi', v['en'], k) for k, v in O.items()) + r'\end{multicols}\end{document}'
    (B / 'sheet.tex').write_text(t, encoding='utf-8'); r = subprocess.run(['pdflatex', '-interaction=nonstopmode', 'sheet.tex'], cwd=B, capture_output=True, text=True, errors='replace'); print([l for l in r.stdout.split('\n') if l.startswith('!') or 'Output' in l][:6])
