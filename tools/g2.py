"""G2-continuous superellipse rounded-rectangle path generator.

Usage: python3 tools/g2.py WIDTH HEIGHT RADIUS [EXPONENT]

A corner is two mirrored cubic Bezier halves meeting on the 45-degree diagonal:
- the first two control points lie on the edge, so curvature at the edge join is
  zero and matches the straight edge (G2);
- the first handle is solved so curvature at the diagonal equals the superellipse
  curvature; mirror symmetry gives a matching second half (G2 everywhere).
EXPONENT defaults to 4.0, the superellipse of CSS `corner-shape: squircle`.
"""
import math
import sys

DEFAULT_EXPONENT = 4.0


def superellipse_kappa_diag(r, n):
    """Curvature of |x|^n + |y|^n = r^n at the 45-degree point."""
    return (n - 1.0) * (2.0 ** (1.0 / n - 0.5)) / r


def corner_tr(w, h, r, n):
    """Return the two cubic segments of the top-right corner (clockwise)."""
    s = r * (2.0 ** (-1.0 / n))
    cx, cy = w - r, r
    a = (cx, cy - r)                     # tangent point on the top edge
    m = (cx + s, cy - s)                 # 45-degree diagonal point
    t1 = (1.0 / math.sqrt(2.0), 1.0 / math.sqrt(2.0))
    h1 = (m[1] - a[1]) / t1[1]
    p2 = (m[0] - h1 * t1[0], m[1] - h1 * t1[1])
    target = superellipse_kappa_diag(r, n)
    h0 = (2.0 * s - r) - target * 3.0 * math.sqrt(2.0) * h1 * h1 / 2.0
    if h0 <= 0:
        raise ValueError("unsupported radius/exponent combination")
    c1 = (a, (a[0] + h0, a[1]), p2, m)

    def diag(p):
        dx, dy = p[0] - cx, p[1] - cy
        return (cx - dy, cy - dx)

    c2 = (m, diag(p2), diag((a[0] + h0, a[1])), diag(a))
    return c1, c2


def _rev(seg):
    return (seg[3], seg[2], seg[1], seg[0])


def _map(seg, fn):
    return tuple(fn(p) for p in seg)


def rounded_g2_segments(w, h, r, n=DEFAULT_EXPONENT):
    """Return clockwise corner segments: tl, tr, br, bl (two cubics each)."""
    r = min(r, w / 2.0, h / 2.0)
    c1, c2 = corner_tr(w, h, r, n)
    tr = [c1, c2]
    tl = [_rev(_map(s, lambda p: (w - p[0], p[1]))) for s in reversed(tr)]
    br = [_rev(_map(s, lambda p: (p[0], h - p[1]))) for s in reversed(tr)]
    bl = [_map(s, lambda p: (w - p[0], h - p[1])) for s in tr]
    return {"tl": tl, "tr": tr, "br": br, "bl": bl}


def _f(x):
    s = f"{x:.3f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def _pt(p):
    return f"{_f(p[0])} {_f(p[1])}"


def rounded_g2_path(w, h, r, n=DEFAULT_EXPONENT):
    """Return an SVG path `d` for a G2 rounded rectangle."""
    m = rounded_g2_segments(w, h, r, n)
    tl, tr, br, bl = m["tl"], m["tr"], m["br"], m["bl"]
    out = [f"M {_pt((min(r, w / 2.0, h / 2.0), 0.0))}"]
    out.append("L " + _pt(tr[0][0]))
    for s in tr:
        out.append("C " + " ".join(_pt(p) for p in s[1:]))
    out.append("L " + _pt(br[0][0]))
    for s in br:
        out.append("C " + " ".join(_pt(p) for p in s[1:]))
    out.append("L " + _pt(bl[0][0]))
    for s in bl:
        out.append("C " + " ".join(_pt(p) for p in s[1:]))
    out.append("L " + _pt(tl[0][0]))
    for s in tl:
        out.append("C " + " ".join(_pt(p) for p in s[1:]))
    out.append("Z")
    return " ".join(out)


def curvature_at(seg, t):
    """Signed curvature of a cubic Bezier at parameter t."""
    p0, p1, p2, p3 = seg
    mt = 1 - t
    d1 = (
        3 * mt * mt * (p1[0] - p0[0]) + 6 * mt * t * (p2[0] - p1[0]) + 3 * t * t * (p3[0] - p2[0]),
        3 * mt * mt * (p1[1] - p0[1]) + 6 * mt * t * (p2[1] - p1[1]) + 3 * t * t * (p3[1] - p2[1]),
    )
    d2 = (
        6 * mt * (p2[0] - 2 * p1[0] + p0[0]) + 6 * t * (p3[0] - 2 * p2[0] + p1[0]),
        6 * mt * (p2[1] - 2 * p1[1] + p0[1]) + 6 * t * (p3[1] - 2 * p2[1] + p1[1]),
    )
    speed = math.hypot(*d1)
    return (d1[0] * d2[1] - d1[1] * d2[0]) / (speed ** 3) if speed > 1e-12 else 0.0


def _selftest():
    w, h, r, n = 267, 56, 12, DEFAULT_EXPONENT
    target = superellipse_kappa_diag(r, n)
    m = rounded_g2_segments(w, h, r, n)
    for segs in m.values():
        for seg in segs:
            k0, k1 = curvature_at(seg, 0.0), curvature_at(seg, 1.0)
            assert abs(abs(k0) - 0.0) < 1e-9 or abs(abs(k0) - target) < 1e-9, (k0, target)
            assert abs(abs(k1) - 0.0) < 1e-9 or abs(abs(k1) - target) < 1e-9, (k1, target)
    print(f"ok: edge curvature 0, diagonal curvature {target:.6f} (n={n})")


if __name__ == "__main__":
    if len(sys.argv) == 2 and sys.argv[1] == "--selftest":
        _selftest()
    elif len(sys.argv) in (4, 5):
        w, h, r = (float(x) for x in sys.argv[1:4])
        n = float(sys.argv[4]) if len(sys.argv) == 5 else DEFAULT_EXPONENT
        print(rounded_g2_path(w, h, r, n))
    else:
        print(__doc__.strip(), file=sys.stderr)
        sys.exit(1)
