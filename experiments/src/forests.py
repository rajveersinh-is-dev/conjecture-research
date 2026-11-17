"""Exact enumeration and bound computations for spanning forests of
complete multipartite graphs.

Two independent implementations are provided:
  * `F_forests_brute(G)`           : brute-force enumeration of acyclic edge subsets (small n only)
  * `F_forests_egf(parts)`         : exponential generating function coefficient extraction (sympy, exact rationals)

Bounds from Wu--Lu--Dong, arXiv:2611.18076, Section 1 and 5:
  * `U_d(degrees)`                 : the degree-sequence upper bound for F(G)
  * `U_mu(parts)`                  : the Laplacian-algebraic-connectivity upper bound for F(G)

All computations use exact rational arithmetic (sympy / Fraction). No floats
are used anywhere in the exact paths; floats appear only in deliberately
labeled display helpers.
"""

from fractions import Fraction
from math import factorial
from itertools import product

import sympy as sp
import networkx as nx


# ---------------------------------------------------------------------------
# Spanning forest counts
# ---------------------------------------------------------------------------

def F_forests_brute(G: nx.Graph) -> int:
    """Count all acyclic edge subsets of G (each vertex kept)."""
    edges = list(G.edges())
    nv = G.number_of_nodes()
    cnt = 0
    for mask in range(1 << len(edges)):
        parent = list(range(nv))

        def find(u):
            while parent[u] != u:
                parent[u] = parent[parent[u]]
                u = parent[u]
            return u

        ok = True
        for i, (u, v) in enumerate(edges):
            if (mask >> i) & 1:
                ru, rv = find(u), find(v)
                if ru == rv:
                    ok = False
                    break
                parent[ru] = rv
        if ok:
            cnt += 1
    return cnt


def _tree_count_multipartite(c):
    """Number of trees in the complete multipartite graph on the given
    part-size tuple c (c_i >= 0, at least 2 nonempty vertices total).

    Classical multipartite Cayley formula (see e.g. Berge, Graphs and
    Hypergraphs; also "A formula for the number of spanning trees in a
    multipartite complete graph"): for the complete multipartite graph
    K(c_1,...,c_t) with part sizes c_i >= 0 (some possibly 0), let c' be the
    tuple restricted to nonempty parts and t' = |c'|; then
        tau(K(c')) = N^{t'-2} prod_{i: c_i > 0} (N - c_i)^{c_i - 1},  N = sum c_i,
    valid for t' >= 2. If t' == 1 and N >= 2 the induced graph has no edges,
    so the count is 0; a singleton (N == 1) has tau = 1.
    """
    N = sum(c)
    if N < 2:
        return 1 if N == 1 else 0
    nz = [ci for ci in c if ci > 0]
    t = len(nz)
    if t == 1:
        return 0
    res = N ** (t - 2)
    for ci in nz:
        res *= (N - ci) ** (ci - 1)
    return res


def F_forests_egf(parts):
    """Exact count of spanning forests of the complete multipartite graph
    with part sizes `parts`, via exponential generating functions.

    F(K(parts)) = (prod_i parts_i!) * [prod_i x_i^parts_i]
                      exp( sum_{c != 0} a(c) prod_i x_i^{c_i} / prod_i c_i! ),
    where a(c) is the multipartite Cayley number of a tree of type c.

    Only exact rational arithmetic is used. Practical for sum(parts) <= 15.
    """
    t = len(parts)
    xs = sp.symbols(f'x0:{t}')
    T = sum(xs)
    rng = [range(pi + 1) for pi in parts]
    for c in product(*rng):
        if sum(c) < 2:
            continue
        a = _tree_count_multipartite(c)
        if a == 0:
            continue
        mono = sp.Integer(1)
        den = 1
        for i in range(t):
            mono *= xs[i] ** c[i]
            den *= factorial(c[i])
        T += sp.Rational(a, den) * mono
    E = sp.Integer(1)
    # variable-by-variable truncation keeps intermediate expression sizes sane
    for i, s in enumerate(parts):
        E = sp.series(sp.exp(T) if i == 0 else E, xs[i], 0, s + 1).removeO()
    E = sp.expand(E)
    coeff = E
    for i, s in enumerate(parts):
        coeff = sp.expand(coeff).coeff(xs[i], s)
    fact = 1
    for s in parts:
        fact *= factorial(s)
    return sp.Integer(fact * sp.Rational(coeff))


def F_forests_bipartite(m, n):
    """Exact count of spanning forests of K_{m,n} (two-variable EGF),
    much faster than the multivariate path for n up to about 16."""
    x, y = sp.symbols('x y')
    T = x + y
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            a = i ** (j - 1) * j ** (i - 1)
            T += sp.Rational(a, factorial(i) * factorial(j)) * x**i * y**j
    E = sp.series(sp.exp(T), x, 0, m + 1).removeO().expand()
    E = sp.series(E, y, 0, n + 1).removeO().expand()
    coeff = sp.expand(E).coeff(x, m).coeff(y, n)
    return sp.Integer(factorial(m) * factorial(n) * coeff)


# ---------------------------------------------------------------------------
# The two bounds
# ---------------------------------------------------------------------------

def U_d(degrees):
    """Degree-sequence upper bound  F(G) <= prod_{i>=2} (d_i + 1 - 2 h_i),
    with d sorted nonincreasing, h_i = sum_{j=i+1}^{i+k_i} 1/(d_j+1),
    k_i = max(d_i - i + 1, 0).
    Returns an exact Fraction.
    """
    d = sorted(degrees, reverse=True)
    n = len(d)
    prod = Fraction(1)
    for i in range(2, n + 1):
        di = d[i - 1]
        ki = max(di - i + 1, 0)
        hi = Fraction(0)
        for j in range(i + 1, min(i + ki + 1, n + 1)):
            hi += Fraction(1, d[j - 1] + 1)
        prod *= (di + 1 - 2 * hi)
    return prod


def laplacian_eigenvalues_multipartite(parts):
    """Laplacian spectrum of the complete multipartite graph (exact):
    0 (once); n (t-1 times); n - n_i with multiplicity n_i - 1.
    """
    n = sum(parts)
    t = len(parts)
    eig = [0] + [n] * (t - 1)
    for ni in parts:
        eig += [n - ni] * (ni - 1)
    return eig


def alg_connectivity_multipartite(parts):
    eig = laplacian_eigenvalues_multipartite(parts)
    return min(e for e in eig if e > 0)


def tau_multipartite(parts):
    """Number of spanning trees (Cayley for complete multipartite):
    tau = n^{t-2} prod_i (n - n_i)^{n_i - 1}.
    """
    n = sum(parts)
    t = len(parts)
    prod = n ** (t - 2) if t >= 2 else 1
    for ni in parts:
        prod *= (n - ni) ** (ni - 1)
    return prod


def U_mu(parts):
    """Laplacian bound F(G) <= tau(G) * ((1 + 1/mu)^n - mu^{-n}),
    with mu the algebraic connectivity. Exact Fraction."""
    n = sum(parts)
    mu = Fraction(alg_connectivity_multipartite(parts))
    tau = Fraction(tau_multipartite(parts))
    return tau * ((Fraction(mu + 1, mu)) ** n - Fraction(1, mu) ** n)


def U_d_multipartite(parts):
    degrees = []
    for ni in parts:
        degrees += [sum(parts) - ni] * ni
    return U_d(degrees)


def D_product(degrees):
    """The Bencs-Csikvari product  prod_i d_i  (conjectured upper bound)."""
    prod = 1
    for d in degrees:
        prod *= d
    return prod
