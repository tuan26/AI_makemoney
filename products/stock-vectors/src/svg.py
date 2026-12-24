"""Bộ công cụ vẽ SVG nhỏ, chỉ dùng thư viện chuẩn. Tọa độ thiết kế nhân SCALE khi xuất."""
import math
import random

SCALE = 4


def f(x):
    return f"{x:.1f}".rstrip("0").rstrip(".")


def smooth(pts, closed=True, k=1 / 6):
    """Đường cong Catmull-Rom đi qua các điểm, đổi sang Bezier để ít điểm neo."""
    n = len(pts)

    def at(i):
        return pts[i % n] if closed else pts[max(0, min(n - 1, i))]
    d = f"M{f(pts[0][0])} {f(pts[0][1])}"
    for i in range(n if closed else n - 1):
        a, b, c, e = at(i - 1), at(i), at(i + 1), at(i + 2)
        d += "C" + " ".join(f(v) for v in (
            b[0] + (c[0] - a[0]) * k, b[1] + (c[1] - a[1]) * k,
            c[0] - (e[0] - b[0]) * k, c[1] - (e[1] - b[1]) * k, c[0], c[1]))
    return d + ("Z" if closed else "")


def poly(pts, closed=True):
    return "M" + "L".join(f"{f(x)} {f(y)}" for x, y in pts) + ("Z" if closed else "")


def polar(cx, cy, r, deg):
    a = math.radians(deg)
    return cx + r * math.cos(a), cy + r * math.sin(a)


class Art:
    def __init__(self, w=1200, h=900, bg="#fff", seed=1):
        self.w, self.h, self.o, self.n = w, h, [], 0
        self.r = random.Random(seed)
        self.rect(0, 0, w, h, bg)

    def path(self, d, fill="none", stroke=None, sw=0, op=None):
        s = f'<path d="{d}" fill="{fill}"'
        if stroke:
            s += f' stroke="{stroke}" stroke-width="{f(sw)}" stroke-linecap="round" stroke-linejoin="round"'
        if op is not None:
            s += f' opacity="{op}"'
        self.o.append(s + "/>")

    def line(self, pts, stroke, sw, op=None, curve=True):
        self.path(smooth(pts, False) if curve and len(pts) > 2 else poly(pts, False), "none", stroke, sw, op)

    def blob(self, pts, fill, op=None):
        self.path(smooth(pts), fill, op=op)

    def poly(self, pts, fill, op=None):
        self.path(poly(pts), fill, op=op)

    def el(self, cx, cy, rx, ry=None, fill="#000", op=None, stroke=None, sw=0):
        ry = rx if ry is None else ry
        s = f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}" fill="{fill}"'
        if stroke:
            s += f' stroke="{stroke}" stroke-width="{f(sw)}"'
        self.o.append(s + (f' opacity="{op}"' if op is not None else "") + "/>")

    def rect(self, x, y, w, h, fill, rx=0, op=None):
        self.o.append(f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" fill="{fill}"'
                      + (f' rx="{f(rx)}"' if rx else "") + (f' opacity="{op}"' if op is not None else "") + "/>")

    def at(self, x=0, y=0, s=1, rot=0, sx=None, name=None):
        return _Group(self, f'transform="translate({f(x)} {f(y)}) rotate({f(rot)}) scale({(s if sx is None else sx):.3f} {s:.3f})"', name)

    def clip(self, d, name=None):
        self.n += 1
        self.o.append(f'<clipPath id="c{self.n}"><path d="{d}"/></clipPath>')
        return _Group(self, f'clip-path="url(#c{self.n})"', name)

    def svg(self):
        w, h = self.w * SCALE, self.h * SCALE
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
                f'<clipPath id="artboard"><rect width="{w}" height="{h}"/></clipPath>'
                f'<g clip-path="url(#artboard)"><g transform="scale({SCALE})">\n' + "\n".join(self.o) + "\n</g></g></svg>\n")


class _Group:
    def __init__(self, art, attr, name):
        self.a, self.attr = art, attr + (f' id="{name}"' if name else "")

    def __enter__(self):
        self.a.o.append(f"<g {self.attr}>")

    def __exit__(self, *_):
        self.a.o.append("</g>")
