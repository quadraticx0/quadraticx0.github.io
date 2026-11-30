"""Extract the point tables of Box, "Quadratic points on modular curves with infinite Mordell-Weil group"
(arXiv:1906.05206v3) from its LaTeX source, and check them.

Usage: python3 -I extract_box.py <path to Quad_pts_v3.tex> <output dir>

Writes
  <out>/tables_raw.tsv  one row per table row: N, name, theta^2, coordinates (LaTeX), j (LaTeX), CM, Q-curve column,
                        and the parsed j = a + b*theta (theta^2 = d)
  <out>/points_paper.m  Magma include file with the printed models, coordinates and j-invariants
and prints, for every point, whether its printed coordinates satisfy the printed model equations
(exact arithmetic in Q(theta)).  The LaTeX is treated as data: expressions are parsed with ast, only
numbers, the variables and + - * / ^ are accepted.
"""
import ast
import re
import sys
from fractions import Fraction


class QE:
    """a + b*t with t^2 = d, a, b in Q."""
    d = None

    def __init__(self, a, b=0):
        self.a, self.b = Fraction(a), Fraction(b)

    @staticmethod
    def lift(x):
        return x if isinstance(x, QE) else QE(x)

    def __add__(self, o):
        o = QE.lift(o)
        return QE(self.a + o.a, self.b + o.b)
    __radd__ = __add__

    def __neg__(self):
        return QE(-self.a, -self.b)

    def __sub__(self, o):
        return self + (-QE.lift(o))

    def __rsub__(self, o):
        return QE.lift(o) - self

    def __mul__(self, o):
        o = QE.lift(o)
        return QE(self.a * o.a + QE.d * self.b * o.b, self.a * o.b + self.b * o.a)
    __rmul__ = __mul__

    def inv(self):
        n = self.a * self.a - QE.d * self.b * self.b
        assert n != 0
        return QE(self.a / n, -self.b / n)

    def __truediv__(self, o):
        return self * QE.lift(o).inv()

    def __rtruediv__(self, o):
        return QE.lift(o) * self.inv()

    def __pow__(self, k):
        r = QE(1)
        for _ in range(k):
            r = r * self
        return r

    def iszero(self):
        return self.a == 0 and self.b == 0

    def __repr__(self):
        return '(%s)+(%s)*t' % (self.a, self.b)


def ev(expr, env):
    """Evaluate an arithmetic expression (numbers, names in env, + - * / ** unary -) safely."""
    tree = ast.parse(expr, mode='eval')

    def go(n):
        if isinstance(n, ast.Expression):
            return go(n.body)
        if isinstance(n, ast.Constant) and isinstance(n.value, int):
            return Fraction(n.value)
        if isinstance(n, ast.Name):
            return env[n.id]
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, (ast.USub, ast.UAdd)):
            v = go(n.operand)
            return -v if isinstance(n.op, ast.USub) else v
        if isinstance(n, ast.BinOp):
            l, r = go(n.left), go(n.right)
            if isinstance(n.op, ast.Add):
                return l + r
            if isinstance(n.op, ast.Sub):
                return l - r
            if isinstance(n.op, ast.Mult):
                return l * r
            if isinstance(n.op, ast.Div):
                return l / r
            if isinstance(n.op, ast.Pow):
                assert isinstance(n.right, ast.Constant)
                return l ** int(n.right.value)
        raise ValueError('bad node %s in %r' % (ast.dump(n), expr))
    return go(tree)


def delatex(s):
    """LaTeX arithmetic -> python syntax (T = theta, x0.. = variables)."""
    s = s.strip()
    m = re.match(r'^\\(tiny|small)\s*\{(.*)\}$', s, re.S)
    if m:
        s = m.group(2)
    s = re.sub(r'x\s*_\s*(\d)', r'x_\1', s)
    s = s.replace('\\left', '').replace('\\right', '')
    for cmd in ('\\tiny', '\\small', '\\substack', '\\quad', '\\;', '\\,', '&', '$'):
        s = s.replace(cmd, '')
    s = s.replace('\\\\', ' ')
    s = re.sub(r'\\frac\s*\{([^{}]*)\}\s*\{([^{}]*)\}', r'((\1)/(\2))', s)
    s = re.sub(r'\\frac\s*(\d)(\d)', r'((\1)/(\2))', s)
    s = s.replace('\\theta', ' T ')
    s = s.replace('{', '(').replace('}', ')')
    s = re.sub(r'x_(\d)', r' x\1 ', s)
    s = s.replace('^', '**')
    s = re.sub(r'\s+', ' ', s).strip()
    # implicit multiplication: between ) or number or name, and ( or name
    s = re.sub(r'(\)|\d|T|x\d)\s*(?=\(|T\b|x\d)', r'\1*', s)
    s = re.sub(r'\*\*\*', '**', s)
    return s


TEX = open(sys.argv[1], encoding='utf-8').read()
OUT = sys.argv[2]

# ---------------- models ----------------
def section(N):
    m = re.search(r'\\subsection\{\$X_0\(%d\)\$\}(.*?)(?=\\subsection|\\section)' % N, TEX, re.S)
    return m.group(1)


def model_eqns(N):
    sec = section(N)
    m = re.search(r'\\begin\{align\*\}(.*?)\\end\{align\*\}', sec, re.S)
    body = m.group(1)
    eqs = []
    for part in re.split(r'=\s*0\s*,?', body):
        part = part.strip().strip(',').strip('\\').strip().strip('.').strip()
        if part:
            eqs.append(delatex(part))
    return eqs


tables = {}
for N in (43, 57, 67, 73):
    sec = section(N)
    m = re.search(r'\\begin\{tabular\}\{[^}]*\}(.*?)\\end\{tabular\}', sec, re.S)
    body = m.group(1)
    # split rows at \\ outside braces
    rows, depth, cur, i = [], 0, '', 0
    while i < len(body):
        c = body[i]
        if c == '{':
            depth += 1
        elif c == '}':
            depth -= 1
        if depth == 0 and body.startswith('\\\\', i):
            rows.append(cur)
            cur = ''
            i += 2
            m2 = re.match(r'\s*\[[^\]]*\]', body[i:])
            if m2:
                i += m2.end()
            continue
        cur += c
        i += 1
    rows.append(cur)
    rows = [r.replace('\\hline', '').strip() for r in rows]
    rows = [r for r in rows if r and not r.startswith('Name')]
    out = []
    for r in rows:
        r = r.replace('\\hline', '').strip()
        cells = [c.strip() for c in r.split('&')]
        assert len(cells) == 6, (N, cells)
        out.append(cells)
    tables[N] = out

class Poly:
    """Polynomial in x0..x4 with Fraction coefficients, as {exponent tuple: coeff}."""
    NV = 5

    def __init__(self, terms=None):
        self.t = {k: v for k, v in (terms or {}).items() if v != 0}

    @staticmethod
    def lift(x):
        if isinstance(x, Poly):
            return x
        return Poly({(0,) * Poly.NV: Fraction(x)})

    @staticmethod
    def var(i):
        e = [0] * Poly.NV
        e[i] = 1
        return Poly({tuple(e): Fraction(1)})

    def __add__(self, o):
        o = Poly.lift(o)
        r = dict(self.t)
        for k, v in o.t.items():
            r[k] = r.get(k, 0) + v
        return Poly(r)
    __radd__ = __add__

    def __neg__(self):
        return Poly({k: -v for k, v in self.t.items()})

    def __sub__(self, o):
        return self + (-Poly.lift(o))

    def __rsub__(self, o):
        return Poly.lift(o) - self

    def __mul__(self, o):
        o = Poly.lift(o)
        r = {}
        for k1, v1 in self.t.items():
            for k2, v2 in o.t.items():
                k = tuple(a + b for a, b in zip(k1, k2))
                r[k] = r.get(k, 0) + v1 * v2
        return Poly(r)
    __rmul__ = __mul__

    def __truediv__(self, o):
        assert not isinstance(o, Poly)
        return self * (1 / Fraction(o))

    def __pow__(self, k):
        r = Poly.lift(1)
        for _ in range(k):
            r = r * self
        return r


def q4(v):
    v = QE.lift(v)
    return '[%d,%d,%d,%d]' % (v.a.numerator, v.a.denominator, v.b.numerator, v.b.denominator)


raw = open(OUT + '/tables_raw.tsv', 'w', encoding='utf-8')
raw.write('N\tname\ttheta2\tcoords_latex\tj_latex\tcm\tqcurve\tj_a\tj_b\tcoords_parsed\ton_printed_model\n')
mag = open(OUT + '/points_paper.m', 'w', encoding='utf-8')
mag.write('// generated by extract_box.py from arXiv:1906.05206v3 (Quad_pts_v3.tex); integer data only\n')
mag.write('// MODEL[N] = printed equations, each a list of <num, den, exponents>;\n')
mag.write('// PAPER[N] = table rows <name, theta^2 (0 for a rational point), coords [an,ad,bn,bd] (= an/ad + bn/bd*theta), j, CM, Q-curve>\n')
mag.write('PAPER := AssociativeArray();\n')
mag.write('MODEL := AssociativeArray();\n')

for N in (43, 53, 61, 57, 65, 67, 73):
    eqs = model_eqns(N)
    nv = 3 if N == 43 else (4 if N in (53, 61) else 5)
    envp = {'x%d' % i: Poly.var(i) for i in range(5)}
    polys = []
    for e in eqs:
        P = Poly.lift(ev(e, envp))
        assert all(sum(k) == sum(next(iter(P.t))) for k in P.t), (N, e)  # homogeneous
        assert all(k[i] == 0 for k in P.t for i in range(nv, 5))
        polys.append('[ ' + ', '.join('<%d, %d, %s>' % (v.numerator, v.denominator, list(k[:nv]))
                                      for k, v in sorted(P.t.items(), reverse=True)) + ' ]')
    mag.write('MODEL[%d] := [ %s ];\n' % (N, ',\n  '.join(polys)))

for N, rows in tables.items():
    eqs = model_eqns(N)
    mag.write('PAPER[%d] := [* *];\n' % N)
    for name, t2, coords, jtex, cm, qc in rows:
        name_c = re.sub(r'[\$\{\}]', '', name)
        cm_c = cm.strip()
        qc_c = re.sub(r'[\$\{\}]', '', qc).replace('w_', 'w').replace(' ', '')
        if t2.strip() == '-':
            d = None
            QE.d = 1
        else:
            d = int(t2)
            QE.d = d
        env = {'T': QE(0, 1)}
        jexpr = delatex(jtex)
        jval = QE.lift(ev(jexpr, env))
        if d is None:
            assert jval.b == 0
        cs = delatex(coords).strip()
        assert cs.startswith('(') and cs.endswith(')'), cs
        parts = [p.strip() for p in cs[1:-1].split(':')]
        vals = [QE.lift(ev(p, env)) for p in parts]
        nvar = len([v for v in ('x0', 'x1', 'x2', 'x3', 'x4') if any(v in e for e in eqs)])
        onmodel = None
        if len(vals) == nvar:
            envx = {'x%d' % i: vals[i] for i in range(nvar)}
            onmodel = all(QE.lift(ev(e, envx)).iszero() for e in eqs)
        print('N=%d %-6s d=%-5s ncoords=%d nvars=%d on_printed_model=%s j=%s' %
              (N, name_c, d, len(vals), nvar, onmodel, jval))
        cells = [str(N), name_c, t2.strip(), coords, jtex, cm_c, qc_c, str(jval.a), str(jval.b),
                 ' : '.join('%s+%s*t' % (v.a, v.b) for v in vals), str(onmodel)]
        raw.write('\t'.join(re.sub(r'\s+', ' ', c) for c in cells) + '\n')
        mag.write('Append(~PAPER[%d], <"%s", %d, [ %s ], %s, "%s", "%s">);\n' %
                  (N, name_c, d if d is not None else 0, ', '.join(q4(v) for v in vals), q4(jval), cm_c, qc_c))
raw.close()
mag.close()
