import sys
sys.path.insert(0, 'experiments/src')
import forests as F

for a in [5, 6, 7]:
    for b in range(max(a, 12), 24):
        parts = (a, b)
        ud = F.U_d_multipartite(parts)
        um = F.U_mu(parts)
        smaller = 'U_mu' if um < ud else ('equal' if um == ud else 'U_d')
        print(f'K_{{{a},{b}}}: ratio = {float(um / ud):.4f}  -> {smaller}')
