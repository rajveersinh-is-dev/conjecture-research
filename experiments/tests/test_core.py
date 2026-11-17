import sys
sys.path.insert(0, 'experiments/src')
import forests as F
from fractions import Fraction
import networkx as nx

def test_egf_matches_brute_force():
    for parts in [(2, 3), (2, 2, 2), (1, 1, 2), (1, 2, 2)]:
        G = nx.complete_multipartite_graph(*parts)
        assert F.F_forests_brute(G) == F.F_forests_egf(parts)

def test_known_forest_values():
    assert F.F_forests_bipartite(3, 14) == 13186891776  # Wu-Lu-Dong value, independently recomputed
    assert F.F_forests_bipartite(1, 5) == 32
    assert F.F_forests_bipartite(2, 2) == 15
    assert F.F_forests_bipartite(3, 3) == 328
    assert F.F_forests_egf((2, 2, 2)) == 1083

def test_ud_closed_form():
    assert F.U_d_multipartite((2, 2, 2)) == Fraction(18354, 10)  # 1835.4 = 9177/5

def test_bencs_csikvari_counterexample():
    parts = (3, 14)
    F_val = F.F_forests_bipartite(3, 14)
    degrees = [14] * 3 + [3] * 14
    prod = 1
    for d in degrees:
        prod *= d
    assert F_val > prod  # conjecture refuted for K_{3,14}

def test_tau_formula_vs_matrix_tree():
    import sympy as sp
    for parts in [(2, 2, 2), (3, 4), (1, 2, 3), (2, 1, 2), (1, 1, 1, 3)]:
        G = nx.complete_multipartite_graph(*parts)
        L = nx.laplacian_matrix(G).todense()
        L_red = sp.Matrix(L[1:, 1:])
        assert int(L_red.det()) == F.tau_multipartite(parts)

def test_theorem1_finite_sample():
    # exact rational inequality for a sample of the finite boundary
    for parts in [(2, 2), (2, 2, 2), (3, 3), (2, 2, 2, 2), (4, 4, 4), (5, 5), (2, 3, 4)]:
        if len(parts) >= 2 and len(set(parts)) == 1:
            assert F.U_mu(parts) < F.U_d_multipartite(parts)
    # equality cases (known): K2, K3
    assert F.U_mu((1, 1)) == F.U_d_multipartite((1, 1))
    assert F.U_mu((1, 1, 1)) == F.U_d_multipartite((1, 1, 1))
