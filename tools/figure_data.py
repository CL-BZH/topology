#!/usr/bin/env python3
"""Data of the figures of the book that are read quantitatively.

Each generator below recomputes the numbers that a figure of
book/chapters/*.tex prints (coordinates of points and curves, values in
captions, positions of computed points).  Run

    python3 tools/figure_data.py            # check every figure
    python3 tools/figure_data.py LABEL      # print the data of one figure

The check extracts every number with at least three decimals from the
figure environment with the given label and verifies that it agrees, to
the printed precision, with a number produced by the generator.  Drawing
constants (sizes, label offsets) are listed in the generator as such.  A
figure without any such number is an error, unless its generator is marked
assert_only: it then checks a property of the figure by an assertion.
"""
import glob, math, os, re, sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CH = os.path.join(ROOT, 'book', 'chapters')
GEN = {}
ASSERT_ONLY = set()     # figures with no number of three decimals to compare


def fig(label, assert_only=False):
    def deco(f):
        GEN[label] = f
        if assert_only:
            ASSERT_ONLY.add(label)
        return f
    return deco


# ----------------------------------------------------------------- Part I
@fig('metric-spaces:fig:exp-metric')
def _():
    e = math.exp
    return [e(-2), e(-1), e(1), e(2), e(2) - e(1), e(-1) - e(-2)]


@fig('distance:fig:isolated')
def _():
    # label positions: midpoints of the gaps (1/3,1/2) and (1/4,1/3);
    # 0.005 is the tip of an arrow (drawing constant)
    return [(1 / 2 + 1 / 3) / 2, (1 / 3 + 1 / 4) / 2, 0.005]


@fig('open-closed:fig:sup-ball')
def _():
    f = lambda x: 0.5 + 0.3 * math.sin(2 * math.pi * x) + 0.25 * x
    return [f(0.92), f(0.92) + 0.25]


@fig('convergence:fig:convergence')
def _():
    # x_n = 1.2 n^{-0.7} (cos 1.1n, sin 1.1n), n = 1..30
    out = []
    for n in range(1, 31):
        r = 1.2 * n ** -0.7
        out += [r * math.cos(1.1 * n), r * math.sin(1.1 * n)]
    return out


@fig('convergence:fig:limsup')
def _():
    x = lambda n: (-1) ** n * (1 + 1 / n)
    out = [x(n) for n in range(1, 21)]
    out += [max(x(k) for k in range(m, 200)) for m in range(1, 21)]
    out += [min(x(k) for k in range(m, 200)) for m in range(1, 22)]
    return out


@fig('boundedness:fig:hausdorff')
def _():
    return [k / 4 for k in range(5)] + [3 / 8]


@fig('boundedness:fig:net')
def _():
    # centres (2j-1)/8 of the 1/8-cubes, squares of half-width 0.15, dot 0.012
    c = [(2 * j - 1) / 8 for j in range(1, 5)]
    left = c + [t - 0.15 for t in c] + [t + 0.15 for t in c] + [0.012]
    # right panel: the points 2(j-1)eps (eps = 0.15), a ball of radius eps
    # about y = (0.42, 0.5), dot 0.014
    p = [2 * (j - 1) * 0.15 for j in range(1, 5)]
    right = p + [0.42 - 0.15, 0.42 + 0.15, 0.5 - 0.15, 0.5 + 0.15, 0.42, 0.5, 0.014]
    return left + right


@fig('boundedness:fig:tents')
def _():
    # end points 1/(n+1), 1/n and midpoints of the tents g_1, ..., g_4
    e = [1 / n for n in range(1, 6)]
    # 0.012: half-length of the tick at height 1 (drawing constant)
    return e + [(e[i] + e[i + 1]) / 2 for i in range(4)] + [0.012, -0.012]


@fig('continuity:fig:xy')
def _():
    out = [0.0, 1.9, -0.02]  # drawing constants: position of the label 0
    for m in (0, 0.25, 0.5, 1, 2, -0.5, -1, -2):
        th = math.atan(m)
        for R in (1.9, 2.0):
            out += [R * math.cos(th), R * math.sin(th), -R * math.cos(th), -R * math.sin(th)]
        out.append(m / (1 + m * m))
    return out


@fig('continuity:fig:urysohn')
def _():
    dA = lambda x: max(-2 - x, 0, x + 1)
    dB = lambda x: max(1 - x, 0, x - 3)
    xs = [-4 + 0.025 * k for k in range(321)]
    return xs + [dA(x) / (dA(x) + dB(x)) for x in xs]


@fig('uniform-continuity:fig:cobweb')
def _():
    x, out = 0.2, [0.2, 0.0]
    for _ in range(12):
        y = math.cos(x)
        out += [x, y]
        x = y
    out.append(0.7390851332)
    return out


@fig('completeness:fig:ramps')
def _():
    return [0.5 + 1 / n for n in (4, 8, 32)]


@fig('completeness:fig:mtest')
def _():
    xs = [2 * math.pi * k / 240 for k in range(241)]
    out = list(xs) + [math.pi, 2 * math.pi]
    for N in (1, 2, 3, 20):
        out += [sum(math.sin(k * x) / k ** 2 for k in range(1, N + 1)) for x in xs]
    return out


@fig('fixed-points-baire:fig:staircases')
def _():
    # iterates from 0 of x/2 + 1 (left) and of sqrt(x^2 + 1) (right)
    out = [0.0]
    for f, n in ((lambda x: x / 2 + 1, 7), (lambda x: math.sqrt(x * x + 1), 11)):
        x = 0.0
        for _ in range(n):
            x = f(x)
            out.append(x)
    return out


@fig('fixed-points-baire:fig:linear')
def _():
    # iterates of x -> Bx + c and corners of the squares of radius |x_k - x*|
    x, out = np.zeros(2), []
    for _ in range(4):
        e = np.max(np.abs(x - 1))
        out += [*x, 1 - e, 1 + e]
        x = np.array([-x[1] / 2 + 3 / 2, -x[0] / 4 + 5 / 4])
    # 0.022, 0.018, 0.0033, 0.0027: radii of the dots (drawing constants)
    return out + [0.022, 0.018, 0.0033, 0.0027]


@fig('fixed-points-baire:fig:newton')
def _():
    f = lambda x: x * x - 2
    x0 = 2.5
    x1 = x0 - f(x0) / (2 * x0)
    x2 = x1 - f(x1) / (2 * x1)
    x3 = x2 - f(x2) / (2 * x2)
    return [math.sqrt(2), x1, f(x1), 2 * x1, x2, x2, x3]


@fig('fixed-points-baire:fig:cantor-iterates')
def _():
    # end points of the intervals of H^j([0,1]) and points of H^j({0}),
    # j = 0, ..., 4, in units of 5.6 cm
    a, out = [0.0, 1.0], []
    p = [0.0]
    for _ in range(5):
        out += [5.6 * t for t in a + p]
        a = [t / 3 for t in a] + [(t + 2) / 3 for t in a]
        p = [t / 3 for t in p] + [(t + 2) / 3 for t in p]
    return out


@fig('fixed-points-baire:fig:sierpinski')
def _():
    s, h = 2.6, 2.6 * math.sqrt(3) / 2
    tri = [((0, 0), (s, 0), (s / 2, h))]
    out = []
    for j, shift in zip(range(6), (0, 3.2, 6.4, None, None, 9.6)):
        if shift is not None:
            for t in tri:
                for (a, b) in t:
                    out += [a + shift, b]
        new = []
        for t in tri:
            for c in t:
                new.append(tuple(((a + c[0]) / 2, (b + c[1]) / 2) for (a, b) in t))
        tri = new
    return out


@fig('fixed-points-baire:fig:nowhere-dense')
def _():
    # the interval (1/6, 1/5) misses {1/n} and lies in (0, 1/4); 0.665 is the
    # end of the line of the left panel (slope 0.35), whose distance to the
    # centre (-0.35, 0.62) of the small disc exceeds the radius 0.42;
    # 0.0016 and 0.028 are the half-axes of the dots (drawing constants)
    assert not any(1 / 6 < 1 / n < 1 / 5 for n in range(1, 100))
    assert abs(0.35 * -0.35 - 0.62) / math.hypot(0.35, 1) > 0.42
    assert math.hypot(0.35, 0.62) + 0.42 < 1.3
    return [1 / 6, 1.9 * 0.35, -1.9 * 0.35, 0.0016, 0.028]


@fig('fixed-points-baire:fig:cones', assert_only=True)
def _():
    # left: the graph stays in the cone of slope 2 at x = 1/2; right: the
    # sawtooth of slopes 6 and -6 leaves the cone at x = 0.42 on both sides
    t = np.linspace(0, 1, 2001)
    f = 0.5 + 0.2 * np.sin(2 * np.pi * t)
    assert np.all(np.abs(f - 0.5) <= 2 * np.abs(t - 0.5) + 1e-12)
    g = lambda u: 0.35 + 6 * np.abs(u - 0.1 * np.round(10 * u))
    assert abs(g(0.42) - 0.47) < 1e-12
    for h in (0.03, -0.02):
        assert abs(abs(g(0.42 + h) - 0.47) - 6 * abs(h)) < 1e-12
    return [0.5, 0.42, 0.47]


@fig('fixed-points-baire:fig:sawtooth')
def _():
    f = lambda x: 0.45 + 0.35 * np.sin(2 * np.pi * x) * np.exp(-x) + 0.25 * x
    eps, L = 0.3, 6.0
    knots = np.arange(5) / 4
    t = np.arange(41) * eps / (2 * L)
    s = L * np.abs(t - eps / L * np.round(t * L / eps))
    g = np.interp(t, knots, f(knots)) + s
    return list(knots) + list(f(knots)) + list(t) + list(g)


# ----------------------------------------------------------------- Part II
@fig('metric-compactness:fig:lebesgue', assert_only=True)
def _():
    # discs (centre, radius) and the radius r of the figure; r is a Lebesgue
    # number: every point of [0,4] x [0,2.5] is at distance at least r from
    # the outside of one of the discs that contain it (grid of step 1/200,
    # a function that is 1-Lipschitz, so the margin 0.01 suffices)
    D = [(0.55, 0.6, 1.25), (2, 1.85, 1.25), (3.35, 0.65, 1.25),
         (0.6, 1.95, 1.2), (3.4, 1.95, 1.2), (1.95, 0.55, 1.2)]
    r = 0.28
    x, y = np.meshgrid(np.linspace(0, 4, 801), np.linspace(0, 2.5, 501))
    depth = np.max([R - np.hypot(x - a, y - b) for a, b, R in D], axis=0)
    assert depth.min() >= r + 0.01, depth.min()
    return [r]


@fig('metric-compactness:fig:nearest')
def _():
    t = np.linspace(0, 2 * math.pi, 2000001)
    X, Y = 3.0 + 1.3 * np.cos(t), 0.4 + 1.6 * np.sin(t)
    d = np.hypot(X, Y)
    k = d.argmin()
    return [X[k], Y[k], d[k], d[k] + 1]


@fig('equivalent-metrics:fig:arctan')
def _():
    return [math.pi / 4, math.pi / 2]


@fig('convergence-nets:fig:riemann')
def _():
    out = []
    for n in (4, 8):
        out += [k / n for k in range(n + 1)]
        out += [((k + 0.5) / n) ** 2 for k in range(n)]
        out.append(sum(((k + 0.5) / n) ** 2 for k in range(n)) / n)
    return out


@fig('continuous-maps:fig:gauge')
def _():
    # intersection of the ray at 25 degrees with the edge (1.3,-0.9)-(0.9,1.1)
    u = (math.cos(math.radians(25)), math.sin(math.radians(25)))
    P, Q = np.array([1.3, -0.9]), np.array([0.9, 1.1])
    A = np.array([[u[0], P[0] - Q[0]], [u[1], P[1] - Q[1]]])
    r, _ = np.linalg.solve(A, P)
    return [r]


@fig('continuous-maps:fig:eight')
def _():
    ts = np.linspace(-math.pi + 0.02, math.pi - 0.02, 401)
    out = list(np.sin(2 * ts)) + list(np.sin(ts))
    t = math.pi - 0.15
    return out + [math.sin(2 * t), math.sin(t), -math.sin(2 * t), -math.sin(t)]


@fig('products:fig:pointwise')
def _():
    f = lambda s: 0.5 + 0.3 * math.sin(2 * math.pi * s)
    g = lambda s: f(s) + 0.45 * math.sin(math.pi * (s - 0.2) / 0.3)
    xs = [k / 200 for k in range(201)]
    out = xs + [f(s) for s in xs] + [g(s) for s in xs]
    for s in (0.2, 0.5, 0.8):
        out += [f(s) - 0.08, f(s) + 0.08]
    return out


@fig('products:fig:box')
def _():
    return [1 / n for n in range(1, 13)] + [-1 / n for n in range(1, 13)] + [1 / 3]


@fig('connectedness:fig:fixed')
def _():
    f = lambda x: 0.3 + 0.25 * math.sin(5 * x) + 0.15 * x * x - x
    a, b = 0.0, 1.0
    for _ in range(80):
        m = (a + b) / 2
        a, b = (m, b) if f(m) > 0 else (a, m)
    return [a]


@fig('connectedness:fig:sine')
def _():
    u = [60 - 59 * k / 4000 for k in range(4001)]
    return [1 / v for v in u] + [math.sin(v) for v in u] + [math.sin(1)]


@fig('compactness:fig:tails')
def _():
    x = lambda n: (-1) ** n * (1 + 1 / n)
    return [x(k) for k in range(1, 61)]


@fig('compactness:fig:alexandroff')
def _():
    K = 2.0
    u, v = 2 * K / (K * K + 1), (K * K - 1) / (K * K + 1)
    a = math.degrees(math.atan2(v, u))
    return [u, v, -u, a, 180 - a, 360 + a] + [1 / n for n in range(1, 13)] + [1 / 3.5]


@fig('separation:fig:urysohn')
def _():
    out = [1.5 + 1.5 * r for r in (0, 0.25, 0.5, 0.75, 1)]
    for R, a in ((1.5, 215), (2.25, 240), (3.0, 295)):
        out += [R * math.cos(math.radians(a)), R * math.sin(math.radians(a))]
    return out


def tietze_data():
    # fine grid (step 2.5e-5): the distances to P and Q are those to grid points
    xs = np.linspace(-3, 3, 240001)
    inA = (xs <= -0.8 + 1e-9) | (xs >= 0.6 - 1e-9)
    f = lambda x: np.where(x < 0, 0.9 * np.sin(2.2 * x + 0.4), 0.8 * np.cos(1.7 * x))
    fA = f(xs)

    def dist(x, S):     # S sorted
        k = np.searchsorted(S, x)
        return np.minimum(np.abs(x - S[np.maximum(k - 1, 0)]),
                          np.abs(x - S[np.minimum(k, len(S) - 1)]))

    g, c, S, parts = fA.copy(), 1.0, np.zeros_like(xs), []
    for n in range(8):
        P, Q = xs[inA & (g <= -c / 3)], xs[inA & (g >= c / 3)]
        if len(P) and len(Q):
            dp, dq = dist(xs, P), dist(xs, Q)
            u = dp / (dp + dq)
        elif len(P):
            u = np.ones_like(xs)
        elif len(Q):
            u = np.zeros_like(xs)
        else:
            u = None
        h = np.zeros_like(xs) if u is None else c / 3 * (2 * u - 1)
        S = S + h
        parts.append(S.copy())
        g = np.where(inA, fA - S, 0)
        c *= 2 / 3
    return xs, inA, fA, parts


@fig('separation:fig:tietze')
def _():
    xs, inA, fA, parts = tietze_data()
    # every 0.03, the points that are plotted
    out = [v for a in (xs, fA, parts[0], parts[1], parts[7]) for v in a[::1200]]
    return out + [-0.8, 0.6, 0.9 * math.sin(2.2 * -0.8 + 0.4)]


@fig('function-spaces:fig:not-equi')
@fig('function-spaces:fig:arzela-ascoli')
def _():
    xs = np.linspace(0, 1, 201)
    out = list(xs) + [0.9 ** 64]
    for n in (1, 2, 4, 8, 16, 32, 64):
        out += list(xs ** n)
    for eta in (0.2, 0.1, 0.05):
        out += list(np.sqrt((xs - 0.5) ** 2 + eta ** 2))
    return out


@fig('function-spaces:fig:infinite-length')
def _():
    ts = np.concatenate([np.linspace(0.02, 0.1, 800), np.linspace(0.1, 1, 400)])
    out = list(ts) + list(ts * np.cos(np.pi / ts))
    for k in range(1, 13):
        out += [1 / k, (-1) ** k / k]
    return out


@fig('function-spaces:fig:sqrt')
def _():
    us = np.linspace(0, 1, 401)
    q, out = np.zeros_like(us), list(us[::4])
    for n in range(1, 21):
        q = q + 0.5 * (us - q * q)
        if n in (1, 2, 4, 8, 20):
            out += list(q[::4])
    uu = np.concatenate([np.linspace(0, 0.01, 50), np.linspace(0.01, 1, 300)])
    # bound 2/(en) of the caption, for n = 20
    return out + list(uu) + list(np.sqrt(uu)) + [2 / (math.e * 20)]


@fig('function-spaces:fig:relu')
def _():
    taus = np.linspace(-math.pi, math.pi, 8)
    tt = np.linspace(-math.pi, math.pi, 301)
    fine = np.linspace(-math.pi, math.pi, 200001)
    err = float(np.max(np.abs(np.interp(fine, taus, np.cos(taus)) - np.cos(fine))))
    return (list(taus) + list(np.cos(taus)) + list(tt) + list(np.cos(tt))
            + [math.pi, -math.pi, err])


@fig('function-spaces:fig:sw')
def _():
    # g(t) = 1/2 + 0.3 sin(2 pi t), eps = 0.1, x_1 = 1/4, x_2 = 0.95.
    # phi_{x_1}(t) = 0.8 - 1.2 |t - 1/4| (affine interpolants through the
    # points of the graph above 0 and 1/2); phi_{x_2} is the affine function
    # through the points of the graph above 0.95 and 0.7.
    g = lambda t: 0.5 + 0.3 * np.sin(2 * np.pi * t)
    g95, g7 = float(g(0.95)), float(g(0.7))
    slope = (g95 - g7) / 0.25
    tt = np.linspace(0, 1, 200001)
    phi1 = 0.8 - 1.2 * np.abs(tt - 0.25)
    phi2 = g95 + slope * (tt - 0.95)
    # both stay below g + eps
    assert np.max(phi1 - g(tt)) < 0.1 and np.max(phi2 - g(tt)) < 0.1
    # phi_{x_1} > g - eps on [0, 0.81...), phi_{x_2} > g - eps on (0.64..., 1]
    a = float(tt[np.argmax(phi1 <= g(tt) - 0.1)])
    b = float(tt[len(tt) - 1 - np.argmax((phi2 <= g(tt) - 0.1)[::-1])])
    assert b < a
    err = float(np.max(np.abs(np.maximum(phi1, phi2) - g(tt))))
    return [g95, g7, slope, a, b, err]


# ------------------------------------------------------------------ check
def figure_body(label):
    for path in sorted(glob.glob(os.path.join(CH, '*.tex'))):
        s = open(path).read()
        i = s.find('\\label{%s}' % label)
        if i >= 0:
            j = s.rfind('\\begin{figure}', 0, i)
            k = s.find('\\end{figure}', i)
            return path, s[j:k]
    raise KeyError(label)


def check(label):
    path, body = figure_body(label)
    body = re.sub(r'(?m)%.*$', '', body)
    lits = re.findall(r'(?<![\w.])-?\d+\.(\d{3,})', body)
    nums = re.findall(r'(?<![\w.])(-?\d+\.\d{3,})', body)
    gen = np.sort(np.array(GEN[label](), dtype=float))
    bad = []
    for txt in nums:
        v = float(txt)
        d = len(txt.split('.')[1])
        tol = 0.51 * 10.0 ** -d + 1e-9
        k = np.searchsorted(gen, v)
        near = min(abs(gen[max(k - 1, 0)] - v), abs(gen[min(k, len(gen) - 1)] - v))
        if near > tol:
            bad.append(txt)
    return len(nums), bad


def main():
    if len(sys.argv) > 1:
        for v in GEN[sys.argv[1]]():
            print('%.6f' % v)
        return
    ok = True
    for label in GEN:
        n, bad = check(label)
        status = 'ok' if not bad else 'MISMATCH %s' % bad[:5]
        if n == 0 and label not in ASSERT_ONLY:
            status = 'NOTHING COMPARED (is it a figure environment?)'
            ok = False
        if bad:
            ok = False
        print('%-42s %5d numbers  %s' % (label, n, status))
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
