import sys, time
sys.path.insert(0, 'experiments/src')
import forests as F
import sympy as sp

t0 = time.time()
for parts in [(1, 5), (2, 2), (2, 3), (3, 3), (1, 1, 2), (2, 2, 2)]:
    t = time.time()
    v = F.F_forests_egf(parts)
    print(parts, '=', v, f'({time.time()-t:.2f}s)')
print('total', time.time() - t0)
