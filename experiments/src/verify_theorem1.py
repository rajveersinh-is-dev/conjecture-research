"""Theorem 1 verification (see proofs/theorem_1.md)."""
import sys
sys.path.insert(0, 'experiments/src')
import forests as F

if __name__ == '__main__':
    failures = []
    checked = 0
    for s in range(2, 28):
        for t in range(2, 28):
            if s * t > 54:
                continue
            parts = (s,) * t
            ud = F.U_d_multipartite(parts)
            um = F.U_mu(parts)
            checked += 1
            if not um < ud:
                failures.append((s, t, ud, um))
    print(f'exact-checked pairs with st <= 54 (s >= 2): {checked}')
    print('failures:', failures)
    assert not failures

    # s = 1 (complete graphs K_t), t = 2..20: U_mu == U_d at t = 2, 3; U_mu < U_d for t >= 4
    for t in range(2, 21):
        parts = (1,) * t
        ud = F.U_d_multipartite(parts)
        um = F.U_mu(parts)
        print(f'K_{t}: U_mu/U_d = {float(um / ud):.6f}', 'equal' if um == ud else ('U_mu<U_d' if um < ud else 'U_d<=U_mu FAIL'))
        if t <= 3:
            assert um == ud
        else:
            assert um < ud

    import mpmath as mp
    mp.mp.prec = 80

    def logratio(s, t):
        n = s * t
        r = s * (t - 1)
        tau = mp.power(n, t - 2) * mp.power(r, t * (s - 1))
        mu = r
        um = tau * (mp.power(1 + 1 / mu, n) - mp.power(mu, -n))
        log_ud = (n - r) * mp.log(r + 1)
        for i in range(2, r + 1):
            log_ud += mp.log((mp.power(r + 1, 2) - 2 * (r - i + 1)) / (r + 1))
        return mp.log(um) - log_ud

    worst = mp.mpf('-inf')
    argworst = None
    for s in range(2, 120):
        for t in range(2, 120):
            if s * t < 55:
                continue
            v = logratio(s, t)
            if v > worst:
                worst = v
                argworst = (s, t)
    print('worst log ratio for st >= 55, s,t < 120:', worst, 'at', argworst)
    assert worst < 0
