"""Chi tiết dùng lại, vẽ quanh gốc (0,0)."""
import math
from svg import polar, smooth

CREAM, INK = "#FFF3DC", "#2B2A3A"
RED, REDD, REDL = "#D8392F", "#A82428", "#F0604A"
GOLD, GOLDD, GOLDL = "#F2B136", "#CF8420", "#FFD773"
GRN, GRND, GRNL = "#4E9A51", "#2C6B45", "#8CC262"
PINK, PINKD, PINKL = "#F08CA6", "#D65A81", "#FBC3CE"


def leaf(a, L=60, W=16, c=GRN, d=GRND, vein=True):
    """Lá mọc từ gốc theo trục +x."""
    a.path(f"M0 0C{L*.25:.1f} {-W*1.3:.1f} {L*.7:.1f} {-W*1.1:.1f} {L} 0C{L*.7:.1f} {W*1.1:.1f} {L*.25:.1f} {W*1.3:.1f} 0 0Z", c)
    a.path(f"M0 0C{L*.25:.1f} {W*1.3:.1f} {L*.7:.1f} {W*1.1:.1f} {L} 0Z", d)
    if vein:
        for i, k in ((.2, .5), (.38, .55), (.56, .42)):
            a.line([(L*i, 0), (L*(i+.12), -W*k)], d, W*.07)
            a.line([(L*i, 0), (L*(i+.12), W*k)], c, W*.07)


def blossom(a, r=20, c=PINK, d=PINKD, l=PINKL):
    """Hoa đào, hoa mai năm cánh."""
    for i in range(5):
        with a.at(rot=i*72-90):
            a.path(smooth([(0, 0), (r*.45, -r*.42), (r*.95, -r*.36), (r*1.06, 0), (r*.95, r*.36), (r*.45, r*.42)]), c)
            a.path(smooth([(r*.1, 0), (r*.5, -r*.16), (r*.75, 0), (r*.5, r*.16)]), l)
    for i in range(10):
        x, y = polar(0, 0, r*(.5 if i % 2 else .38), i*36)
        a.line([(0, 0), (x, y)], d, r*.045)
        a.el(x, y, r*.065, fill=GOLDL)
    a.el(0, 0, r*.14, fill=d)


def bud(a, r=9, c=PINK, d=PINKD):
    a.el(0, -r*.8, r*.75, r, fill=c)
    a.path(f"M{-r*.7} {-r*.4}Q0 {r*.9} {r*.7} {-r*.4}Q0 {-r*.1} {-r*.7} {-r*.4}Z", d)


def petal(a, L, W, c):
    a.path(f"M0 0C{-W*.7:.1f} {-L*.18:.1f} {-W*.72:.1f} {-L*.62:.1f} 0 {-L:.1f}C{W*.72:.1f} {-L*.62:.1f} {W*.7:.1f} {-L*.18:.1f} 0 0Z", c)


def lotus(a, s=1.0):
    """Sen nhìn ngang, đáy hoa ở gốc."""
    with a.at(s=s):
        for rot, L, W, c, l in [
            (-34, 104, 48, "#D9648A", None), (34, 104, 48, "#D9648A", None),
            (-14, 116, 50, "#E27A9B", None), (14, 116, 50, "#E27A9B", None),
            (-62, 104, 46, "#E98AA8", PINKL), (62, 104, 46, "#E98AA8", PINKL),
            (0, 112, 54, "#F29DB5", "#FCD3DB"),
            (-84, 88, 34, "#F5AEC1", "#FDDDE3"), (84, 88, 34, "#F5AEC1", "#FDDDE3"),
            (-42, 92, 48, "#F7B6C7", "#FFE3E8"), (42, 92, 48, "#F7B6C7", "#FFE3E8"),
            (-15, 80, 42, "#FBC9D4", "#FFECEF"), (15, 80, 42, "#FBC9D4", "#FFECEF"),
        ]:
            with a.at(rot=rot):
                petal(a, L, W, c)
                if l:
                    with a.at(y=-L*.1):
                        petal(a, L*.62, W*.5, l)
        a.path("M-26 -3Q0 16 26 -3Q0 -14 -26 -3Z", GRN)


def lotus_bud(a, s=1.0):
    with a.at(s=s):
        for rot, c in ((-13, "#D9648A"), (13, "#E27A9B"), (0, "#F5AEC1")):
            with a.at(rot=rot):
                petal(a, 82, 40, c)
        a.path("M-16 -8Q0 10 16 -8Q0 -16 -16 -8Z", GRN)


def lotus_leaf(a, rx=100, ry=34, c="#3F8F63", d="#2E7452", l="#66AE7A"):
    a.el(0, ry*.14, rx, ry, fill=d)
    a.el(0, 0, rx, ry, fill=c)
    for i in range(12):
        x, y = polar(0, 0, 1, i*30+8)
        a.line([(x*rx*.1, y*ry*.1), (x*rx*.86, y*ry*.86)], l, 2)
    a.el(0, 0, rx*.1, ry*.12, fill=l)


def non_la(a, s=1.0):
    """Nón lá nhìn ngang, vành ở y=0, đỉnh ở y=-92."""
    with a.at(s=s):
        a.path("M-120 0Q0 34 120 0Q0 16 -120 0Z", "#B98A4A")
        a.path("M-120 0Q-54 -40 0 -92Q54 -40 120 0Q0 30 -120 0Z", "#F3DDA6")
        a.path("M0 -92Q54 -40 120 0Q76 13 28 14Q30 -40 0 -92Z", "#DDBC79")
        for i in range(1, 8):
            t = i/8
            w, y = 108*t*(1-t)+120*t*t, -92*(1-t)**2-80*t*(1-t)
            a.line([(-w+1, y), (0, y+15*t), (w-1, y)], "#C39A58", 1.5)
        for x in (-84, -44, -6, 34, 78):
            a.line([(0, -92), (x*.5, -44), (x, 15-abs(x)*.09)], "#E8CB8E" if x < 20 else "#CDA965", 1.6)
        a.el(0, -91, 3.4, 3, fill="#B98A4A")


def lantern(a, kind="round", c=RED, d=REDD, l=REDL, s=1.0, glow=True):
    """Đèn lồng lụa, móc treo ở gốc, thân bên dưới."""
    W, H = {"round": (62, 100), "onion": (64, 126), "tube": (38, 124), "flat": (80, 78), "drop": (56, 128)}[kind]

    def prof(t):
        if kind == "round":
            return max(.3, math.sin(math.pi*(.08+.84*t))**.75)
        if kind == "onion":
            return .24+.76*math.sin(math.pi*min(1, t*.98+.02)**.72)**1.2
        if kind == "tube":
            return .82+.18*math.sin(math.pi*t)
        if kind == "flat":
            return max(.25, math.sin(math.pi*(.07+.86*t))**.8)
        return .22+.78*math.sin(math.pi*t**1.45)**1.1
    ts = [i/8 for i in range(9)]

    def edge(k):
        return [(k*W*prof(t), 26+H*t) for t in ts]
    with a.at(s=s):
        a.line([(0, 0), (0, 22)], GOLDD, 2.5)
        body = smooth(edge(-1), False)+"L"+smooth(edge(1)[::-1], False)[1:]+"Z"
        a.path(body, c)
        a.path(smooth(edge(.34), False)+"L"+smooth(edge(1)[::-1], False)[1:]+"Z", d)
        a.path(smooth(edge(-.8), False)+"L"+smooth(edge(-.36)[::-1], False)[1:]+"Z", l)
        if glow:
            a.path(smooth(edge(-.36), False)+"L"+smooth(edge(.3)[::-1], False)[1:]+"Z", GOLDL, op=.45)
        for k in (-.8, -.36, .34, .72):
            a.path(smooth(edge(k), False), "none", d if k < .5 else c, 1.8)
        t0, t1 = W*prof(0)+5, W*prof(1)+5
        a.rect(-t0, 20, t0*2, 9, GOLD, 3)
        a.rect(-t0, 25, t0*2, 4, GOLDD, 2)
        y = 24+H
        a.rect(-t1, y-1, t1*2, 9, GOLD, 3)
        a.rect(-t1, y+4, t1*2, 4, GOLDD, 2)
        a.line([(0, y+8), (0, y+20)], GOLDD, 2.5)
        a.el(0, y+22, 5.5, fill=GOLD)
        for i in range(-3, 4):
            a.line([(i*1.3, y+27), (i*2.6, y+60-abs(i)*2)], c if i % 2 else d, 2.6)
        a.rect(-6, y+26, 12, 6, GOLDL, 2)


def lime_half(a, r=30):
    a.el(0, 0, r, fill="#5E9E3A")
    a.el(0, 0, r*.9, fill="#EAF2C0")
    for i in range(9):
        with a.at(rot=i*40):
            a.path(smooth([(r*.12, 0), (r*.62, -r*.24), (r*.78, 0), (r*.62, r*.24)]), "#A9CF55")
            a.path(smooth([(r*.3, -r*.02), (r*.6, -r*.13), (r*.68, -r*.02)]), "#C9E17E")


def chili(a, L=90, c=RED, d=REDD):
    a.path(f"M0 -8C{L*.3} -16 {L*.7} -10 {L} 10C{L*.65} 8 {L*.3} 12 0 8Z", c)
    a.path(f"M0 2C{L*.3} 6 {L*.7} 2 {L} 10C{L*.65} 8 {L*.3} 12 0 8Z", d)
    a.line([(L*.12, -5), (L*.35, -7), (L*.55, -4)], "#F58A72", 2.4)
    a.path("M4 -9Q-8 -9 -8 0Q-8 9 4 9Q0 0 4 -9Z", GRN)
    a.line([(-7, 0), (-16, -2), (-23, -9)], GRND, 4)


def chili_ring(a, r=9):
    a.el(0, 0, r, r*.86, fill=RED)
    a.el(0, 0, r*.66, r*.54, fill="#F9A48A")
    for i in range(3):
        x, y = polar(0, 0, r*.32, i*120)
        a.el(x, y, r*.15, fill=CREAM)


def onion_ring(a, r=9, c=GRN):
    a.el(0, 0, r, r*.85, fill=c)
    a.el(0, 0, r*.6, r*.48, fill="#D6EBA9")
    a.el(0, 0, r*.3, r*.22, fill="#9CC868")


def cilantro(a, s=1.0, c=GRN, d=GRND):
    with a.at(s=s):
        a.line([(0, 40), (2, 14), (0, -8)], d, 3)
        for x, y, r in ((-16, -4, -50), (16, -4, 50), (0, -20, 0)):
            a.line([(0, 12), (x, y)], d, 2.4)
            with a.at(x, y, rot=r):
                a.blob([(0, 8), (-10, 6), (-15, -3), (-8, -6), (-9, -15), (-1, -12), (4, -18), (8, -10), (15, -6), (10, 1), (10, 7)], c)
                a.line([(0, 6), (0, -8)], d, 1.6)


def coffee_bean(a, r=16):
    a.el(0, 0, r, r*.68, fill="#6B3A22")
    a.path(f"M{-r} 0A{r} {r*.68} 0 0 0 {r} 0Q0 {r*.5} {-r} 0Z", "#4E2817")
    a.line([(-r*.82, 0), (-r*.3, r*.16), (r*.3, -r*.16), (r*.82, 0)], "#2F160C", r*.14)


def envelope(a, w=92, h=140, flower=True):
    """Bao lì xì, không có chữ."""
    a.rect(-w/2+5, -h/2+6, w, h, "#7E1A20", 7, .35)
    a.rect(-w/2, -h/2, w, h, RED, 7)
    a.path(f"M{-w/2} {-h/2+7}Q{-w/2} {-h/2} {-w/2+7} {-h/2}H{w/2-7}Q{w/2} {-h/2} {w/2} {-h/2+7}V{-h/2+22}Q0 {-h/2+62} {-w/2} {-h/2+22}Z", REDD)
    a.line([(-w/2, -h/2+22), (0, -h/2+42), (w/2, -h/2+22)], GOLD, 2.5)
    a.el(0, -h/2+42, 9, fill=GOLD)
    a.el(0, -h/2+42, 5, fill=GOLDD)
    if not flower:
        return
    with a.at(0, 24):
        blossom(a, 24, GOLD, GOLDD, GOLDL)


def banh_chung(a, s=1.0):
    """Bánh chưng góc nhìn chéo."""
    with a.at(s=s):
        a.poly([(-100, -14), (0, 34), (0, 92), (-100, 42)], "#2F6B3C")
        a.poly([(100, -14), (0, 34), (0, 92), (100, 42)], "#235532")
        a.poly([(0, -62), (100, -14), (0, 34), (-100, -14)], "#4C9150")
        a.poly([(0, -62), (50, -38), (-50, 10), (-100, -14)], "#5EA45B")
        a.line([(-50, 10), (50, -38)], "#3B7C45", 2)
        for t in (.18, .36, .64, .82):
            a.line([(-100+100*t, -14+48*t), (100*t, -62+48*t)], "#4C9150" if t > .5 else "#6DB267", 1.2)
        a.poly([(-100, -14), (-60, 5), (-78, 53), (-100, 42)], "#39794A")
        a.poly([(0, 34), (40, 15), (22, 81), (0, 92)], "#2B6239")
        for t in (.3, .7):
            for p, q, r in (((-100, -14), (0, 34), 1), ((100, -14), (0, 34), -1)):
                x, y = p[0]+(q[0]-p[0])*t, p[1]+(q[1]-p[1])*t
                a.line([(x+100*r, y-48), (x, y), (x, y+57)], "#EBCB83", 5, curve=False)


def basket(a, w=120, h=60):
    a.path(f"M{-w/2} 0L{-w*.38} {h}Q0 {h+10} {w*.38} {h}L{w/2} 0Z", "#C58A45")
    a.path(f"M{w*.12} 0L{w*.1} {h+5}Q{w*.28} {h+4} {w*.38} {h}L{w/2} 0Z", "#A66E33")
    n = 9
    for i in range(1, 5):
        y = h*i/5
        k = 1-.24*i/5
        for j in range(n):
            if (i+j) % 2:
                x = -w/2*k+w*k*(j+.5)/n
                a.line([(x-w*k/n*.38, y), (x+w*k/n*.38, y)], "#E0AC63", h*.09)
    a.rect(-w/2-5, -6, w+10, 12, "#E0AC63", 6)
    a.rect(-w/2-5, 0, w+10, 6, "#B97D3B", 3)
