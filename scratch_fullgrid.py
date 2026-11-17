import sys
sys.path.insert(0, 'experiments/src')
import forests as F
from fractions import Fraction

bad = []
cnt = 0
for s in range(2, 31):
    for t in range(2, 31):
        parts = (s,) * t
        ud = F.U_d_multipartite(parts)
        um = F.U_mu(parts)
        cnt += 1
        if not um < ud:
            bad.append((s, t))
print('pairs checked:', cnt, 'violations:', bad)
