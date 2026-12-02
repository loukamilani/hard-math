"""Lemma library used by the sweep (own re-implementation; every lemma written once and evaluated
either as a z3 constraint or numerically on the graph database).

Variables: n m rA l1 l2 mu1 mu2 R rad dia D d
  (D = max degree, d = min degree, mu1 >= mu2 = two largest Laplacian eigenvalues).

TIERS
  'csv'    : lemmes.csv rows with statut == 'théorème' (re-encoded from their statements and the
             archive's lemmas.py; yang_lu, mined_1/5/9/15 included).
  'new'    : lemmas proved since the archive (list given in the task; README of hard-math).
  'sqen'   : consequences of arXiv:2607.18031 (square energy) -> results using them are labelled
             "conditional on arXiv:2607.18031".
"""
import numpy as np
import z3


class Z3H:
    def __init__(self, tag):
        self.tag = tag
        self.k = 0
        self.side = []

    And = staticmethod(z3.And)
    Or = staticmethod(z3.Or)
    Implies = staticmethod(z3.Implies)

    def le(self, a, b):
        return a <= b

    def lt(self, a, b):
        return a < b

    def eq(self, a, b):
        return a == b

    def sqrt(self, x):
        # exact: s >= 0, s^2 = x (x is >= 0 for every graph in all uses below)
        self.k += 1
        s = z3.Real(f'lsq_{self.tag}_{self.k}')
        self.side += [s >= 0, s * s == x]
        return s

    def num(self, p, q=1):
        return z3.RealVal(f'{p}/{q}')

    def wrap(self, c):
        return z3.And(c, *self.side) if self.side else c


class NumH:
    TOL = 1e-9

    def __init__(self, tag=''):
        pass

    And = staticmethod(lambda *a: np.logical_and.reduce(a))
    Or = staticmethod(lambda *a: np.logical_or.reduce(a))
    Implies = staticmethod(lambda a, b: np.logical_or(~a, b))

    def le(self, a, b):
        return a <= b + self.TOL * (1 + np.abs(b))

    def lt(self, a, b):
        return a < b - self.TOL * (1 + np.abs(b))

    def eq(self, a, b):
        return np.abs(a - b) <= self.TOL * (1 + np.abs(b))

    def sqrt(self, x):
        return np.sqrt(x)

    def num(self, p, q=1):
        return p / q

    def wrap(self, c):
        return c


LEMMAS = []


def lemma(name, tier, vars, text):
    def deco(fn):
        LEMMAS.append(dict(name=name, tier=tier, vars=set(vars.split()), fn=fn, text=text))
        return fn
    return deco


# ============================ tier csv: lemmes.csv "théorème" rows =============================
@lemma('n_ge_2', 'csv', 'n', 'n >= 2')
def _(V, H): return H.le(2, V['n'])

@lemma('deg_range', 'csv', 'n D d', '1 <= d <= D <= n-1')
def _(V, H): return H.And(H.le(1, V['d']), H.le(V['d'], V['D']), H.le(V['D'], V['n'] - 1))

@lemma('rank_range', 'csv', 'rA n', '2 <= rA <= n')
def _(V, H): return H.And(H.le(2, V['rA']), H.le(V['rA'], V['n']))

@lemma('rad_dia_pos', 'csv', 'rad dia', 'rad >= 1, dia >= 1')
def _(V, H): return H.And(H.le(1, V['rad']), H.le(1, V['dia']))

@lemma('m_pos', 'csv', 'm', 'm >= 1')
def _(V, H): return H.le(1, V['m'])

@lemma('R_pos', 'csv', 'R', 'R > 0')
def _(V, H): return H.lt(0, V['R'])

@lemma('mu_nonneg', 'csv', 'mu1 mu2', '0 <= mu2 <= mu1')
def _(V, H): return H.And(H.le(0, V['mu2']), H.le(V['mu2'], V['mu1']))

@lemma('l_order', 'csv', 'l1 l2', 'l2 <= l1')
def _(V, H): return H.le(V['l2'], V['l1'])

@lemma('m_bounds', 'csv', 'm n', 'n-1 <= m <= n(n-1)/2')
def _(V, H): return H.And(H.le(V['n'] - 1, V['m']), H.le(2 * V['m'], V['n'] * (V['n'] - 1)))

@lemma('handshake', 'csv', 'm n D d', 'n d <= 2m <= n D')
def _(V, H): return H.And(H.le(V['n'] * V['d'], 2 * V['m']), H.le(2 * V['m'], V['n'] * V['D']))

@lemma('rad_dia', 'csv', 'rad dia', 'rad <= dia <= 2 rad')
def _(V, H): return H.And(H.le(V['rad'], V['dia']), H.le(V['dia'], 2 * V['rad']))

@lemma('dia_n', 'csv', 'dia n', 'dia <= n-1')
def _(V, H): return H.le(V['dia'], V['n'] - 1)

@lemma('rad_n', 'csv', 'rad n', '2 rad <= n')
def _(V, H): return H.le(2 * V['rad'], V['n'])

@lemma('maxdeg_dia', 'csv', 'D n dia', 'D <= n - dia + 1')
def _(V, H): return H.le(V['D'], V['n'] - V['dia'] + 1)

@lemma('complete_char', 'csv', 'dia rad n m D d',
       'dia=1 and complete (m=n(n-1)/2, d=D=n-1, rad=1) or (dia>=2, d<=n-2, 2m <= n(n-1)-2)')
def _(V, H):
    comp = H.And(H.eq(2 * V['m'], V['n'] * (V['n'] - 1)), H.eq(V['d'], V['n'] - 1),
                 H.eq(V['D'], V['n'] - 1), H.eq(V['rad'], 1), H.eq(V['dia'], 1))
    return H.Or(comp, H.And(H.le(2, V['dia']), H.le(V['d'], V['n'] - 2),
                            H.le(2 * V['m'], V['n'] * (V['n'] - 1) - 2)))

@lemma('rad1_char', 'csv', 'rad D n', '(rad=1 and D=n-1) or (rad>=2 and D<=n-2)')
def _(V, H):
    return H.Or(H.And(H.eq(V['rad'], 1), H.eq(V['D'], V['n'] - 1)),
                H.And(H.le(2, V['rad']), H.le(V['D'], V['n'] - 2)))

@lemma('rank_dia', 'csv', 'rA dia', 'rA >= dia, and rA >= 4 if dia >= 3')
def _(V, H): return H.And(H.le(V['dia'], V['rA']), H.Implies(H.le(3, V['dia']), H.le(4, V['rA'])))

@lemma('rank_l1', 'csv', 'rA l1 m', '2m <= rA l1^2')
def _(V, H): return H.le(2 * V['m'], V['rA'] * V['l1'] * V['l1'])

@lemma('trace_sq', 'csv', 'l1 l2 m', 'l1^2 + l2^2 <= 2m')
def _(V, H): return H.le(V['l1'] * V['l1'] + V['l2'] * V['l2'], 2 * V['m'])

@lemma('lap_trace', 'csv', 'mu1 mu2 m n', 'mu1 + mu2 <= 2m, (n-1) mu1 >= 2m')
def _(V, H): return H.And(H.le(V['mu1'] + V['mu2'], 2 * V['m']), H.le(2 * V['m'], (V['n'] - 1) * V['mu1']))

@lemma('randic_m', 'csv', 'R m D d', 'm/D <= R <= m/d')
def _(V, H): return H.And(H.le(V['m'], V['R'] * V['D']), H.le(V['R'] * V['d'], V['m']))

@lemma('l1_deg', 'csv', 'l1 m n D', '2m/n <= l1 <= D')
def _(V, H): return H.And(H.le(2 * V['m'], V['n'] * V['l1']), H.le(V['l1'], V['D']))

@lemma('l1_sqrtD', 'csv', 'l1 D', 'l1^2 >= D, l1 >= 1')
def _(V, H): return H.And(H.le(V['D'], V['l1'] * V['l1']), H.le(1, V['l1']))

@lemma('hong', 'csv', 'l1 m n', 'l1^2 <= 2m - n + 1')
def _(V, H): return H.le(V['l1'] * V['l1'], 2 * V['m'] - V['n'] + 1)

@lemma('l1_l2_strict', 'csv', 'l1 l2', 'l2 < l1')
def _(V, H): return H.lt(V['l2'], V['l1'])

@lemma('l2_sign', 'csv', 'l2 l1 dia n', '(dia=1, l2=-1, l1=n-1) or (dia>=2, l2>=0)')
def _(V, H):
    return H.Or(H.And(H.eq(V['dia'], 1), H.eq(V['l2'], -1), H.eq(V['l1'], V['n'] - 1)),
                H.And(H.le(2, V['dia']), H.le(0, V['l2'])))

@lemma('powers_l2', 'csv', 'l2 n', 'l2 <= n/2 - 1')
def _(V, H): return H.le(2 * V['l2'], V['n'] - 2)

@lemma('mu1_deg', 'csv', 'mu1 D n', 'D+1 <= mu1 <= min(n, 2D), (n-1) mu1 >= n D')
def _(V, H):
    return H.And(H.le(V['D'] + 1, V['mu1']), H.le(V['mu1'], V['n']), H.le(V['mu1'], 2 * V['D']),
                 H.le(V['n'] * V['D'], (V['n'] - 1) * V['mu1']))

@lemma('mu2_deg', 'csv', 'mu2 d n', '(n=2, mu2=0) or (n>=3, mu2 >= 1, mu2 >= d)')
def _(V, H):
    return H.Or(H.And(H.eq(V['n'], 2), H.eq(V['mu2'], 0)),
                H.And(H.le(3, V['n']), H.le(1, V['mu2']), H.le(V['d'], V['mu2'])))

@lemma('randic_n', 'csv', 'R n', 'R^2 >= n-1 (R>0), 2R <= n')
def _(V, H): return H.And(H.le(V['n'] - 1, V['R'] * V['R']), H.le(2 * V['R'], V['n']))

@lemma('yang_lu', 'csv', 'R dia', 'R >= dia/2 + sqrt2 - 1')
def _(V, H):
    s2 = H.sqrt(H.num(2))
    return H.wrap(H.le(V['dia'] / 2 + s2 - 1, V['R']))

@lemma('mined_1', 'csv', 'mu2 l2', 'mu2 >= l2 + 1')
def _(V, H): return H.le(V['l2'] + 1, V['mu2'])

@lemma('mined_5', 'csv', 'rad rA', 'rad <= rA/2 + 1')
def _(V, H): return H.le(V['rad'], V['rA'] / 2 + 1)

@lemma('mined_9', 'csv', 'R l2', 'R >= 2 l2/3 + sqrt2')
def _(V, H):
    s2 = H.sqrt(H.num(2))
    return H.wrap(H.le(2 * V['l2'] / 3 + s2, V['R']))

@lemma('mined_15', 'csv', 'R l1', 'R >= l1/2 + 1/2')
def _(V, H): return H.le(V['l1'] / 2 + H.num(1, 2), V['R'])

# ============================ tier new: proved since the archive ================================
@lemma('R_sqrt8m', 'new', 'R m', '4R >= 1 + sqrt(8m+1)')
def _(V, H):
    s = H.sqrt(8 * V['m'] + 1)
    return H.wrap(H.le(1 + s, 4 * V['R']))

@lemma('mined_17', 'new', 'R m', 'R^2 >= (m+1)/2')
def _(V, H): return H.le(V['m'] + 1, 2 * V['R'] * V['R'])

@lemma('mined_4', 'new', 'R m', 'R >= (2/3) sqrt(m) + 1/3')
def _(V, H):
    s = H.sqrt(V['m'])
    return H.wrap(H.le(2 * s / 3 + H.num(1, 3), V['R']))

@lemma('mined_2', 'new', 'R rA', 'R >= (3/2) sqrt(rA) + 1 - (3/2) sqrt2')
def _(V, H):
    s = H.sqrt(V['rA'])
    s2 = H.sqrt(H.num(2))
    return H.wrap(H.le(3 * s / 2 + 1 - 3 * s2 / 2, V['R']))

@lemma('rk_l1_R', 'new', 'R rA l1', '2R <= rA l1')
def _(V, H): return H.le(2 * V['R'], V['rA'] * V['l1'])

@lemma('rk_m_R', 'new', 'R rA m', 'rA m >= 2 R^2')
def _(V, H): return H.le(2 * V['R'] * V['R'], V['rA'] * V['m'])

@lemma('l1_R_mu2', 'new', 'l1 R mu2', 'l1 <= R + mu2')
def _(V, H): return H.le(V['l1'], V['R'] + V['mu2'])

@lemma('mu2_rk', 'new', 'mu2 rA m', 'mu2 + rA <= 2m')
def _(V, H): return H.le(V['mu2'] + V['rA'], 2 * V['m'])

@lemma('mined_12', 'new', 'mu2 l2', 'mu2^2 >= 4 l2 + 1')
def _(V, H): return H.le(4 * V['l2'] + 1, V['mu2'] * V['mu2'])

@lemma('mined_13', 'new', 'mu1 l2', 'mu1^2 >= 4 l2 + 8')
def _(V, H): return H.le(4 * V['l2'] + 8, V['mu1'] * V['mu1'])

@lemma('mu1_l1sq', 'new', 'mu1 l1', 'mu1 <= l1^2 + 1')
def _(V, H): return H.le(V['mu1'], V['l1'] * V['l1'] + 1)

@lemma('mined_16', 'new', 'mu1 l1', 'sqrt(mu1) <= l1 + sqrt2 - 1')
def _(V, H):
    s = H.sqrt(V['mu1'])
    s2 = H.sqrt(H.num(2))
    return H.wrap(H.le(s, V['l1'] + s2 - 1))

@lemma('mined_8', 'new', 'mu1 l1', 'sqrt(mu1) <= l1^2/4 + 5/4')
def _(V, H):
    s = H.sqrt(V['mu1'])
    return H.wrap(H.le(s, V['l1'] * V['l1'] / 4 + H.num(5, 4)))

@lemma('mined_6', 'new', 'R m', 'R^2 <= (m^2 + 2)/3')
def _(V, H): return H.le(3 * V['R'] * V['R'], V['m'] * V['m'] + 2)

@lemma('mined_19', 'new', 'l2 m', 'l2 <= (m-1)/3')
def _(V, H): return H.le(3 * V['l2'], V['m'] - 1)

# ============================ tier sqen: conditional on arXiv:2607.18031 ========================
@lemma('sqen_hong2', 'sqen', 'l1 l2 m n', 'l2 >= 0 -> l1^2 + l2^2 <= 2m - n + 1')
def _(V, H): return H.Implies(H.le(0, V['l2']), H.le(V['l1'] * V['l1'] + V['l2'] * V['l2'], 2 * V['m'] - V['n'] + 1))

@lemma('sqen_1a', 'sqen', 'l1 l2 m', '2m >= l1^2 + (l2+1)^2')
def _(V, H): return H.le(V['l1'] * V['l1'] + (V['l2'] + 1) * (V['l2'] + 1), 2 * V['m'])

@lemma('sqen_1b', 'sqen', 'l1 l2 m', 'm >= l1 (l2+1)')
def _(V, H): return H.le(V['l1'] * (V['l2'] + 1), V['m'])

@lemma('sqen_1', 'sqen', 'R l2', 'R >= l2 + 1')
def _(V, H): return H.le(V['l2'] + 1, V['R'])


BY_NAME = {L['name']: L for L in LEMMAS}


def z3_constraint(L, V):
    # lemma functions that introduce sqrt variables call H.wrap themselves
    H = Z3H(L['name'])
    c = L['fn'](V, H)
    assert not H.side or 'wrap' in L['fn'].__code__.co_names, L['name']
    return c


def num_check(L, rec):
    H = NumH()
    with np.errstate(all='ignore'):
        return np.broadcast_to(L['fn'](rec, H), rec['n'].shape)
