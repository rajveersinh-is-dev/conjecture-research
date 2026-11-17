import sys
sys.path.insert(0, 'experiments/src')
import forests as F

print('Complete bipartite K_{a,b}, 1 <= a <= b <= 12: exact U_mu/U_d sign')
print(f'{"a":>2} {"b":>2} {"U_mu/U_d":>12} {"smaller":>8}')
for a in range(1, 13):
    for b in range(a, 13):
        parts = (a, b)
        ud = F.U_d_multipartite(parts)
        um = F.U_mu(parts)
        smaller = 'U_mu' if um < ud else ('equal' if um == ud else 'U_d')
        print(f'{a:2d} {b:2d} {float(um / ud):12.4f} {smaller:>8}')
