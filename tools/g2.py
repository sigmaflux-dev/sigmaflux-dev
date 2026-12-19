"""G2-continuous superellipse rounded rectangle path generator.

A corner is two mirrored cubic Bezier halves meeting on the 45-degree diagonal:
- at the edge join the first two control points lie on the edge, giving zero curvature
  that matches the straight edge;
- the first handle length is solved so curvature at the diagonal equals the superellipse
  curvature target; mirror symmetry matches tangent and curvature at the diagonal.
"""
import math

def superellipse_kappa_diag(r, n):
    return (n - 1.0) * (2.0 ** (1.0 / n - 0.5)) / r

def corner_tr(w, h, r, n):
    s = r * (2.0 ** (-1.0 / n))
    Cx, Cy = w - r, r
    A = (Cx, Cy - r)
    M = (Cx + s, Cy - s)
    T1 = (1.0 / math.sqrt(2.0), 1.0 / math.sqrt(2.0))
    h1 = (M[1] - A[1]) / T1[1]
    P2 = (M[0] - h1 * T1[0], M[1] - h1 * T1[1])
    target = superellipse_kappa_diag(r, n)
    h0 = (2.0 * s - r) - target * 3.0 * math.sqrt(2.0) * h1 * h1 / 2.0
    if h0 <= 0:
        raise ValueError("unsupported radius/exponent combination")
    P1 = (A[0] + h0, A[1])
    C1 = (A, P1, P2, M)
    def diag(p):
        dx, dy = p[0] - Cx, p[1] - Cy
        return (Cx - dy, Cy - dx)
    C2 = (M, diag(P2), diag(P1), diag(A))
    return C1, C2

def rev(seg): return (seg[3], seg[2], seg[1], seg[0])
def mx(p, w): return (w - p[0], p[1])
def my(p, h): return (p[0], h - p[1])
def mxy(p, w, h): return (w - p[0], h - p[1])
def mapseg(seg, f): return tuple(f(p) for p in seg)

def rounded_g2_segments(w, h, r, n):
    r = min(r, w / 2.0, h / 2.0)
    c1, c2 = corner_tr(w, h, r, n)
    tr = [c1, c2]
    tl = [rev(mapseg(s, lambda p: mx(p, w))) for s in reversed(tr)]
    br = [rev(mapseg(s, lambda p: my(p, h))) for s in reversed(tr)]
    bl = [mapseg(s, lambda p: mxy(p, w, h)) for s in tr]
    return {'tl': tl, 'tr': tr, 'br': br, 'bl': bl}

def f(x):
    s = f"{x:.3f}".rstrip('0').rstrip('.')
    return '0' if s in ('-0', '') else s

def pt(p): return f"{f(p[0])} {f(p[1])}"

def rounded_g2_path(w, h, r, n):
    m = rounded_g2_segments(w, h, r, n)
    tl, tr, br, bl = m['tl'], m['tr'], m['br'], m['bl']
    out = [f"M {pt((r, 0.0))}"]
    out.append("L " + pt(tr[0][0]))
    for s in tr: out.append("C " + " ".join(pt(p) for p in s[1:]))
    out.append("L " + pt(br[0][0]))
    for s in br: out.append("C " + " ".join(pt(p) for p in s[1:]))
    out.append("L " + pt(bl[0][0]))
    for s in bl: out.append("C " + " ".join(pt(p) for p in s[1:]))
    out.append("L " + pt(tl[0][0]))
    for s in tl: out.append("C " + " ".join(pt(p) for p in s[1:]))
    out.append("Z")
    return " ".join(out)

def curvature_at(seg, t):
    P0, P1, P2, P3 = seg
    mt = 1 - t
    d1 = (
        3*mt*mt*(P1[0]-P0[0]) + 6*mt*t*(P2[0]-P1[0]) + 3*t*t*(P3[0]-P2[0]),
        3*mt*mt*(P1[1]-P0[1]) + 6*mt*t*(P2[1]-P1[1]) + 3*t*t*(P3[1]-P2[1]),
    )
    d2 = (
        6*mt*(P2[0]-2*P1[0]+P0[0]) + 6*t*(P3[0]-2*P2[0]+P1[0]),
        6*mt*(P2[1]-2*P1[1]+P0[1]) + 6*t*(P3[1]-2*P2[1]+P1[1]),
    )
    cross = d1[0]*d2[1] - d1[1]*d2[0]
    sp = math.hypot(*d1)
    return cross / (sp**3) if sp > 1e-12 else 0.0

if __name__ == '__main__':
    W, H, R, N = 252, 48, 13, 3.6
    m = rounded_g2_segments(W, H, R, N)
    target = superellipse_kappa_diag(R, N)
    checks = []
    for name, segs in m.items():
        prev = None
        for seg in segs:
            k0, k1 = curvature_at(seg, 0.0), curvature_at(seg, 1.0)
            checks.append((name, round(k0, 6), round(k1, 6)))
    print("target diagonal kappa:", round(target, 6))
    print(*checks, sep="\n")
    print(rounded_g2_path(W, H, R, N))
