"""Own re-implementation of the reduction "conjecture -> real arithmetic" (semantics taken from
the archive's lang.py / prove.py / evalnum.py, read as text).

Prefix language: '<= A B' with binary + - * / ^, unary log sqrt, constants 1 2, atoms
  rank Adj -> rA          rank laplac Adj -> n-1 (connected)   sum eigen Adj -> 0 (trace A)
  sum eigen laplac Adj -> 2m                large eigen Adj -> l1   large-2 eigen Adj -> l2
  large eigen laplac Adj -> mu1             large-2 eigen laplac Adj -> mu2
  IndRand Adj -> R   rad Adj -> rad   dia Adj -> dia
  max-v Adj f(v): max over vertices; degree v, temp v = deg v/(n - deg v)
  max-v-u Adj f(u,v): max over ordered adjacent pairs; weight u v = 1/sqrt(deg u deg v)

A conjecture L <= R is PROVED when  lemmas & definitional side facts & (some subterm undefined
or L > R)  is unsat. Encodings (all exact or sound over-approximations of the true relation):
  sqrt t  -> s >= 0, s^2 = t (when t >= 0; t >= 0 is a proof obligation)
  a / b   -> q b = a (when b != 0; obligation b != 0)
  a ^ k   (k constant integer, |k| <= 12) -> repeated product (k < 0: q * a^|k| = 1, oblig a != 0)
  a ^ 1/2 -> sqrt
  log t, a ^ b (b non-integer or non-constant): fresh variables with valid axioms only:
     log: t-1 >= y >= 1 - 1/t, y <= t/e (3679/10000 > 1/e), sign of y = sign of t-1,
          y(t+1) >= 2(t-1) for t >= 1 and <= for t <= 1, monotone between any two logs,
          log(sqrt x) = log(x)/2
     pow: p > 0, log p = b log a, p >= 1 + y + y^2/2 + y^3/6 (y = log p; e^y >= T3(y) for all y),
          Bernoulli: p >= 1 + b(a-1) if b >= 1 or b <= 0, p <= 1 + b(a-1) if 0 <= b <= 1;
          obligation a > 0 or (a = 0 and b > 0) (then p = 0)
  constant sub-expressions also get rigorous interval bounds (mpmath interval arithmetic, 200 bits)
  max-v: M = f(x) for a witness degree x in [d, D]; M >= f(D), M >= f(d)
  max-v-u: M = f(x, y) for witnesses x, y in [d, D]; M >= f(D, z), M >= f(z, D), z in [d, D]
"""
import fractions
import math
import mpmath
import z3

iv = mpmath.iv
iv.prec = 200
BINARY = {'+', '-', '*', '/', '^'}
INT_ATOMS = ['n', 'm', 'rA', 'rad', 'dia', 'D', 'd']
ALL_VARS = ['n', 'm', 'rA', 'l1', 'l2', 'mu1', 'mu2', 'R', 'rad', 'dia', 'D', 'd']


class ParseError(Exception):
    pass


def parse(s):
    toks = s.split()
    pos = 0

    def take():
        nonlocal pos
        if pos >= len(toks):
            raise ParseError('eof')
        t = toks[pos]
        pos += 1
        return t

    def expect(t):
        if take() != t:
            raise ParseError(f'expected {t}')

    def matrix():
        t = take()
        if t == 'Adj':
            return 'A'
        if t == 'laplac':
            expect('Adj')
            return 'L'
        raise ParseError('matrix')

    def vert():
        t = take()
        if t not in ('u', 'v'):
            raise ParseError('vertex')
        return t

    def expr():
        t = take()
        if t in BINARY:
            a = expr()
            b = expr()
            return (t, a, b)
        if t in ('log', 'sqrt'):
            return (t, expr())
        if t in ('1', '2'):
            return ('const', int(t))
        if t == 'rank':
            return ('atom', 'rA' if matrix() == 'A' else 'rL')
        if t in ('large', 'large-2', 'sum'):
            expect('eigen')
            M = matrix()
            return ('atom', {('large', 'A'): 'l1', ('large-2', 'A'): 'l2', ('large', 'L'): 'mu1',
                             ('large-2', 'L'): 'mu2', ('sum', 'A'): 'sA', ('sum', 'L'): 'sL'}[(t, M)])
        if t in ('IndRand', 'rad', 'dia'):
            expect('Adj')
            return ('atom', {'IndRand': 'R', 'rad': 'rad', 'dia': 'dia'}[t])
        if t == 'max-v':
            expect('Adj')
            return ('maxv', expr())
        if t == 'max-v-u':
            expect('Adj')
            return ('maxe', expr())
        if t in ('degree', 'temp'):
            return ('atom', ('deg_' if t == 'degree' else 'temp_') + vert())
        if t == 'weight':
            a, b = vert(), vert()
            if {a, b} != {'u', 'v'}:
                raise ParseError('weight of non-edge')
            return ('atom', 'w_uv')
        raise ParseError(f'unknown token {t}')

    expect('<=')
    a = expr()
    b = expr()
    if pos != len(toks):
        raise ParseError('trailing')
    return ('<=', a, b)


def atoms(e, acc=None):
    acc = set() if acc is None else acc
    if e[0] == 'atom':
        acc.add(e[1])
    elif e[0] != 'const':
        for c in e[1:]:
            atoms(c, acc)
    return acc


def has_binder(e):
    if e[0] in ('maxv', 'maxe'):
        return True
    if e[0] in ('atom', 'const'):
        return False
    return any(has_binder(c) for c in e[1:])


def binder_ok(e, ctx=None):
    """local atoms must sit under the right binder; no nested binders."""
    t = e[0]
    if t == 'atom':
        a = e[1]
        if a in ('deg_v', 'temp_v'):
            return ctx in ('v', 'e')
        if a in ('deg_u', 'temp_u', 'w_uv'):
            return ctx == 'e'
        return True
    if t == 'const':
        return True
    if t in ('maxv', 'maxe'):
        return ctx is None and binder_ok(e[1], 'v' if t == 'maxv' else 'e')
    return all(binder_ok(c, ctx) for c in e[1:])


def is_const(e):
    return not atoms(e) and not has_binder(e)


def exact_const(e):
    t = e[0]
    if t == 'const':
        return fractions.Fraction(e[1])
    if t in ('+', '-', '*', '/'):
        a, b = exact_const(e[1]), exact_const(e[2])
        if a is None or b is None:
            return None
        if t == '+':
            return a + b
        if t == '-':
            return a - b
        if t == '*':
            return a * b
        return a / b if b != 0 else None
    if t == '^':
        a, b = exact_const(e[1]), exact_const(e[2])
        if a is None or b is None or b.denominator != 1 or abs(b) > 64:
            return None
        if a == 0 and b <= 0:
            return None
        return a ** int(b)
    if t == 'log':
        a = exact_const(e[1])
        return fractions.Fraction(0) if a == 1 else None
    if t == 'sqrt':
        a = exact_const(e[1])
        if a is None or a < 0:
            return None
        p, q = math.isqrt(a.numerator), math.isqrt(a.denominator)
        if p * p == a.numerator and q * q == a.denominator:
            return fractions.Fraction(p, q)
        return None
    return None


class Undefined(Exception):
    pass


class Ambiguous(Exception):
    pass


def const_interval(e):
    t = e[0]
    if t == 'const':
        return iv.mpf(e[1])
    if t in ('log', 'sqrt'):
        x = const_interval(e[1])
        if t == 'log':
            if x.b <= 0:
                raise Undefined
            if x.a <= 0:
                raise Ambiguous
            return iv.log(x)
        if x.b < 0:
            raise Undefined
        if x.a < 0:
            raise Ambiguous
        return iv.sqrt(x)
    x = const_interval(e[1])
    y = const_interval(e[2])
    if t == '+':
        return x + y
    if t == '-':
        return x - y
    if t == '*':
        return x * y
    if t == '/':
        if y.a <= 0 <= y.b:
            raise Ambiguous
        return x / y
    if t == '^':
        if x.a > 0:
            return iv.exp(y * iv.log(x))
        raise Ambiguous
    raise ValueError(t)


def Q(fr):
    return z3.RealVal(f'{fr.numerator}/{fr.denominator}')


def raw_to_frac(t):
    """exact rational value of a raw mpmath mpf tuple (sign, man, exp, bc)."""
    sign, man, exp, bc = t
    if man == 0 and exp != 0:
        raise ValueError('special value')      # inf / nan
    v = fractions.Fraction(man) * (fractions.Fraction(2) ** exp)
    return -v if sign else v


def interval_bounds(I):
    lo, hi = I._mpi_
    a, b = raw_to_frac(lo), raw_to_frac(hi)
    assert a <= b
    return a, b


def has_transcendental(e):
    if e[0] == 'log':
        return True
    if e[0] == '^':
        ex = e[2]
        fr = exact_const(ex) if is_const(ex) else None
        if not (fr is not None and (fr.denominator == 1 and abs(fr) <= 12 or fr == fractions.Fraction(1, 2))):
            return True
    return e[0] not in ('atom', 'const') and any(has_transcendental(c) for c in e[1:])


class Encoder:
    def __init__(self, V, ints=False):
        self.V = V
        self.ints = ints
        self.side = []
        self.oblig = []
        self.logs = []
        self.k = 0
        self.cache = {}
        self.transcendental = False

    def fresh(self, p, integer=False):
        self.k += 1
        if integer and self.ints:
            return z3.ToReal(z3.Int(f'{p}{self.k}'))
        return z3.Real(f'{p}{self.k}')

    def log_of(self, t):
        y = self.fresh('lg')
        g = t > 0
        self.side.append(z3.Implies(g, z3.And(
            y <= t - 1, y * t >= t - 1, y <= t * z3.RealVal('3679/10000'),
            (t >= 1) == (y >= 0), (t > 1) == (y > 0), (t == 1) == (y == 0),
            z3.Implies(t >= 1, y * (t + 1) >= 2 * (t - 1)),
            z3.Implies(t <= 1, y * (t + 1) <= 2 * (t - 1)))))
        for (t2, y2) in self.logs:
            self.side.append(z3.Implies(z3.And(g, t2 > 0), z3.And((t <= t2) == (y <= y2), (t < t2) == (y < y2))))
        self.logs.append((t, y))
        return y

    def enc(self, e, env):
        key = (e, tuple(sorted((k, str(v)) for k, v in env.items())))
        if key in self.cache:
            return self.cache[key]
        r = self._enc(e, env)
        if is_const(e) and exact_const(e) is None:
            try:
                lo, hi = interval_bounds(const_interval(e))
                self.side.append(z3.And(r >= Q(lo), r <= Q(hi)))
            except Undefined:
                self.oblig.append(z3.BoolVal(False))
            except (Ambiguous, ZeroDivisionError, OverflowError, ValueError):
                pass
        self.cache[key] = r
        return r

    def _enc(self, e, env):
        V = self.V
        t = e[0]
        if t == 'const':
            return z3.RealVal(e[1])
        if is_const(e):
            fr = exact_const(e)
            if fr is not None:
                return Q(fr)
        if t == 'atom':
            a = e[1]
            if a == 'rL':
                return V['n'] - 1
            if a == 'sL':
                return 2 * V['m']
            if a == 'sA':
                return z3.RealVal(0)
            if a in V:
                return V[a]
            return env[a]
        if t in ('maxv', 'maxe'):
            return self.enc_max(e, env)
        if t == 'sqrt':
            x = self.enc(e[1], env)
            s = self.fresh('sq')
            self.oblig.append(x >= 0)
            self.side.append(z3.Implies(x >= 0, z3.And(s >= 0, s * s == x)))
            if self.transcendental:
                lx, ls = self.log_of(x), self.log_of(s)
                self.side.append(z3.Implies(x > 0, 2 * ls == lx))
            return s
        if t == 'log':
            x = self.enc(e[1], env)
            self.oblig.append(x > 0)
            return self.log_of(x)
        a = self.enc(e[1], env)
        if t == '^':
            return self.enc_pow(e, a, env)
        b = self.enc(e[2], env)
        if t == '+':
            return a + b
        if t == '-':
            return a - b
        if t == '*':
            return a * b
        if t == '/':
            q = self.fresh('dv')
            self.oblig.append(b != 0)
            self.side.append(z3.Implies(b != 0, q * b == a))
            return q
        raise ValueError(t)

    def enc_pow(self, e, a, env):
        ex = e[2]
        if is_const(ex):
            fr = exact_const(ex)
            if fr is not None and fr.denominator == 1 and abs(fr) <= 12:
                k = int(fr)
                if k == 0:
                    # numpy: x**0 = 1 for every x (also 0 and nan-free values)
                    return z3.RealVal(1)
                p = a
                for _ in range(abs(k) - 1):
                    p = p * a
                if k > 0:
                    return p
                q = self.fresh('pw')
                self.oblig.append(a != 0)
                self.side.append(z3.Implies(a != 0, q * p == 1))
                return q
            if fr is not None and fr == fractions.Fraction(1, 2):
                return self.enc(('sqrt', e[1]), env)
        b = self.enc(ex, env)
        p = self.fresh('pw')
        pos = a > 0
        zero = z3.And(a == 0, b > 0)
        self.oblig.append(z3.Or(pos, zero))
        la = self.log_of(a)
        lp = self.log_of(p)
        one = z3.RealVal(1)
        y = lp
        taylor3 = one + y + y * y / 2 + y * y * y / 6
        self.side.append(z3.Implies(pos, z3.And(
            p > 0, lp == b * la, p >= taylor3,
            z3.Implies(b >= 1, p >= one + b * (a - 1)),
            z3.Implies(b <= 0, p >= one + b * (a - 1)),
            z3.Implies(z3.And(b >= 0, b <= 1), p <= one + b * (a - 1)))))
        self.side.append(z3.Implies(zero, p == 0))
        return p

    def enc_max(self, e, env):
        V = self.V
        body = e[1]
        M = self.fresh('mx')

        def at(**degs):
            env2 = dict(env)
            n = V['n']
            for key in ('v', 'u'):
                if key in degs:
                    env2['deg_' + key] = degs[key]
                    q = self.fresh('tp')
                    self.side.append(q * (n - degs[key]) == degs[key])   # n - deg >= 1
                    env2['temp_' + key] = q
            if 'u' in degs:
                w = self.fresh('w')
                self.side.append(z3.And(w > 0, w * w * degs['u'] * degs['v'] == 1))
                env2['w_uv'] = w
            return self.enc(body, env2)

        def wit():
            x = self.fresh('dg', integer=True)
            self.side.append(z3.And(V['d'] <= x, x <= V['D']))
            return x

        if e[0] == 'maxv':
            x = wit()
            self.side.append(M == at(v=x))
            self.side.append(M >= at(v=V['D']))
            self.side.append(M >= at(v=V['d']))
        else:
            x, y, z = wit(), wit(), wit()
            self.side.append(M == at(u=x, v=y))
            self.side.append(M >= at(u=V['D'], v=z))
            self.side.append(M >= at(u=z, v=V['D']))
        return M


def make_vars(ints):
    return {a: (z3.ToReal(z3.Int(a)) if ints and a in INT_ATOMS else z3.Real(a)) for a in ALL_VARS}


def visible_vars(f):
    vis = set()
    for a in atoms(f):
        if a == 'rL':
            vis.add('n')
        elif a == 'sL':
            vis.add('m')
        elif a == 'sA':
            pass
        elif a.startswith(('deg', 'temp', 'w_')):
            vis |= {'n', 'D', 'd'}
        else:
            vis.add(a)
    if has_binder(f):
        vis |= {'n', 'D', 'd'}
    return vis


def attempt(f, lemmas, constraint_of, ints=False, timeout=5000, rlimit=None):
    """lemmas: list of lemma dicts; constraint_of(L, V) -> z3 constraint.
    Returns ('proved', core) | ('sat', model) | ('unknown', reason)."""
    V = make_vars(ints)
    E = Encoder(V, ints)
    E.transcendental = has_transcendental(f)
    L = E.enc(f[1], {})
    R = E.enc(f[2], {})
    s = z3.SolverFor('QF_NRA') if not ints else z3.Solver()
    s.set('timeout', timeout)
    if rlimit:
        s.set('rlimit', rlimit)
    tracks = {}
    for c in E.side:
        s.add(c)
    for lm in lemmas:
        p = z3.Bool('L__' + lm['name'])
        tracks[str(p)] = lm['name']
        s.assert_and_track(constraint_of(lm, V), p)
    s.add(z3.Or(z3.Not(z3.And(*E.oblig)) if E.oblig else z3.BoolVal(False), L > R))
    r = s.check()
    if r == z3.unsat:
        return 'proved', sorted(tracks[str(c)] for c in s.unsat_core())
    if r == z3.sat:
        m = s.model()
        return 'sat', {k: str(m.eval(v, model_completion=True)) for k, v in V.items()}
    return 'unknown', s.reason_unknown()
