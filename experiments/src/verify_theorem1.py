"""Theorem 1 verification (see proofs/theorem_1.md).

Part 1 (finite exact check): all (s, t) with 2 <= s, t and st <= 54 are
checked with exact rational arithmetic; we print the outcome and assert
U_mu < U_d.
Part 2 (float regression scan): for st >= 55 the analytic argument of
proofs/theorem_1.md applies; here we additionally scan a window with float64
to flag any surprise. This is NOT part of the proof and NOT arbitrary precision.
"""
import sys
sys.path.insert(0, 'experiments/src')
import forests as F
import math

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

    # float64 regression scan of log ratio for st >= 55, s, t < 120
    def logratio(s, t):
        n = s * t
        r = s * (t - 1)
        log_tau = (t - 2) * math.log(n) + t * (s - 1) * math.log(r)
        # log U_mu = log tau + log((1+1/mu)^n - mu^{-n}); compute directly
        log_um = log_tau + math.log((1 + 1 / r) ** n - r ** (-n))
        log_ud = (n - r) * math.log(r + 1)
        for i in range(2, r + 1):
            log_ud += math.log(((r + 1) ** 2 - 2 * (r - i + 1)) / (r + 1))
        return log_um - log_ud

    worst = -math.inf
    argworst = None
    for s in range(2, 120):
        for t in range(2, 120):
            if s * t < 55:
                continue
            v = logratio(s, t)
            if v > worst:
                worst = v
                argworst = (s, t)
    print('worst log ratio for st >= 55, s,t < 120 (float64):', worst, 'at', argworst)
    assert worst < 0
