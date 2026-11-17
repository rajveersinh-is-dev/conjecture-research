import sys
sys.path.insert(0, 'experiments/src')
import forests as F

for (a, bs) in [(7, range(22, 27)), (8, range(30, 34))]:
    for b in bs:
        parts = (a, b)
        ud = F.U_d_multipartite(parts)
        um = F.U_mu(parts)
        smaller = 'U_mu' if um < ud else ('equal' if um == ud else 'U_d')
        print(f'K_{{{a},{b}}}: ratio = {float(um / ud):.5f}  -> {smaller}')
