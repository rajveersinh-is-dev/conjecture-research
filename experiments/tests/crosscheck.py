import sys
sys.path.insert(0, 'experiments/src')
import forests as F
import sympy as sp
import networkx as nx

# Cross-check EGF against brute force on small graphs
tests = [
    ([2, 2, 2]),
    ([1, 1, 2]),
    ([2, 3]),
    ([1, 2, 2]),
]
for parts in tests:
    G = nx.complete_multipartite_graph(*parts)
    b = F.F_forests_brute(G)
    e = F.F_forests_egf(parts)
    status = 'OK' if b == e else 'MISMATCH'
    print(parts, 'brute =', b, 'egf =', e, status)

# Laplacian eigenvalues against numpy/charpoly for small graphs
import numpy as np
for parts in [(2, 2, 2), (3, 4), (1, 2, 3), (2, 1, 2)]:
    G = nx.complete_multipartite_graph(*parts)
    L = nx.laplacian_matrix(G).todense().astype(float)
    ev = np.linalg.eigvalsh(L)
    expected = sorted(F.laplacian_eigenvalues_multipartite(parts))
    ev_rounded = sorted(float(x) for x in ev)
    ok = all(abs(a - b) < 1e-8 for a, b in zip(expected, ev_rounded))
    print(parts, 'Lap eigenvalues match numpy:', ok)

# tau via Matrix-Tree theorem
for parts in [(2, 2, 2), (3, 4), (2, 1, 2), (1, 1, 1, 3)]:
    G = nx.complete_multipartite_graph(*parts)
    L = nx.laplacian_matrix(G).todense()
    L_red = sp.Matrix(L[1:, 1:])
    tau_mt = L_red.det()
    tau_formula = F.tau_multipartite(parts)
    print(parts, 'tau matrix-tree =', tau_mt, 'formula =', tau_formula, 'OK' if tau_mt == tau_formula else 'MISMATCH')

# algebraic connectivity cross-check
for parts in [(2, 2, 2), (3, 4), (1, 1, 5), (2, 3, 1, 1)]:
    G = nx.complete_multipartite_graph(*parts)
    mu_nx, _ = nx.algebraic_connectivity(G, method='tracemin_lu'), None
    mu_formula = F.alg_connectivity_multipartite(parts)
    print(parts, f'mu networkx = {mu_nx:.6f}  formula = {mu_formula}')

# Bencs-Csikvari product vs F for K_{3,b}
for b in range(3, 16):
    parts = (3, b)
    degrees = [b] * 3 + [3] * b
    prod = 1
    for d in degrees:
        prod *= d
    print(f'K_{{3,{b}}}: prod = {prod}')
