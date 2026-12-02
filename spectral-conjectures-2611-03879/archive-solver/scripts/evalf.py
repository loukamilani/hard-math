"""Numeric evaluation of parsed formulas on the own graph database (soundness check (a))."""
import numpy as np


def prep(db):
    out = []
    for rec in db:
        b = {k: rec[k] for k in ['n', 'm', 'rA', 'l1', 'l2', 'mu1', 'mu2', 'R', 'rad', 'dia', 'D', 'd']}
        b['rL'] = b['n'] - 1          # computed check below
        b['sA'] = np.zeros_like(b['n'])
        b['sL'] = 2 * b['m']
        N = len(b['n'])
        b['deg'] = np.stack(rec['deg'])                       # (N, n)
        E = max(len(x) for x in rec['edges'])
        du = np.full((N, E), np.nan)
        dv = np.full((N, E), np.nan)
        for i, x in enumerate(rec['edges']):
            du[i, :len(x)] = x[:, 0]
            dv[i, :len(x)] = x[:, 1]
        b['du'], b['dv'] = du, dv
        out.append(b)
    return out


def ev(e, b, ctx):
    t = e[0]
    if t == 'const':
        return np.float64(e[1])
    if t == 'atom':
        a = e[1]
        if a in b and a not in ('deg',):
            return b[a][:, None]
        n = b['n'][:, None]
        if a == 'deg_v':
            return b['deg'] if ctx == 'v' else b['dv']
        if a == 'deg_u':
            return b['du']
        if a == 'temp_v':
            d = b['deg'] if ctx == 'v' else b['dv']
            return d / (n - d)
        if a == 'temp_u':
            return b['du'] / (n - b['du'])
        if a == 'w_uv':
            return 1 / np.sqrt(b['du'] * b['dv'])
        raise KeyError(a)
    if t in ('maxv', 'maxe'):
        sub = ev(e[1], b, 'v' if t == 'maxv' else 'e')
        mask = ~np.isnan(b['deg'] if t == 'maxv' else b['du'])
        sub = np.broadcast_to(sub, mask.shape)
        bad = np.isnan(sub) & mask
        r = np.where(mask, sub, -np.inf).max(axis=1)
        r[bad.any(axis=1)] = np.nan
        return r[:, None]
    if t == 'log':
        return np.log(ev(e[1], b, ctx))
    if t == 'sqrt':
        return np.sqrt(ev(e[1], b, ctx))
    x = ev(e[1], b, ctx)
    y = ev(e[2], b, ctx)
    if t == '+':
        return x + y
    if t == '-':
        return x - y
    if t == '*':
        return x * y
    if t == '/':
        return x / y
    if t == '^':
        return np.power(x, y)
    raise ValueError(t)


def margin(f, P):
    """max over graphs of (L-R)/(1+|L|+|R|) and number of graphs where a side is not finite."""
    best, undef, tot = -np.inf, 0, 0
    with np.errstate(all='ignore'):
        for b in P:
            N = len(b['n'])
            L = np.broadcast_to(ev(f[1], b, None), (N, 1))[:, 0]
            R = np.broadcast_to(ev(f[2], b, None), (N, 1))[:, 0]
            ok = np.isfinite(L) & np.isfinite(R)
            undef += int((~ok).sum())
            tot += N
            if ok.any():
                d = np.where(ok, (L - R) / (1 + np.abs(L) + np.abs(R)), -np.inf)
                best = max(best, float(d.max()))
    return best, undef, tot
