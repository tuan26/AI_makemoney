"""Các hình trong bộ. Mỗi hàm trả về một Art."""
import math
from svg import Art, polar, poly, smooth
from parts import *  # noqa: F403


def pho():
    a = Art(bg="#1E5F63", seed=4)
    for i in range(6):
        a.rect(0, i*150, 1200, 147 if i < 5 else 150, ["#226A6D", "#20656A", "#246E70"][i % 3])
        for _ in range(4):
            x, y = a.r.uniform(-50, 1000), i*150+a.r.uniform(20, 130)
            a.line([(x, y), (x+90, y-4), (x+190, y+3), (x+290, y)], "#1C5B60", 3)
    # khăn trải
    a.poly([(95, 120), (840, 60), (905, 800), (150, 860)], "#123F45", .45)
    a.poly([(85, 105), (830, 45), (895, 785), (140, 845)], "#F1E2C4")
    a.poly([(108, 128), (810, 71), (872, 764), (161, 820)], "#E3C99B")
    a.poly([(116, 136), (802, 80), (863, 757), (168, 811)], "#F1E2C4")
    cx, cy = 490, 448
    a.el(cx+20, cy+26, 322, fill="#A98C5E", op=.55)
    a.el(cx, cy, 318, fill="#FBFAF4")
    a.path(f"M{cx-318} {cy}A318 318 0 0 0 {cx+318} {cy}A330 330 0 0 1 {cx-318} {cy}Z", "#D5DEDF")
    a.el(cx, cy, 304, stroke="#2D5FA3", sw=5, fill="none")
    for i in range(36):
        x, y = polar(cx, cy, 286, i*10)
        with a.at(x, y, rot=i*10+90):
            if i % 2:
                a.el(0, 0, 5, fill="#2D5FA3")
            else:
                for r in (-45, 0, 45):
                    with a.at(0, 7, rot=r):
                        petal(a, 17, 11, "#2D5FA3")
    a.el(cx, cy, 268, stroke="#2D5FA3", sw=3, fill="none")
    a.el(cx, cy, 260, fill="#C9D3D2")
    a.el(cx+3, cy+6, 252, fill="#A85F22")
    a.el(cx+3, cy+8, 246, fill="#C97A2C")
    a.el(cx-4, cy+4, 226, fill="#D68C38")
    with a.clip(f"M{cx-246} {cy+8}a246 246 0 1 0 492 0a246 246 0 1 0 -492 0Z", "noodles"):
        for k, (ox, oy, rot) in enumerate([(-70, 80, -20), (70, 90, 35), (0, 10, 100), (-90, -50, 70), (90, -60, -35)]):
            with a.at(cx+ox, cy+oy, rot=rot):
                for j in range(11):
                    y = (j-5)*13
                    L = 150*math.sqrt(max(.1, 1-(y/82)**2))
                    p = [(-L, y+a.r.uniform(-7, 7)), (-L*.4, y-20+a.r.uniform(-5, 5)), (L*.3, y+16+a.r.uniform(-5, 5)), (L, y+a.r.uniform(-8, 8))]
                    a.line([(x, q+4) for x, q in p], "#C99A56", 12)
                    a.line(p, "#FBEBCB", 10)
                    a.line([(x, q-2.5) for x, q in p], "#FFF8E6", 2.5)
    # thịt bò
    for x, y, rot, s, rare in [(-120, -92, -25, 1.05, 0), (-38, -128, 12, 1.05, 1), (62, -112, 30, 1.0, 0), (-150, 0, -70, .95, 1), (-70, -28, 8, 1.05, 0), (28, -42, -14, 1.0, 1)]:
        with a.at(cx+x, cy+y, s, rot):
            pts = [(-72, 6), (-58, -30), (-14, -42), (36, -38), (70, -14), (64, 22), (24, 38), (-32, 36)]
            a.blob([(u+4, v+8) for u, v in pts], "#7A3B1C", .45)
            a.blob(pts, "#F4DCC0")
            a.blob([(u*.9+2, v*.84+2) for u, v in pts], "#D9776A" if rare else "#A5694C")
            a.blob([(u*.62-4, v*.5-4) for u, v in pts], "#E79587" if rare else "#B87C5C")
            for v in (-18, -4, 10, 22):
                a.line([(-46, v+3), (-10, v-5), (22, v), (48, v-5)], "#F6CDBF" if rare else "#8A5238", 2.4)
    # hành, ớt, rau
    for i in range(34):
        x, y = polar(0, 0, a.r.uniform(20, 205), a.r.uniform(-20, 200))
        with a.at(cx+x, cy+y, rot=a.r.uniform(0, 180)):
            onion_ring(a, a.r.uniform(7, 11), GRN if i % 3 else "#79B24C")
    for x, y, r, s in [(118, 58, 20, 1.5), (62, 122, -30, 1.4), (150, -10, 70, 1.3)]:
        with a.at(cx+x, cy+y, s, r):
            cilantro(a)
    for x, y in [(-60, 96), (10, 60), (-118, 72), (96, 10), (-10, 150), (165, 90)]:
        with a.at(cx+x, cy+y, rot=x):
            chili_ring(a, 13)
    for x, y, r in [(-200, 60, 9), (-186, 92, 6), (205, 40, 8), (190, -90, 9), (-20, 215, 8), (20, 222, 5), (-205, -60, 6), (110, -190, 7)]:
        a.el(cx+x, cy+y, r, fill="#EBB565", stroke="#F6D79A", sw=1.5)
    # đũa
    for dx, rot in ((0, 0), (42, 3)):
        with a.at(880+dx, 95, rot=6+rot):
            a.path("M-9 0L9 0L5 700L-5 700Z", "#0F3D43", op=.35)
            with a.at(-10, -10):
                a.path("M-9 0Q0 -8 9 0L5 700Q0 705 -5 700Z", "#8A3B24")
                a.path("M2 -3L9 0L5 700L1 702Z", "#6A2A1A")
                a.rect(-9, 30, 18, 8, GOLD)
                a.rect(-8.7, 48, 17.4, 4, GOLD)
    # đĩa rau
    a.el(1058, 262, 126, fill="#123F45", op=.45)
    a.el(1048, 250, 126, fill="#FBFAF4")
    a.el(1048, 250, 112, fill="#E3E9E6")
    a.el(1048, 250, 104, fill="#F4F5EF")
    for i in range(26):
        x, y = polar(1010, 285, a.r.uniform(0, 48), a.r.uniform(0, 360))
        t = a.r.uniform(0, 6.3)
        u, v = 30*math.cos(t), 30*math.sin(t)
        a.line([(x-u, y-v), (x+v*.25, y-u*.25), (x+u, y+v)], "#E9E3C4" if i % 2 else "#FFFDF0", 6)
        a.el(x+u, y+v, 6, 5, fill="#E5D37A")
    for x, y, r, L in [(1000, 235, -140, 74), (1010, 225, -95, 84), (1030, 225, -60, 80), (1000, 240, 180, 62), (1040, 235, -28, 70)]:
        with a.at(x, y, rot=r):
            leaf(a, L, 19, "#3F8B4E", "#2A6A40")
    for x, y in ((1100, 262), (1072, 314)):
        a.el(x+3, y+6, 34, fill="#C9D1CB")
        with a.at(x, y, rot=x):
            lime_half(a, 34)
    # chén tương ớt
    a.el(1078, 548, 82, fill="#123F45", op=.45)
    a.el(1070, 538, 82, fill="#FBFAF4")
    a.el(1070, 538, 74, fill="none", stroke="#2D5FA3", sw=3)
    a.el(1070, 538, 62, fill="#C9D3D2")
    a.el(1071, 541, 58, fill="#7E1F1B")
    a.el(1068, 538, 52, fill="#B8322A")
    a.path("M1030 520Q1046 496 1078 496Q1050 508 1040 530Z", "#E2624E")
    for x, y in ((1085, 548), (1060, 560), (1090, 520), (1055, 535), (1075, 570)):
        a.el(x, y, 4, 3, fill="#F6C26B")
    for x, y, r in ((985, 735, -18), (1000, 775, 6)):
        with a.at(x+6, y+8, 1.35, r):
            a.path("M0 -8C27 -16 63 -10 90 10C58 8 27 12 0 8Z", "#123F45", op=.45)
        with a.at(x, y, 1.35, r):
            chili(a)
    return a


def coffee():
    a = Art(bg="#F4B942", seed=2)
    a.el(600, 430, 380, fill="#F8CB62")
    a.el(600, 430, 300, fill="#FBD982")
    for x, y, r, L in [(-30, 120, 12, 230), (-40, 40, 40, 270), (60, -50, 72, 240), (210, -60, 100, 190), (1230, 120, 168, 230), (1240, 40, 140, 270), (1140, -50, 108, 240), (990, -60, 80, 190)]:
        with a.at(x, y, rot=r):
            leaf(a, L, 44, "#3C8455", "#2A6546")
    a.rect(0, 730, 1200, 170, "#8A4B2A")
    a.rect(0, 730, 1200, 16, "#A9623A")
    for y in (790, 850):
        a.line([(0, y), (400, y+3), (800, y-3), (1200, y)], "#74391F", 4)

    def glass(x, y, w, h, fill):
        """Cốc thuôn: đáy ở y, miệng ở y-h."""
        b = w*.8
        def side(t):
            return (b+(w-b)*t)/2
        a.el(x, y+6, b/2+34, 17, fill="#5E2D18", op=.55)
        a.path(f"M{x-w/2} {y-h}L{x-b/2} {y-8}Q{x-b/2+2} {y+4} {x-b/2+16} {y+4}H{x+b/2-16}Q{x+b/2-2} {y+4} {x+b/2} {y-8}L{x+w/2} {y-h}Z", "#FFFFFF", op=.42)
        fill(side)
        a.path(f"M{x-side(.9)+10} {y-h*.9}L{x-side(.14)+10} {y-h*.14}L{x-side(.14)+22} {y-h*.14}L{x-side(.9)+26} {y-h*.9}Z", "#FFFFFF", op=.45)
        a.path(f"M{x+side(.85)-12} {y-h*.85}L{x+side(.4)-12} {y-h*.4}", "none", "#FFFFFF", 5, .5)
        a.el(x, y-h, w/2, w*.065, fill="none", stroke="#FFFFFF", sw=5)

    def layer(x, y, h, side, t0, t1, c, top=None):
        i = 7
        s0, s1 = side(t0)-i, side(t1)-i
        y0, y1 = y-h*t0, y-h*t1
        e = 9
        a.path(f"M{x-s1} {y1}L{x-s0} {y0}Q{x} {y0+e*2} {x+s0} {y0}L{x+s1} {y1}Z", c)
        a.el(x, y1, s1, e, fill=top or c)
    # cốc phin
    gx, gy = 415, 770

    def f1(side):
        layer(gx, gy, 270, side, .03, .24, "#F9E6BF", "#FFF3D8")
        layer(gx, gy, 270, side, .25, .60, "#4A2415", "#6B3820")
        layer(gx, gy, 270, side, .235, .275, "#A9683C")
    a.line([(gx, 520), (gx, 606)], "#4A2415", 4)
    glass(gx, gy, 220, 270, f1)
    a.path(f"M{gx} 548Q{gx-9} 566 {gx} 570Q{gx+9} 566 {gx} 548Z", "#4A2415")
    # phin
    a.el(gx, 497, 158, 17, fill="#7F8C95")
    a.el(gx, 491, 158, 17, fill="#C9D3D8")
    a.el(gx, 489, 128, 11, fill="#A9B6BD")
    a.path(f"M{gx-100} 330L{gx-90} 484Q{gx} 502 {gx+90} 484L{gx+100} 330Z", "#C9D3D8")
    a.path(f"M{gx+30} 330L{gx+28} 496Q{gx+66} 493 {gx+90} 484L{gx+100} 330Z", "#93A1AA")
    a.path(f"M{gx-82} 340L{gx-74} 487Q{gx-60} 491 {gx-50} 492L{gx-54} 340Z", "#EEF3F5")
    a.path(f"M{gx+97} 372C{gx+160} 360 {gx+160} 450 {gx+92} 446", "none", "#7F8C95", 13)
    a.path(f"M{gx+97} 370C{gx+156} 358 {gx+156} 446 {gx+92} 443", "none", "#C9D3D8", 6)
    for y in (358, 462):
        a.line([(gx-98+(y-330)*.065, y), (gx, y+13), (gx+98-(y-330)*.065, y)], "#A9B6BD", 3.5)
    a.el(gx, 330, 108, 14, fill="#7F8C95")
    a.path(f"M{gx-108} 326Q{gx-80} 290 {gx} 288Q{gx+80} 290 {gx+108} 326Q{gx} 350 {gx-108} 326Z", "#DCE4E8")
    a.path(f"M{gx+20} 289Q{gx+84} 294 {gx+108} 326Q{gx+70} 337 {gx+36} 338Q{gx+44} 306 {gx+20} 289Z", "#A9B6BD")
    a.rect(gx-7, 268, 14, 22, "#7F8C95", 3)
    a.el(gx, 262, 19, 14, fill="#C9D3D8")
    a.el(gx-5, 258, 8, 5, fill="#F5F8F9")
    for dx, k in ((-62, 0), (0, 1), (60, 0)):
        a.line([(gx+dx+14*math.sin(q*.9), 236-q*(13+2*k)) for q in range(8)], "#FFFFFF", 9, .55)
    # cốc đá
    ix, iy = 790, 775

    def f2(side):
        layer(ix, iy, 380, side, .025, .16, "#F3D9A6", "#F9E6BF")
        layer(ix, iy, 380, side, .165, .40, "#B97745", "#B97745")
        layer(ix, iy, 380, side, .40, .84, "#7A4427", "#9A5D38")
        a.path(f"M{ix-side(.4)+7} {iy-152}Q{ix-50} {iy-196} {ix-10} {iy-150}T{ix+side(.4)-7} {iy-152}Q{ix} {iy-110} {ix-side(.4)+7} {iy-152}Z", "#9A5D38")
        for x, y, r, s in [(-48, -330, 14, 1), (34, -338, -18, 1.05), (-8, -272, 32, .95), (62, -262, 8, .9), (-62, -248, -12, .85), (20, -205, -28, .85)]:
            with a.at(ix+x, iy+y, s, r):
                a.rect(-30, -30, 60, 60, "#D9B38E", 11, .85)
                a.path("M-30 -19Q-30 -30 -19 -30H19Q30 -30 30 -19L12 -6L-16 -8Z", "#F4DFC6", op=.95)
                a.path("M-30 -19L-16 -8L-14 18L-22 29Q-30 28 -30 19Z", "#E8C9A6", op=.9)
    with a.at(ix+36, iy-470, rot=9):
        a.rect(-9, 0, 18, 330, "#D8392F", 5)
        a.rect(3, 0, 6, 330, "#A82428", 3)
    glass(ix, iy, 230, 380, f2)
    # hạt cà phê, đường, lá
    for x, y, r, s in [(570, 800, 20, 1.5), (610, 822, -30, 1.4), (545, 838, 70, 1.4), (980, 810, 10, 1.6), (1025, 836, -40, 1.5), (200, 818, -15, 1.5), (160, 846, 40, 1.4), (240, 850, 80, 1.3), (945, 850, 60, 1.4), (650, 852, 5, 1.3)]:
        a.el(x+3, y+15, 24, 7, fill="#5E2D18", op=.5)
        with a.at(x, y, s, r):
            coffee_bean(a)
    # hũ sữa đặc
    a.el(1040, 772, 92, 14, fill="#5E2D18", op=.5)
    a.path("M962 612V752Q962 774 1034 774Q1106 774 1106 752V612Z", "#F7F3E8")
    a.path("M1056 612V773Q1106 772 1106 752V612Z", "#DDD5C3")
    a.path("M962 656V716Q1034 734 1106 716V656Q1034 674 962 656Z", "#3E7FA8")
    a.path("M1056 668V727Q1086 724 1106 716V656Q1086 664 1056 668Z", "#2D648A")
    with a.at(1024, 706, .3):
        lotus(a)
    a.el(1034, 612, 72, 13, fill="#C9D3D8")
    a.el(1034, 611, 62, 9, fill="#FFF3D8")
    a.path("M1030 610L1088 520", "none", "#93A1AA", 8)
    a.el(1095, 508, 13, 18, fill="#C9D3D8")
    return a


def halong():
    a = Art(bg="#FBD7A0", seed=11)
    for i, c in enumerate(["#F7B98A", "#F9C592", "#FBD09A", "#FCDBA6", "#FDE4B4"]):
        a.path(f"M0 {i*95}H1200V{(i+1)*95+30}Q900 {(i+1)*95+4} 600 {(i+1)*95+26}T0 {(i+1)*95+20}Z", c)
    a.rect(0, 490, 1200, 70, "#FDE4B4")
    a.el(770, 330, 128, fill="#FCE9BE")
    a.el(770, 330, 96, fill="#FFF6DD")
    for x, y, s in [(180, 110, 1.1), (980, 130, .9), (520, 70, .7)]:
        for dx, dy, w in ((0, 0, 150), (50, -16, 90), (-60, 14, 100)):
            a.rect(x+dx*s, y+dy*s, w*s, 18*s, "#FFF1D6", 9*s, .8)

    def karst(x, base, w, h, c, shade, light, veg=None, seed=0):
        r = __import__("random").Random(seed)
        n = 7
        L = [(x-w/2*(1-(i/n)**2.4*.72)+r.uniform(-w*.03, w*.03), base-h*i/n) for i in range(n)]
        R = [(x+w/2*(1-(i/n)**2.1*.75)+r.uniform(-w*.03, w*.03), base-h*i/n) for i in range(n)]
        top = [(x-w*.1, base-h*.98), (x+w*.04, base-h)]
        o = L+top+R[::-1]
        d = smooth(o, False, 1/7)+"Z"
        a.path(d, c)
        mid = [(x+w*(.02+.09*math.sin(i*2.1+seed)), base-h*i/n) for i in range(n)]
        a.path(smooth(mid+[(x+w*.04, base-h)]+R[::-1], False, 1/7)+"Z", shade)
        for i in range(5):
            t = r.uniform(.12, .75)
            u = x-w*r.uniform(.12, .3)*(1-t*.5)
            a.path(smooth([(u, base-h*t), (u+w*.035, base-h*(t-.05)), (u+w*.02, base-h*(t-.13)), (u-w*.03, base-h*(t-.09))]), light)
        if veg:
            def bush(q, y, s, c):
                m = r.randint(3, 5)
                top = [(q-s+2*s*(u+.5)/m, y-s*r.uniform(.3, .62)*math.sin(math.pi*(u+.7)/(m+.4))-s*.1) for u in range(m)]
                pts = [(q-s, y+s*.12)]
                for u, v in top:
                    pts += [(u-s*.5/m, v+s*.13), (u, v)]
                a.blob(pts+[(q+s, y+s*.16), (q+s*.3, y+s*.36), (q-s*.4, y+s*.26)], c)
            for i in range(1, n):
                for (px, py), k in ((L[i], .75), (R[i], -.75), (mid[i], 0)):
                    if r.random() < .2:
                        continue
                    s = w*r.uniform(.055, .13)*(1-.25*i/n)
                    q, y = px+k*s, py+r.uniform(-.5, .5)*h/n
                    bush(q, y, s, veg[1] if k <= 0 else veg[0])
                    if r.random() < .55:
                        bush(q+s*r.uniform(-.6, .6), y+s*.38, s*.6, veg[0] if k <= 0 else veg[1])
            s = w*.13
            a.blob([(x-w*.03-s*1.2, base-h*.95), (x-w*.03-s*.6, base-h*1.02), (x-w*.03+s*.3, base-h*1.045), (x-w*.03+s*1.2, base-h*.985), (x+s, base-h*.93), (x-s*.5, base-h*.9)], veg[0])
    for x, w, h, s in [(90, 210, 210, 1), (250, 160, 150, 2), (400, 190, 240, 3), (560, 150, 130, 4), (960, 180, 190, 5), (1100, 220, 260, 6)]:
        karst(x, 560, w, h, "#C9AFA5", "#BDA09C", "#D6BFB0", None, s)
    a.rect(0, 535, 1200, 30, "#FBE3C0", op=.55)
    for x, w, h, s in [(20, 260, 330, 7), (300, 200, 250, 8), (1010, 210, 300, 9), (1180, 240, 390, 10)]:
        karst(x, 575, w, h, "#7F9A96", "#6A8587", "#97AFA6", ("#6F9384", "#64877C"), s)
    a.rect(0, 565, 1200, 335, "#5FAFAE")
    for i, c in enumerate(["#8CCBC0", "#72BDB6", "#5FAFAE", "#4A9EA1", "#3A8C93", "#2E7A85"]):
        y = 565+[0, 26, 62, 112, 180, 262][i]
        a.path(f"M0 {y}Q150 {y-8} 300 {y}T600 {y}T900 {y}T1200 {y}V900H0Z", c)
    for i in range(16):
        y = 572+i*17
        w = 210-i*5+a.r.uniform(-50, 40)
        a.rect(770-w/2+a.r.uniform(-22, 22), y, w, 6, "#FFF0C8", 3, .75)
    for _ in range(46):
        t = a.r.random()
        y = 590+280*t
        w = 26+80*t
        x = a.r.uniform(-20, 1180)
        a.rect(x, y, w, 2.5+3*t, "#A9DBCF" if a.r.random() < .5 else "#2E7A85", 2, .6)
    karst(160, 640, 330, 440, "#4F7F78", "#38646A", "#7FA396", ("#4B8C62", "#3A7657"), 13)
    a.el(160, 641, 190, 9, fill="#A9DBCF", op=.8)
    karst(1085, 655, 250, 330, "#4F7F78", "#38646A", "#7FA396", ("#4B8C62", "#3A7657"), 21)
    a.el(1085, 656, 146, 8, fill="#A9DBCF", op=.8)
    # thuyền buồm: gốc ở mạn nước
    with a.at(560, 730, 1.12, name="junk-boat"):
        for i in range(8):
            w = 330-i*28
            a.rect(-w/2+a.r.uniform(-12, 12), 14+i*13, w, 7, "#24606E" if i < 5 else "#8A4A38", 3, .6)

        def sail(x, y, w, h, lean):
            """Buồm cánh dơi có nẹp ngang."""
            n = 6
            lf, rt = [], []
            for i in range(n+1):
                t = i/n
                lf.append((x-w*(.30+.10*math.sin(math.pi*t*.9)), y-h*t*.86))
                rt.append((x+w*(.62*(1-t**2.2)+.06)+lean*t, y-h*(t*1.0)))
            d = f"M{lf[0][0]:.1f} {lf[0][1]:.1f}"
            for p, q in zip(lf, lf[1:]):
                d += f"Q{(p[0]+q[0])/2-4:.1f} {(p[1]+q[1])/2:.1f} {q[0]:.1f} {q[1]:.1f}"
            d += f"L{rt[-1][0]:.1f} {rt[-1][1]:.1f}"
            for p, q in zip(rt[::-1], rt[::-1][1:]):
                d += f"Q{(p[0]+q[0])/2+11:.1f} {(p[1]+q[1])/2:.1f} {q[0]:.1f} {q[1]:.1f}"
            a.line([(x, 0), (x, y-h-14)], "#4B2A20", 7)
            a.path(d+"Z", "#C4512F")
            for i in range(n):
                a.path(poly([lf[i], rt[i], (rt[i][0]*.985, rt[i][1]-h*.055), (lf[i][0], lf[i][1]-h*.05)]), "#A23E27")
                a.path(poly([(x-w*.3, lf[i+1][1]+h*.045), (x-w*.02, lf[i+1][1]+h*.035), (x-w*.02, lf[i+1][1]+h*.09), (x-w*.32, lf[i+1][1]+h*.1)]), "#DD7145")
            for p, q in zip(lf, rt):
                a.line([p, q], "#6B2A1C", 3.6)
        sail(-105, -62, 78, 165, -6)
        sail(8, -72, 128, 262, -10)
        sail(122, -80, 84, 172, -6)
        a.path("M-205 -58C-160 -34 120 -34 196 -84L178 -4Q170 14 150 14H-138Q-164 14 -176 -8Z", "#7A4128")
        a.path("M-186 -24C-120 -8 130 -10 185 -36L178 -4Q170 14 150 14H-138Q-164 14 -176 -8Z", "#5C2D1D")
        a.line([(-203, -57), (-150, -44), (-20, -38), (110, -50), (196, -84)], "#C98A4B", 7)
        a.rect(64, -92, 92, 40, "#D9A25C", 3)
        a.path("M54 -90Q110 -112 168 -98L164 -88Q110 -100 58 -82Z", "#7A4128")
        for x in (74, 102, 130):
            a.rect(x, -82, 17, 20, "#4B2A20", 2)
        for x in range(-150, 160, 38):
            a.el(x, -24+abs(x)*.02, 4.5, fill="#E3B26A")
    for x, y, s in [(420, 215, 1), (465, 190, .8), (505, 222, .65), (900, 250, .7), (935, 232, .55)]:
        with a.at(x, y, s):
            a.path("M-24 -6Q-12 -16 0 0Q12 -16 24 -6Q11 -9 0 6Q-11 -9 -24 -6Z", "#5B4A55")
    return a


def terraces():
    a = Art(bg="#CDE8E4", seed=5)
    a.rect(0, 0, 1200, 420, "#A9D8DC")
    a.path("M0 150Q300 110 600 160T1200 140V420H0Z", "#BFE2E0")
    a.path("M0 250Q300 215 600 262T1200 240V420H0Z", "#DDF0E2")
    a.el(880, 170, 92, fill="#FFF0BE")
    a.el(880, 170, 66, fill="#FFE08A")

    def range_(pts, c, c2):
        a.path(poly([(0, 520)])[:-1]+"L"+smooth(pts, False, 1/9)[1:]+"L1200 520Z", c)
        for i in range(1, len(pts)-1):
            if pts[i][1] < pts[i-1][1] and pts[i][1] < pts[i+1][1]:
                x, y = pts[i]
                e = pts[i+1]
                a.path(poly([(x, y+2), ((x+e[0])/2, (y+e[1])/2+3), (e[0]-8, e[1]+10), (x+38, e[1]+60), (x+16, e[1]+10), (x+22, (y+e[1])/2+10)]), c2)
    range_([(0, 300), (110, 215), (220, 290), (350, 170), (500, 300), (640, 225), (760, 300), (900, 240), (1040, 310), (1130, 215), (1200, 260)], "#9CC9CB", "#8BBCC1")
    range_([(0, 390), (90, 320), (230, 385), (400, 290), (560, 390), (720, 330), (850, 392), (1010, 300), (1200, 385)], "#6FAFA8", "#5F9F9B")
    for x, y, w in [(120, 372, 260), (640, 355, 330), (980, 392, 260), (420, 398, 240)]:
        a.rect(x, y, w, 15, "#F3FAEF", 8, .75)
        a.rect(x+40, y+13, w*.6, 12, "#F3FAEF", 6, .75)

    cols = ["#F0C443", "#D9C24A", "#A9C250", "#86B34D", "#EACB55", "#BFC64F"]

    def hill(cx, base, w, h, n, seed, off):
        """Đồi bậc thang: các mặt ruộng lồng nhau, mỗi bậc có bờ đất phía dưới."""
        r = __import__("random").Random(seed)
        ph = [r.uniform(0, 6.3) for _ in range(3)]
        for i in range(n):
            t = i/n
            y = base-h*t
            rx = w/2*(1-t)**.82
            ry = rx*.36
            pts = []
            for k in range(20):
                q = k*math.tau/20
                m = 1+.07*math.sin(3*q+ph[0]+t*1.3)+.05*math.sin(5*q+ph[1]+t)+.03*math.sin(7*q+ph[2])
                pts.append((cx+off*t+rx*m*math.cos(q), y+ry*m*math.sin(q)))
            th = 15*(1-t*.45)
            a.blob([(x, y+th) for x, y in pts], "#5E7E37")
            a.blob([(x, y+th*.55) for x, y in pts], "#7D9A45")
            c = cols[(i*5+seed) % len(cols)]
            a.blob(pts, "#F6E7A0")
            a.blob([(cx+off*t+(x-cx-off*t)*.982, y0-1.5) for x, y0 in pts], c)
            # hàng lúa trên phần ruộng nhìn thấy
            for k in range(20):
                q = math.pi*(k+.5)/20
                m = 1+.07*math.sin(3*q+ph[0]+t*1.3)+.05*math.sin(5*q+ph[1]+t)
                for rr in (.955, .915):
                    x, yy = cx+off*t+rx*m*rr*math.cos(q), y+ry*m*rr*math.sin(q)
                    s = 5.5*(1-t*.5)
                    a.path(f"M{x-s:.1f} {yy-s:.1f}L{x:.1f} {yy:.1f}L{x+s:.1f} {yy-s:.1f}", "none", "#6E8F3C" if i % 2 else "#A98A2A", 1.6, .7)

    def tree(x, y, s, c="#3F8455", d="#2C6546"):
        a.rect(x-3*s, y-22*s, 6*s, 24*s, "#6B4A2E")
        a.blob([(x-24*s, y-26*s), (x-21*s, y-48*s), (x-3*s, y-66*s), (x+19*s, y-50*s), (x+25*s, y-27*s), (x, y-16*s)], c)
        a.blob([(x+2*s, y-60*s), (x+19*s, y-50*s), (x+25*s, y-27*s), (x+3*s, y-17*s), (x+10*s, y-36*s)], d)

    def house(x, y, s):
        with a.at(x, y, s):
            a.el(5, 3, 78, 9, fill="#4F6E33", op=.6)
            for q in (-52, -20, 14, 48):
                a.rect(q, -28, 6, 30, "#5C3A24")
            a.rect(-60, -66, 120, 40, "#B87B45")
            a.rect(20, -66, 40, 40, "#9A6236")
            for q in range(-52, 58, 12):
                a.line([(q, -64), (q, -28)], "#8A5530", 1.6)
            a.rect(-14, -58, 20, 32, "#4B2D1C")
            a.rect(-46, -56, 18, 16, "#4B2D1C")
            a.rect(-66, -30, 132, 6, "#6B4327")
            a.path("M-84 -58Q-58 -76 -44 -122H44Q58 -76 84 -58Q0 -48 -84 -58Z", "#A98650")
            a.path("M16 -122H44Q58 -76 84 -58Q56 -54 34 -53Q28 -90 16 -122Z", "#8A6A3C")
            for q in range(-5, 6):
                a.line([(q*7.5, -118), (q*14, -58)], "#8F6F40", 1.6)
            a.rect(-48, -127, 96, 8, "#6B4F2C", 4)
            a.line([(-30, 2), (-12, -28)], "#5C3A24", 4)
            a.line([(-20, 2), (-2, -28)], "#5C3A24", 4)
    a.path("M0 424Q300 398 600 424T1200 410V900H0Z", "#6E9A4B")
    for i in range(26):
        x = 20+i*47
        tree(x, 446+a.r.uniform(-8, 12), a.r.uniform(.55, .85), "#5A9A66", "#48875A")
    hill(930, 640, 800, 215, 9, 3, 40)
    house(985, 443, .82)
    for x, y, s in ((905, 452, .75), (1075, 455, .85), (1108, 470, .7)):
        tree(x, y, s)
    hill(230, 730, 880, 300, 11, 8, -10)
    house(214, 452, .95)
    for x, y, s in ((108, 470, .9), (318, 462, 1), (345, 478, .75)):
        tree(x, y, s)
    hill(760, 960, 1250, 260, 8, 14, 60)
    for x, y, s in ((800, 742, 1.1), (850, 752, .9), (775, 752, .8)):
        tree(x, y, s)
    # hai người gặt đội nón
    for x, y, s, k in ((560, 832, .62, 1), (470, 845, .62, -1)):
        with a.at(x, y, s, sx=s*k):
            a.el(0, 2, 40, 7, fill="#6E8F3C", op=.6)
            a.path("M-14 0L-10 -46H12L16 0H5L1 -30L-4 0Z", "#2B3550")
            a.path("M-14 -40Q-18 -86 8 -92Q30 -88 22 -40Z", "#B0413A" if k > 0 else "#39598C")
            a.line([(14, -78), (36, -62), (54, -66)], "#F0C39B", 8)
            a.path("M54 -66Q78 -96 86 -60Q74 -78 54 -62Z", "#C9D3D8")
            a.el(12, -100, 12, 13, fill="#F0C39B")
            with a.at(13, -104, .36, 8):
                non_la(a)
    return a


def lanterns():
    a = Art(bg="#1F2350", seed=9)
    for i, c in enumerate(["#262A5E", "#33306C", "#4A3877", "#6B437C", "#934F78", "#BC6170"]):
        y = 90+i*78
        a.path(f"M0 {y}Q300 {y+24} 600 {y}T1200 {y}V900H0Z", c)
    for _ in range(50):
        a.el(a.r.uniform(0, 1200), a.r.uniform(0, 300), a.r.uniform(1, 2.4), fill="#FCE9BE", op=.8)

    def house(x, w, h, wall, shade, balcony):
        y0 = 740
        t = y0-h
        a.rect(x, t, w, h, wall)
        a.rect(x+w-16, t, 16, h, shade)
        a.rect(x, t, w, 22, shade)
        # mái ngói âm dương
        a.path(f"M{x-20} {t+6}Q{x+4} {t-24} {x+22} {t-74}H{x+w-22}Q{x+w-4} {t-24} {x+w+20} {t+6}Z", "#7A3B33")
        n = int(w/17)
        for i in range(n+1):
            u = i/n
            a.line([(x+24+(w-48)*u, t-72), (x+8+(w-16)*u, t-26), (x-14+(w+28)*u, t+5)], "#5C2A2B" if i % 2 else "#9A5140", 4)
        a.rect(x+14, t-82, w-28, 11, "#5C2A2B", 5)
        a.rect(x-22, t+2, w+44, 8, "#4B2225", 4)
        k = 2 if w < 210 else 3
        for i in range(k):
            q = x+w*(i+.5)/k
            a.path(f"M{q-23} {t+118}V{t+58}Q{q} {t+34} {q+23} {t+58}V{t+118}Z", "#FFD773")
            a.rect(q-1.5, t+46, 3, 72, "#7A4A30")
            a.rect(q-23, t+82, 46, 3, "#7A4A30")
            for sgn in (-1, 1):
                a.rect(q+sgn*33-9, t+52, 18, 68, "#2F6B63", 2)
                for j in range(6):
                    a.rect(q+sgn*33-6, t+58+j*10, 12, 3, "#4C8F80")
        yb = t+138
        if balcony:
            a.rect(x-6, yb, w+12, 9, "#5C3527", 2)
            for i in range(int(w/12)):
                a.rect(x+3+i*12, yb-26, 3.5, 26, "#5C3527")
            a.rect(x-6, yb-30, w+12, 6, "#7A4A30", 3)
        else:
            a.rect(x, yb, w, 9, shade)
        # hiên tầng trệt
        a.path(f"M{x-10} {yb+42}L{x+8} {yb+12}H{x+w-8}L{x+w+10} {yb+42}Z", "#7A3B33")
        for i in range(n+1):
            u = i/n
            a.line([(x+10+(w-20)*u, yb+14), (x-6+(w+12)*u, yb+40)], "#5C2A2B" if i % 2 else "#9A5140", 3.4)
        dh = y0-yb-52
        a.rect(x+18, yb+52, w-36, dh, "#4B2A25")
        a.rect(x+26, yb+58, w-52, dh-6, "#FFC55C")
        m = 4
        for i in range(m+1):
            a.rect(x+24+(w-52)*i/m, yb+56, 5, dh-4, "#5C3527")
        a.rect(x+24, yb+56+dh*.36, w-48, 5, "#5C3527")
        for i in range(3):
            q = x+w*(i+.5)/3
            with a.at(q, yb+42, .3):
                lantern(a, "round", [RED, GOLD, "#E8743B"][i], [REDD, GOLDD, "#B9502A"][i], [REDL, GOLDL, "#F79B5C"][i])
    house(-30, 235, 330, "#E3A33C", "#BC7E2C", True)
    house(212, 190, 290, "#EDB650", "#C68A34", False)
    house(410, 262, 350, "#D9923A", "#B2702A", True)
    house(680, 200, 300, "#EBAF48", "#C4842F", False)
    house(888, 230, 338, "#E09C3C", "#B8782B", True)
    house(1124, 190, 300, "#EDB650", "#C68A34", False)
    a.rect(0, 740, 1200, 22, "#6B4B4C")
    for i in range(31):
        a.rect(i*40, 742, 36, 9, "#8A6460", 2)
    a.rect(0, 762, 1200, 138, "#2A2450")
    for i in range(110):
        x, y = a.r.uniform(-20, 1190), a.r.uniform(772, 892)
        w = a.r.uniform(24, 100)
        a.rect(x, y, w, a.r.uniform(3, 6), a.r.choice(["#F2B136", "#E8743B", "#BC6170", "#4A3877", "#FFD773", "#3A2F63", "#4A3877"]), 3, .75)
    for x, y, s in ((210, 838, 1), (560, 858, 1.25), (905, 834, 1), (1080, 872, 1.2), (390, 812, .75), (735, 806, .75)):
        with a.at(x, y, s):
            a.el(0, 12, 36, 6, fill="#FFD773", op=.45)
            for r in (-66, -33, 33, 66, 0):
                with a.at(0, 8, rot=r):
                    petal(a, 28, 17, "#F08CA6" if r else "#FBC3CE")
            a.path("M0 -26Q9 -14 0 -6Q-9 -14 0 -26Z", "#FFF3B0")
    ks = [("onion", RED, REDD, REDL), ("round", GOLD, GOLDD, GOLDL), ("drop", "#2F9C95", "#1F6F74", "#5CC2B4"), ("flat", "#E8743B", "#B9502A", "#F79B5C"), ("tube", "#D65A81", "#A23A64", "#F08CA6"), ("round", RED, REDD, REDL), ("onion", "#7A56A8", "#573A82", "#A07FCB"), ("drop", GOLD, GOLDD, GOLDL)]
    for row, (y0, sag, n, s, sh) in enumerate([(20, 90, 9, .85, 3), (-20, 60, 6, 1.45, 0)]):
        def wire(x):
            return y0+sag*4*(x/1200)*(1-x/1200)
        a.line([(x, wire(x)) for x in range(0, 1201, 100)], "#7F6CA0", 3.5)
        for i in range(n):
            x = 1200*(i+.5)/n
            kk = ks[(i+sh) % len(ks)]
            with a.at(x, wire(x), s, a.r.uniform(-3, 3)):
                lantern(a, *kk)
    return a

def banhmi():
    a = Art(bg="#E9573F", seed=3)
    for i in range(24):
        q0, q1 = i*15, i*15+7.5
        a.poly([(600, 440), polar(600, 440, 900, q0), polar(600, 440, 900, q1)], "#EE6A4C")
    a.el(600, 450, 385, fill="#F8B84E")
    a.el(600, 450, 352, fill="#FBC968")
    with a.at(608, 520, 1.12, -11, name="banh-mi"):
        a.path("M-384 44C-392 126 -282 172 -102 176H138C308 172 408 122 400 40Z", "#C4702E", op=.45)
        # vỏ dưới
        a.path("M-392 14C-400 96 -290 142 -110 146H130C300 142 400 92 392 10Z", "#C87B31")
        a.path("M-380 72C-340 122 -240 142 -110 146H130C262 142 352 114 380 66C300 106 200 116 60 118H-90C-230 116 -320 106 -380 72Z", "#A65C22")
        a.path("M-391 14Q-380 -14 -340 -14H340Q380 -14 391 10Q0 78 -391 14Z", "#FBE6B8")
        # xà lách
        def ruffle(y, n, amp, c, x0=-372, x1=372, drop=44, bow=20):
            top, bot = [], []
            for i in range(n+1):
                t = i/n
                x = x0+(x1-x0)*t
                b = bow*math.sin(math.pi*t)
                bot.append((x, y+b+drop*math.sin(math.pi*min(1, max(0, t*.9+.05)))**.4+(amp if i % 2 else -amp)*a.r.uniform(.6, 1.15)))
                top.append((x, y+b-30))
            a.path(smooth(bot, False)+"L"+poly(top[::-1], False)[1:]+"Z", c)
            return bot
        ruffle(10, 34, 9, "#3F8B45", drop=52)
        b = ruffle(0, 30, 9, "#6CB34F", drop=46)
        for x, y in b[2:-2:2]:
            a.line([(x, y-34), (x+3, y-12)], "#A5D66E", 3)
        # chả lụa, thịt nguội
        for i in range(9):
            x = -300+i*75
            y = 16*math.sin(math.pi*(x+372)/744)
            c = [("#F4B5A6", "#E08F82", "#FBD3C6"), ("#F7DEC2", "#E2BC96", "#FDF0DF"), ("#B9443C", "#8F2D2B", "#D9695A")][i % 3]
            with a.at(x, y+2, rot=a.r.uniform(-6, 6)):
                a.blob([(-62, -12), (-44, 22), (0, 36), (46, 22), (62, -12), (0, -26)], c[1])
                a.blob([(-62, -16), (-44, 14), (0, 27), (46, 14), (62, -16), (0, -30)], c[0])
                a.line([(-42, 4), (-4, 15), (36, 6)], c[2], 4)
                if i % 3 == 2:
                    for u, v in ((-24, 0), (4, 6), (26, -3), (-8, -8)):
                        a.el(u, v, 4, 3, fill="#F4B5A6")
        # dưa chuột
        for i in range(7):
            x = -262+i*86
            y = -12+15*math.sin(math.pi*(x+372)/744)
            with a.at(x, y, rot=a.r.uniform(-16, 16)):
                a.el(0, 3, 41, 27, fill="#2F6F3C")
                a.el(0, 0, 41, 27, fill="#4E9A51")
                a.el(0, 0, 36, 22, fill="#DDEFB0")
                a.el(0, 0, 21, 12, fill="#C3E08C")
                for k in range(6):
                    u, v = polar(0, 0, 1, k*60+15)
                    a.el(u*14, v*7.5, 3.4, 2.2, fill="#F3F8DA")
        # cà rốt, củ cải
        for i in range(84):
            x = a.r.uniform(-335, 335)
            y = -34+15*math.sin(math.pi*(x+372)/744)+a.r.uniform(-8, 14)
            q = a.r.uniform(-24, 24)
            c = ["#F08A2C", "#FFF3DC", "#F6A548", "#E2741C"][i % 4]
            a.line([(x-25, y+q*.5), (x, y-7), (x+25, y-q*.5)], c, 6)
        for x, r, s in [(-300, 150, 1.0), (-196, 194, 1.1), (-92, 166, 1.1), (22, 200, 1.1), (128, 168, 1.1), (226, 198, 1.05), (312, 170, .95)]:
            with a.at(x, -30+12*math.sin(math.pi*(x+372)/744), s, r):
                cilantro(a, 1, "#57A84F", "#2C6B45")
        for x, r in [(-245, 10), (-40, -16), (78, 12), (275, -10)]:
            with a.at(x, -20+15*math.sin(math.pi*(x+372)/744), rot=r):
                chili_ring(a, 17)
        # vỏ trên
        a.o.append('<g transform="translate(0 -24)">')
        a.path("M-396 -34C-404 -150 -262 -214 -40 -216C230 -218 404 -150 396 -38Q396 -22 372 -26Q0 16 -372 -22Q-396 -20 -396 -34Z", "#D98E3C")
        a.path("M-396 -34Q-396 -20 -372 -22Q0 16 372 -26Q396 -22 396 -38C396 -52 394 -64 388 -74C330 -32 180 -30 0 -28C-180 -28 -330 -38 -390 -72C-396 -58 -397 -46 -396 -34Z", "#B8692A")
        a.path("M-346 -110C-290 -172 -170 -198 -40 -200C70 -200 160 -190 230 -168C130 -180 40 -182 -40 -180C-160 -178 -260 -156 -346 -110Z", "#EDB365")
        for x, r in [(-226, -4), (-78, 0), (74, 2), (222, 6)]:
            with a.at(x, -128+abs(x)*.05, rot=r):
                a.path("M-66 34C-34 -4 16 -40 62 -52C54 -10 8 30 -66 34Z", "#A65C22")
                a.path("M-62 30C-32 -2 14 -34 56 -46C44 -10 4 22 -62 30Z", "#FBE6B8")
                a.path("M-48 26C-20 4 18 -16 48 -34C36 -8 0 16 -48 26Z", "#F3CF8E")
        for i in range(34):
            x, y = a.r.uniform(-330, 330), a.r.uniform(-168, -62)
            if (x/370)**2+((y+60)/140)**2 < .85:
                a.el(x, y, a.r.uniform(1.6, 3), fill="#F3CF8E")
        a.o.append('</g>')
    for x, y, r, s in [(250, 178, 25, 1.25), (930, 770, -24, 1.25)]:
        with a.at(x+5, y+9, s, r):
            a.path("M0 -8C27 -16 63 -10 90 10C58 8 27 12 0 8Z", "#D9862E", op=.45)
        with a.at(x, y, s, r):
            chili(a)
    for x, y, s, r in [(395, 176, 2, -20), (800, 770, 2, 25)]:
        with a.at(x, y, s, r):
            cilantro(a)
    for x, y in ((322, 712), (404, 752)):
        a.el(x+4, y+8, 40, fill="#D9862E", op=.45)
        with a.at(x, y, rot=y):
            lime_half(a, 40)
    return a


def tet():
    a = Art(bg="#B8282C", seed=6)
    a.el(600, 420, 400, fill="#C6352F")
    a.el(600, 420, 318, fill="#D4463A")
    for i in range(24):
        with a.at(*polar(600, 420, 359, i*15), .8, i*15):
            blossom(a, 13, "#E8743B", "#C6352F", "#F2A04E")
    a.rect(0, 700, 1200, 200, "#7E1A20")
    a.rect(0, 700, 1200, 14, "#A82428")
    a.path("M130 740H1070L1150 868H50Z", "#5E1118", op=.6)
    a.path("M140 728H1060L1130 846H70Z", "#F2B136")
    a.path("M158 740H1042L1100 834H100Z", "#FFF3DC")
    # bình hoa đào
    def twig(pts, w):
        a.line(pts, "#4B2A25", w)
        a.line([(x-w*.18, y-1) for x, y in pts], "#7A4A3A", w*.3)
    main = [(318, 520), (300, 430), (330, 340), (296, 250), (330, 150), (318, 70)]
    B = [([(306, 440), (240, 390), (190, 320), (126, 290)], 9), ([(328, 345), (400, 290), (440, 210), (510, 170)], 9),
         ([(298, 255), (230, 200), (200, 120), (150, 70)], 8), ([(326, 165), (390, 110), (420, 50)], 6), ([(200, 335), (150, 370), (90, 370)], 5),
         ([(420, 255), (480, 270), (540, 250)], 5), ([(215, 160), (140, 160), (100, 130)], 5), ([(312, 470), (370, 420), (430, 400)], 6)]
    for p, w in B:
        twig(p, w)
    twig(main, 15)
    spots = []
    for p, w in B+[(main[2:], 1)]:
        for u, v in zip(p, p[1:]):
            for t in (.35, .85):
                spots.append((u[0]+(v[0]-u[0])*t+a.r.uniform(-14, 14), u[1]+(v[1]-u[1])*t+a.r.uniform(-14, 14)))
    for i, (x, y) in enumerate(spots):
        if i % 4 == 3:
            with a.at(x, y, 1.1, a.r.uniform(-60, 60)):
                bud(a)
            with a.at(x+6, y+4, .5, a.r.uniform(-60, 60)):
                leaf(a, 60, 12, GRNL, GRN, False)
        else:
            with a.at(x, y, rot=a.r.uniform(0, 72)):
                blossom(a, a.r.uniform(19, 29))
    a.el(318, 768, 92, 14, fill="#C9A25E", op=.7)
    vase = "M284 508C288 560 226 590 226 668C226 730 262 770 280 772H356C374 770 410 730 410 668C410 590 348 560 352 508Z"
    a.path(vase, "#F7F5EC")
    a.path("M326 508H352C348 560 410 590 410 668C410 730 374 770 356 772H318C366 742 378 706 372 664C364 606 322 570 326 508Z", "#CFD9DD")
    a.el(318, 508, 40, 9, fill="#2D5FA3")
    a.el(318, 507, 32, 6, fill="#1B3560")
    a.line([(272, 566), (318, 576), (364, 566)], "#2D5FA3", 5)
    a.line([(246, 734), (318, 748), (390, 734)], "#2D5FA3", 5)
    with a.at(312, 694, .62):
        for r in (-70, -36, 36, 70, 0):
            with a.at(rot=r):
                petal(a, 88, 46, "#2D5FA3")
                with a.at(y=-10):
                    petal(a, 60, 24, "#7FA6D6" if r else "#F7F5EC")
    for k in (-1, 1):
        a.line([(312+k*14, 700), (312+k*42, 712), (312+k*66, 700), (312+k*58, 684)], "#2D5FA3", 4)
    # chậu quất
    kx = 905
    a.el(kx, 770, 112, 15, fill="#C9A25E", op=.7)
    a.rect(kx-7, 520, 14, 110, "#6B4A2E")
    a.blob([(kx-150, 575), (kx-128, 450), (kx-92, 340), (kx-46, 240), (kx, 180), (kx+46, 240), (kx+92, 340), (kx+128, 450), (kx+150, 575), (kx, 606)], "#2C6B45")
    fr = []
    for i in range(270):
        t = a.r.random()**.7
        y = 196+390*t
        w = 26+128*t
        x = kx+a.r.uniform(-w, w)
        with a.at(x, y, rot=a.r.uniform(0, 360)):
            leaf(a, 38, 11, ["#4E9A51", "#3C8455", "#6DB267"][i % 3], ["#2C6B45", "#2C6B45", "#4E9A51"][i % 3], False)
    for i in range(300):
        t = a.r.random()**.7
        y = 220+360*t
        x = kx+a.r.uniform(-1, 1)*(12+122*t)
        if len(fr) < 36 and all((x-u)**2+(y-v)**2 > 36**2 for u, v in fr):
            fr.append((x, y))
    for x, y in fr:
        a.el(x, y, 15, 14, fill="#D9731A")
        a.el(x-1.5, y-1.5, 13, 12, fill="#F6962A")
        a.el(x-5, y-5, 4.5, 3.5, fill="#FFD08A")
        a.line([(x+2, y-13), (x+4, y-18)], "#2C6B45", 3)
    a.path(f"M{kx-92} 626H{kx+92}L{kx+70} 758Q{kx+66} 772 {kx+50} 772H{kx-50}Q{kx-66} 772 {kx-70} 758Z", "#2F8F8A")
    a.path(f"M{kx+28} 626H{kx+92}L{kx+70} 758Q{kx+66} 772 {kx+50} 772H{kx+18}Z", "#1F6F74")
    a.rect(kx-102, 610, 204, 26, "#3FA69E", 8)
    a.rect(kx+28, 610, 74, 26, "#2A807E", 8)
    a.path(f"M{kx-84} 672Q{kx} 694 {kx+84} 672L{kx+81} 692Q{kx} 714 {kx-81} 692Z", RED)
    for k in (-1, 1):
        a.path(f"M{kx} 696Q{kx+k*52} 658 {kx+k*50} 698Q{kx+k*40} 722 {kx} 696Z", REDL if k < 0 else RED)
        a.path(f"M{kx} 696L{kx+k*30} 750L{kx+k*8} 740Z", RED if k < 0 else REDD)
    a.el(kx, 697, 10, fill=REDD)
    # bánh chưng, lì xì, bao trà
    for x, y, r in ((528, 696, -16), (612, 676, 1), (696, 696, 17)):
        with a.at(x, y-60, 1.0, r):
            envelope(a)
    a.el(622, 800, 196, 32, fill="#C9A25E", op=.7)
    with a.at(544, 730, 1.02):
        banh_chung(a)
    with a.at(694, 742, .9):
        banh_chung(a)
    for x, y, s, r in ((455, 806, .8, 10), (770, 822, .9, 40), (802, 796, .6, 0), (250, 812, .75, 30), (1010, 806, .8, 12)):
        with a.at(x, y, s, r):
            blossom(a, 24)
    for i in range(16):
        x, y = a.r.uniform(30, 1170), a.r.uniform(60, 660)
        if 520 < x < 740 or x < 80 or x > 1080:
            with a.at(x, y, 1, a.r.uniform(0, 360)):
                a.path("M0 0C-10 -8 -8 -20 0 -22C8 -20 10 -8 0 0Z", PINK)
    return a


def bicycle():
    a = Art(bg="#F0B84A", seed=12)
    a.rect(0, 0, 1200, 720, "#F2BE55")
    for _ in range(16):
        x, y, w = a.r.uniform(0, 1150), a.r.uniform(20, 560), a.r.uniform(40, 120)
        a.blob([(x, y), (x+w*.4, y-12), (x+w, y+4), (x+w*.7, y+20), (x+w*.2, y+16)], "#EDB246" if a.r.random() < .5 else "#F7CB6E")
    a.path("M0 600Q200 588 420 604T820 598T1200 606V720H0Z", "#D99A3A")
    a.path("M0 640Q200 630 420 644T820 640T1200 646V720H0Z", "#C58531")

    def window(x, y, w, h):
        a.rect(x-w/2-14, y-14, w+28, h+28, "#FBE3A6", 4)
        a.rect(x-w/2-22, y+h+10, w+44, 16, "#FFF3DC", 3)
        a.rect(x-w/2-22, y+h+20, w+44, 7, "#D99A3A", 3)
        a.rect(x-w/2, y, w, h, "#3B2A2A")
        for k in (0, 1):
            u = x-w/2+k*w/2
            a.rect(u+2, y+3, w/2-4, h-6, "#2F8076", 2)
            a.rect(u+12, y+14, w/2-24, h-28, "#1F5F5B")
            for j in range(int((h-34)/15)):
                a.rect(u+12, y+17+j*15, w/2-24, 9, "#46A093", 2)
            a.rect(u+2, y+h*.5-6, w/2-4, 12, "#2F8076")
    window(245, 90, 210, 330)
    window(955, 90, 210, 330)
    a.rect(0, 0, 1200, 34, "#D99A3A")
    a.rect(0, 34, 1200, 8, "#C58531")
    # hoa giấy rủ
    for i in range(170):
        t = a.r.random()
        x = 600+(a.r.random()+a.r.random()-1)*330
        y = a.r.random()**1.5*(180-abs(x-600)*.38)+4
        with a.at(x, y, rot=a.r.uniform(0, 360)):
            if t < .42:
                leaf(a, 32, 11, GRN, GRND, False)
            else:
                c = a.r.choice([("#E0457B", "#B92E62"), ("#F0709A", "#D0447A"), ("#C93A72", "#A02858")])
                for r in (0, 120, 240):
                    with a.at(rot=r):
                        petal(a, 20, 17, c[0])
                        a.line([(0, 0), (0, -13)], c[1], 1.4)
                a.el(0, 0, 2.6, fill="#FFF3DC")
    a.rect(0, 700, 1200, 200, "#9A8C8C")
    a.rect(0, 700, 1200, 26, "#C9BDB6")
    a.rect(0, 722, 1200, 8, "#7C6F73")
    for r in range(4):
        y = 740+r*42
        for i in range(-1, 11):
            a.rect(i*124+(62 if r % 2 else 0), y, 118, 37, ["#A79A98", "#9F9190", "#ADA19E"][(i*7+r*3) % 3], 5)
    a.el(610, 836, 400, 20, fill="#5F5459", op=.45)
    # xe đạp
    W1, W2, R = (380, 690), (850, 690), 138
    FR, FRD = "#2F6F8F", "#1F4F6C"

    def wheel(cx, cy):
        for i in range(18):
            a.line([polar(cx, cy, 12, i*20), polar(cx, cy, R-8, i*20+(9 if i % 2 else -9))], "#E9E3DC", 2)
        a.el(cx, cy, R, fill="none", stroke="#2B2A3A", sw=13)
        a.el(cx, cy, R-10, fill="none", stroke="#C9D3D8", sw=5)
        a.el(cx, cy, 13, fill="#7F8C95")
        a.el(cx, cy, 6, fill="#E9E3DC")
    wheel(*W1)
    wheel(*W2)
    bb, seat, head, headb = (590, 700), (536, 480), (766, 462), (780, 506)
    a.path(f"M{W1[0]} {W1[1]-8}L{bb[0]} {bb[1]-22}M{W1[0]} {W1[1]+9}L{bb[0]} {bb[1]+22}", "none", "#4A4550", 4)
    a.line([W1, bb], FRD, 11)
    a.line([W1, (546, 520)], FR, 9)
    a.line([bb, seat], FR, 13)
    a.line([bb, headb], FR, 13)
    a.line([(549, 530), (770, 478)], FR, 13)
    a.line([(545, 526), (768, 473)], "#5FA0BE", 3.5)
    a.line([(762, 440), (782, 512)], FRD, 17)
    a.line([(782, 512), (802, 590), W2], FR, 11)
    a.path(f"M{W1[0]-R-16} {W1[1]-30}A{R+18} {R+18} 0 0 1 {W1[0]+R-30} {W1[1]-112}", "none", FR, 9)
    a.path(f"M{W2[0]-R+20} {W2[1]-104}A{R+18} {R+18} 0 0 1 {W2[0]+R+6} {W2[1]-62}", "none", FR, 9)
    a.el(*bb, 25, fill="none", stroke="#C9D3D8", sw=7)
    a.el(*bb, 8, fill="#7F8C95")
    a.line([(bb[0]-26, bb[1]-46), (bb[0]+28, bb[1]+48)], "#7F8C95", 9)
    a.rect(bb[0]-54, bb[1]-58, 46, 12, "#2B2A3A", 4)
    a.rect(bb[0]+10, bb[1]+44, 46, 12, "#2B2A3A", 4)
    a.line([seat, (530, 452)], "#C9D3D8", 9)
    a.path("M474 440Q484 426 520 430Q566 432 592 444Q596 454 578 454L548 458Q528 470 496 466Q472 462 474 440Z", "#6B3A22")
    a.path("M482 438Q492 431 520 434Q556 436 580 444Q540 442 482 438Z", "#A9683C")
    a.path("M764 446L756 404Q752 388 732 390L690 398", "none", "#C9D3D8", 9)
    a.line([(706, 395), (680, 400)], "#6B3A22", 15)
    a.el(790, 474, 15, fill="#C9D3D8")
    a.el(794, 474, 10, fill="#FFF3B0")
    # giá và sọt hoa sau
    a.rect(262, 526, 262, 10, "#4A4550", 4)
    a.line([(300, 534), W1], "#4A4550", 6)
    a.line([(470, 534), W1], "#4A4550", 6)

    def flowers(cx, cy, w, h, n, stems=True):
        pts = []
        for i in range(int(n*1.6)):
            q = a.r.uniform(180, 360)
            m = a.r.random()**.5
            x, y = cx+w*m*math.cos(math.radians(q)), cy+h*m*math.sin(math.radians(q))
            with a.at(x, y, rot=math.degrees(math.atan2(y-cy-60, x-cx))):
                leaf(a, a.r.uniform(40, 62), 12, a.r.choice([GRN, "#3C8455", GRNL]), GRND, False)
        for i in range(1500):
            q, m = a.r.uniform(180, 360), a.r.random()**.5
            x, y = cx+w*m*math.cos(math.radians(q)), cy+h*m*math.sin(math.radians(q))
            if len(pts) < n and all((x-u)**2+(y-v)**2 > 33**2 for u, v in pts):
                pts.append((x, y))
        for x, y in sorted(pts, key=lambda p: p[1]):
            k = int((x-cx+w)/(2*w)*4.99)
            with a.at(x, y, rot=a.r.uniform(0, 90)):
                r = a.r.uniform(20, 26)
                if k in (0, 3):   # cúc
                    for i in range(12):
                        with a.at(rot=i*30):
                            petal(a, r, r*.46, "#FFFFFF" if k else "#FFD23F")
                    a.el(0, 0, r*.36, fill="#F2B136" if k else "#CF8420")
                    a.el(-1, -1, r*.2, fill="#FFD773" if k else "#E8A030")
                elif k in (1, 4):  # hồng
                    c = [("#C22A44", "#E0506A", "#8F1A32")] if k == 1 else [("#F4A9BC", "#FBD0DA", "#D9748F")]
                    c = c[0]
                    a.el(0, 0, r, fill=c[0])
                    for i in range(5):
                        u, v = polar(0, 0, r*.5, i*72)
                        a.el(u, v, r*.52, fill=c[1] if i % 2 else c[0], stroke=c[2], sw=1)
                    a.el(0, 0, r*.5, fill=c[1])
                    a.path(smooth([(r*.4, 0), (0, r*.38), (-r*.34, 0), (0, -r*.24), (r*.18, 0), (0, r*.1)], False), "none", c[2], 2.4)
                else:   # cúc tím
                    for i in range(14):
                        with a.at(rot=i*25.7):
                            petal(a, r, r*.36, "#A07FCB" if i % 2 else "#7A56A8")
                    a.el(0, 0, r*.26, fill="#FFD773")
    flowers(392, 446, 178, 170, 62)
    with a.at(392, 440):
        basket(a, 260, 92)
    flowers(872, 424, 104, 118, 24)
    with a.at(872, 420):
        basket(a, 150, 104)
    a.line([(782, 500), (812, 508)], "#4A4550", 7)
    with a.at(566, 424, .82, -7):
        non_la(a)
    return a


def lotus_pond():
    a = Art(bg="#CBE7D6", seed=8)
    a.rect(0, 0, 1200, 360, "#D9EEDD")
    a.el(600, 250, 165, fill="#FFF3CF")
    a.el(600, 250, 122, fill="#FFE39B")
    a.path("M0 250Q120 160 260 230T520 220T800 235T1010 170T1200 240V400H0Z", "#A9D3C2")
    a.path("M0 300Q160 230 330 292T660 280T940 292T1200 262V400H0Z", "#86BDA9")
    for i, c in enumerate(["#7CC0B4", "#64AEA7", "#4E9B9A", "#3D888C", "#30757D"]):
        y = [335, 380, 450, 550, 690][i]
        a.path(f"M0 {y}Q150 {y-9} 300 {y}T600 {y}T900 {y}T1200 {y}V900H0Z", c)
    for i in range(13):
        w = 190-i*9+a.r.uniform(-30, 30)
        a.rect(600-w/2+a.r.uniform(-20, 20), 346+i*15, w, 5, "#FFF0C0", 3, .8)
    a.rect(0, 322, 1200, 18, "#5E9F85")
    for i in range(60):
        x = i*21+a.r.uniform(-8, 8)
        a.el(x, 330, a.r.uniform(16, 30), a.r.uniform(8, 17), fill=["#5E9F85", "#4F9077", "#6FAE8F"][i % 3])
    pads = []
    for i in range(70):
        t = a.r.random()**1.1
        y = 372+500*t
        pads.append((y, a.r.uniform(-30, 1230), 26+88*t))
    pads.sort()
    kept = []
    for y, x, r in pads:
        if 330 < x < 880 and 380 < y < 700 or any(((x-u)/(r+q))**2+((y-v)/((r+q)*.36))**2 < .8 for v, u, q in kept):
            continue
        kept.append((y, x, r))
        t = (y-372)/500
        with a.at(x, y):
            a.el(r*.06, r*.12, r*1.05, r*.34, fill="#255F68", op=.45)
            c = [("#5CA676", "#3F8A62", "#8CC48F"), ("#4B9A6B", "#2E7452", "#79B884"), ("#6FB377", "#4B9A6B", "#A2D29A")][int(x) % 3]
            lotus_leaf(a, r, r*.32, *c)
    # thuyền nan
    with a.at(600, 560, 1.18, name="sampan"):
        for i in range(6):
            a.rect(-190+i*22+a.r.uniform(-10, 10), 38+i*11, 380-i*48, 6, "#255F68", 3, .6)
        a.path("M-262 -34Q-206 26 -128 36H128Q206 26 262 -34Q150 2 0 2T-262 -34Z", "#8A5530")
        a.path("M-236 -8Q-196 28 -128 36H128Q196 28 236 -8Q160 20 0 20T-236 -8Z", "#6B3E22")
        a.path("M-262 -34Q-150 2 0 2T262 -34Q150 -16 0 -16T-262 -34Z", "#4B2A1A")
        a.line([(-262, -34), (-140, -6), (0, 2), (140, -6), (262, -34)], "#C98A4B", 6)
        for x, r, s in ((-126, -16, .62), (-90, 6, .7), (-40, -8, .72), (4, 12, .66), (-64, -24, .6)):
            with a.at(x, -20, s, r):
                a.line([(0, 0), (0, -52)], "#3F8A62", 8)
                with a.at(0, -50, 1):
                    lotus(a) if abs(r) > 7 else lotus_bud(a, 1.1)
        for x, r in ((-150, -28), (36, 26)):
            with a.at(x, -34, rot=r):
                lotus_leaf(a, 48, 19)
        with a.at(136, -26, .74, -5):
            non_la(a)
        a.line([(-262, -34), (-140, -6), (0, 2), (140, -6), (262, -34)], "#C98A4B", 6)
        a.path("M-262 -34Q-206 26 -128 36H128Q206 26 262 -34Q150 8 0 8T-262 -34Z", "#8A5530")
        a.path("M-236 -8Q-196 28 -128 36H128Q196 28 236 -8Q160 24 0 24T-236 -8Z", "#6B3E22")
        a.line([(182, -92), (214, 6), (246, 92)], "#C98A4B", 7)
        a.path("M236 66L256 64L272 120Q262 134 250 126Z", "#A9683C")
    # sen tiền cảnh
    def stem(x, y, x2, y2):
        a.line([(x, y), ((x+x2)/2+10, (y+y2)/2), (x2, y2)], "#2E7452", 9)
        a.line([(x-2, y), ((x+x2)/2+8, (y+y2)/2), (x2-2, y2)], "#5CA676", 3)
    for x, y, x2, y2, rx, ry, rot in [(70, 640, 40, 910, 130, 52, -8), (330, 742, 320, 910, 108, 38, 6), (1130, 610, 1170, 910, 128, 50, 9), (890, 752, 900, 910, 112, 38, -6), (610, 838, 600, 910, 128, 36, 3)]:
        stem(x, y, x2, y2)
        with a.at(x, y, rot=rot):
            lotus_leaf(a, rx, ry)
    for x, y, x2, y2, s in [(205, 640, 215, 910, 1.5), (1005, 625, 1010, 910, 1.6), (460, 800, 470, 910, 1.15), (770, 812, 765, 910, 1.1)]:
        stem(x, y, x2, y2)
        with a.at(x, y):
            lotus(a, s)
    for x, y, x2, y2, s, r in [(110, 520, 150, 910, 1.05, -5), (1100, 500, 1075, 910, 1.1, 6), (300, 590, 285, 910, .85, 6)]:
        stem(x, y, x2, y2)
        with a.at(x, y, rot=r):
            lotus_bud(a, s)
    # đài sen
    for x, y, x2, y2 in [(905, 560, 930, 910)]:
        stem(x, y, x2, y2)
        a.path(f"M{x-40} {y-34}Q{x-24} {y+10} {x} {y+14}Q{x+24} {y+10} {x+40} {y-34}Z", "#5CA676")
        a.path(f"M{x+8} {y-30}Q{x+12} {y+6} {x} {y+14}Q{x+24} {y+10} {x+40} {y-34}Z", "#3F8A62")
        a.el(x, y-35, 41, 13, fill="#A2D29A")
        for u, v in ((-24, -36), (-8, -41), (10, -40), (25, -35), (-13, -30), (6, -29)):
            a.el(x+u, y+v, 5, 3.4, fill="#3F8A62")
    # chuồn chuồn
    with a.at(330, 470, 1, -22):
        for k in (-1, 1):
            for u, r in ((0, 14), (12, -10)):
                with a.at(u, 0, rot=k*(90+r)):
                    a.path("M0 0C14 -11 48 -10 56 0C48 9 14 7 0 0Z", "#FFFFFF", op=.75)
        a.line([(-10, 0), (62, 0)], RED, 6)
        a.el(4, 0, 13, 7, fill=REDD)
        a.el(-13, 0, 8, fill=RED)
    return a


def wave_pattern():
    """Họa tiết liền mạch 1200x1200: sen, lá, nón, đèn lồng."""
    a = Art(1200, 1200, "#F8EBD2", seed=10)
    placed = []

    def wrap(x, y, reach, fn, s=1, rot=0):
        for ox in (-1200, 0, 1200):
            for oy in (-1200, 0, 1200):
                if -reach < x+ox < 1200+reach and -reach < y+oy < 1200+reach:
                    with a.at(x+ox, y+oy, s, rot):
                        fn()
        placed.append((x, y, reach))

    def spray(c, d, n=4):
        def go():
            a.line([(0, 60), (4, 0), (0, -62)], d, 4)
            for i in range(n):
                for k in (-1, 1):
                    with a.at(2, 44-i*28, rot=-90+k*52):
                        leaf(a, 46-i*4, 11, c, d, False)
            with a.at(0, -58, rot=-90):
                leaf(a, 36, 10, c, d, False)
        return go

    def big_lotus():
        with a.at(0, 34):
            lotus(a, 1.25)

    def drum():
        for r, c in ((74, "#C98A4B"), (68, "#F8EBD2"), (62, "#C98A4B"), (46, "#F8EBD2"), (42, "#C98A4B")):
            a.el(0, 0, r, fill=c)
        for i in range(24):
            a.el(*polar(0, 0, 54, i*15), 3.6, fill="#F8EBD2")
        for i in range(12):
            with a.at(rot=i*30):
                a.path("M-6 -12L0 -38L6 -12Z", "#F8EBD2")
        a.el(0, 0, 11, fill="#F8EBD2")
    hang = lambda c: (lambda: lantern(a, *c, s=1, glow=False))  # noqa: E731
    grid = [
        (150, 160, big_lotus, 0, .82), (450, 160, lambda: _c(a, 0, 34, non_la, 1), -8, .8), (750, 160, big_lotus, 0, .82), (1050, 160, drum, 0, 1.12),
        (300, 390, hang(("round", RED, REDD, REDL)), 0, 1), (600, 460, drum, 0, 1.12), (900, 390, hang(("onion", "#2F8F8A", "#1F6F74", "#5CC2B4")), 0, .95), (0, 460, lambda: _c(a, 0, 34, non_la, 1), 8, .8),
        (150, 760, drum, 0, 1.12), (450, 760, big_lotus, 0, .82), (750, 760, lambda: _c(a, 0, 34, non_la, 1), -8, .8), (1050, 760, big_lotus, 0, .82),
        (300, 990, hang(("onion", "#2F8F8A", "#1F6F74", "#5CC2B4")), 0, .95), (600, 1060, lambda: _c(a, 0, 34, non_la, 1), 8, .8), (900, 990, hang(("round", RED, REDD, REDL)), 0, 1), (0, 1060, drum, 0, 1.12)]
    for x, y, fn, r, s in grid:
        wrap(x, y, 190, fn, s, r)
    for i in range(4):
        for j in range(4):
            x, y = 300*i+(0 if j % 2 == 0 else 150), 300*j+160
            c = ("#4E9A51", "#2C6B45") if (i+j) % 2 else ("#2F8F8A", "#1F6F74")
            wrap(x, y, 120, spray(*c), .92, 24 if (i+j) % 2 else -24)
    for i in range(8):
        for j in range(4):
            x, y = 150*i+75, 300*j+310-(0 if (i+j) % 2 else 0)
            wrap(x % 1200, y % 1200, 40, (lambda: blossom(a, 20)) if (i+j) % 2 else (lambda: blossom(a, 20, GOLD, GOLDD, GOLDL)), .95, 20*i)
    for i in range(8):
        for j in range(4):
            wrap(150*i, (300*j+10) % 1200, 20, lambda: a.el(0, 0, 6, fill="#E8743B"))
    return a


def _c(a, x, y, fn, s):
    with a.at(x, y):
        fn(a, s)


def icons():
    """Bộ 12 biểu tượng, mỗi biểu tượng là một nhóm có tên."""
    a = Art(bg="#FFF6E6", seed=1)
    cell = 262
    bgs = ["#CFE8DF", "#FBD9A5", "#F9CFC4", "#D5DFF2"]

    def bowl():
        for i, k in ((0, -1), (1, 1)):
            a.line([(18+i*20, -30), (62+i*16, -92)], "#8A3B24" if i else "#6A2A1A", 7)
        a.el(0, -18, 78, 20, fill="#D5DEDF")
        a.el(0, -18, 70, 15, fill="#D68C38")
        for i in range(5):
            a.line([(-52+i*9, -18+i*1.5), (-20+i*9, -27+i*2), (14+i*8, -16+i*1.5)], "#FFF3DC", 5)
        a.blob([(-30, -22), (-6, -32), (18, -25), (8, -14), (-18, -13)], "#A5694C")
        for x, y in ((30, -20), (44, -15), (-46, -14), (22, -10)):
            with a.at(x, y):
                onion_ring(a, 6)
        a.path("M-78 -18C-76 34 -46 58 -28 62H28C46 58 76 34 78 -18Q0 14 -78 -18Z", "#FBFAF4")
        a.path("M34 -4Q60 -8 78 -18C76 34 46 58 28 62H4Q40 40 34 -4Z", "#D5DEDF")
        a.path("M-74 10Q0 38 74 10L70 24Q0 50 -70 24Z", "#2D5FA3")
        a.rect(-32, 58, 64, 12, "#2D5FA3", 4)

    def mi():
        with a.at(0, 8, .235, -16):
            a.rect(-366, -90, 732, 110, "#FBE6B8")
            a.path("M-385 40C-380 130 -240 160 0 160S380 130 385 40Z", "#B8692A")
            a.path("M-372 10Q-330 70 -290 30T-200 60T-110 60T-20 76T80 60T170 66T260 46T372 10V-40H-372Z", "#6CB34F")
            a.path("M-350 -10Q0 60 350 -10V-60H-350Z", "#E08F82")
            for i in range(9):
                a.line([(-300+i*70, -26), (-260+i*70, 16)], ["#F08A2C", "#FFF3DC", "#D8392F"][i % 3], 22)
            a.path("M-396 -34C-404 -170 -262 -234 -40 -236C230 -238 404 -170 396 -38Q396 -22 372 -26Q0 16 -372 -22Q-396 -20 -396 -34Z", "#D98E3C")
            for x in (-210, -20, 170):
                with a.at(x, -130):
                    a.path("M-66 40C-34 -4 16 -46 72 -60C54 -10 8 36 -66 40Z", "#FBE6B8")

    def phin():
        a.path("M-44 16L-36 78Q-34 86 -26 86H26Q34 86 36 78L44 16Z", "#FFFFFF", op=.85)
        a.path("M-38 44L-33 74Q-32 80 -26 80H26Q32 80 33 74L38 44Z", "#4A2415")
        a.path("M-34.500 66L-33 74Q-32 80 -26 80H26Q32 80 33 74L34.500 66Z", "#F9E6BF")
        a.el(0, 14, 70, 8, fill="#7F8C95")
        a.el(0, 11, 70, 8, fill="#C9D3D8")
        a.path("M-44 -44L-38 10Q0 18 38 10L44 -44Z", "#C9D3D8")
        a.path("M14 -44V15Q30 13 38 10L44 -44Z", "#93A1AA")
        a.path("M43 -30C72 -36 72 4 40 0", "none", "#7F8C95", 7)
        a.path("M-50 -46Q-40 -66 0 -66Q40 -66 50 -46Q0 -34 -50 -46Z", "#DCE4E8")
        a.path("M14 -65Q42 -62 50 -46Q36 -41 18 -40Z", "#A9B6BD")
        a.rect(-4, -76, 8, 12, "#7F8C95")
        a.el(0, -78, 9, 7, fill="#C9D3D8")

    def boat():
        a.line([(-4, 40), (-4, -84)], "#4B2A20", 5)
        a.path("M-34 26Q-44 -30 -8 -78Q46 -50 52 26Z", "#C4512F")
        a.path("M6 26Q14 -30 -8 -78Q46 -50 52 26Z", "#A23E27")
        for l, r, y in ((-38, 50, 4), (-37, 42, -20), (-30, 28, -46)):
            a.line([(l, y+3), (r, y-5)], "#6B2A1C", 3)
        a.path("M-84 30C-50 46 40 46 84 22L70 62Q66 70 58 70H-54Q-64 70 -70 58Z", "#7A4128")
        a.path("M-74 52Q0 60 74 48L70 62Q66 70 58 70H-54Q-64 70 -70 58Z", "#5C2D1D")
        for y, w in ((78, 74), (87, 48)):
            a.rect(-w, y, w*2, 5, "#4A9EA1", 2)

    def dragonfruit():
        a.el(0, 6, 60, 66, fill="#D9386F")
        a.path("M14 -58A60 66 0 0 1 10 71A74 74 0 0 0 14 -58Z", "#B22558")
        for r in (-34, -12, 12, 34):
            with a.at(0, -48, rot=r):
                petal(a, 42, 17, "#7DBB4C")
        for x, y, r in ((-46, -10, -44), (46, -8, 44), (-50, 30, -60), (50, 32, 60), (-16, -14, -12), (18, 0, 14), (-20, 28, -14), (12, 42, 10)):
            with a.at(x, y, rot=r):
                petal(a, 32, 17, "#7DBB4C")
                with a.at(0, 1):
                    petal(a, 20, 12, "#EE6A97")

    def lot():
        with a.at(0, 52):
            for k in (-1, 1):
                with a.at(k*34, 14, rot=0):
                    lotus_leaf(a, 46, 13)
            lotus(a, 1.05)

    def coconut():
        a.path("M20 -50L52 -96L66 -92L34 -44Z", "#F2B136")
        a.blob([(-64, 4), (-50, -40), (0, -52), (50, -40), (64, 4), (40, 58), (0, 72), (-40, 58)], "#6DB24C")
        a.blob([(14, -46), (50, -40), (64, 4), (40, 58), (0, 72), (30, 40), (36, -6)], "#4B8C3C")
        a.el(0, -38, 44, 15, fill="#C9E17E")
        a.el(0, -38, 36, 11, fill="#FFFDF0")
        a.el(0, -36, 26, 7, fill="#CFE5E2")
        a.line([(18, -36), (54, -94)], "#D8392F", 8)
        a.line([(-46, 0), (-40, 34), (-24, 54)], "#A5D66E", 6)

    def drum():
        a.path("M-66 -34Q-46 10 -54 58Q0 78 54 58Q46 10 66 -34Z", "#5F8F7E")
        a.path("M18 -20Q14 20 20 68Q42 65 54 58Q46 10 66 -34Z", "#33594F")
        for y, w in ((8, 53), (22, 51), (44, 52)):
            a.line([(-w, y), (0, y+13), (w, y)], "#B9D8C6", 3.5)
        a.el(0, -36, 72, 27, fill="#33594F")
        a.el(0, -40, 72, 27, fill="#8DB9A5")
        a.el(0, -40, 58, 21, fill="none", stroke="#33594F", sw=3)
        a.el(0, -40, 42, 15, fill="none", stroke="#33594F", sw=3)
        star = [(polar(0, 0, 32 if i % 2 == 0 else 13, i*22.5)) for i in range(16)]
        a.poly([(x, -40+y*.37) for x, y in star], "#33594F")

    items = [("conical-hat", lambda: _c(a, 0, 34, non_la, .78)), ("pho-bowl", bowl), ("silk-lantern", lambda: _c(a, 0, -92, lambda q, s: lantern(q, "round", s=s), 1.0)), ("junk-boat", boat),
             ("phin-coffee", phin), ("lotus", lot), ("banh-mi", mi), ("bronze-drum", drum),
             ("banh-chung", lambda: _c(a, 0, -14, banh_chung, .82)), ("dragon-fruit", dragonfruit), ("lucky-envelopes", lambda: [_e(a, -24, -13, False), _e(a, 18, 8)]), ("coconut", coconut)]
    for i, (name, fn) in enumerate(items):
        x, y = 600+(i % 4-1.5)*cell, 450+(i//4-1)*cell
        with a.at(x, y, 1.02, name=name):
            a.el(0, 0, 112, fill=bgs[(i+i//4) % 4])
            fn()
    return a


def _e(a, x, r, flower=True):
    with a.at(x, 0, .85, r):
        envelope(a, flower=flower)


ALL = {"pho": pho, "coffee": coffee, "halong": halong, "terraces": terraces, "lanterns": lanterns,
       "banhmi": banhmi, "tet": tet, "bicycle": bicycle, "lotus-pond": lotus_pond, "pattern": wave_pattern, "icons": icons}
