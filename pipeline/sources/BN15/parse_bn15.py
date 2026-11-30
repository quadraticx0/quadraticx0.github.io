#!/usr/bin/env python3
"""Parse the exceptional-point tables of Bruin--Najman (arXiv:1406.0655v7, qcurveisogeny.tex).

Usage: python3 -I parse_bn15.py arxiv_src_v7/qcurveisogeny.tex
Writes, next to this script:
  raw_tables.tsv  -- one line per table row: N, genus, hyperelliptic involution, point, d, x, y (as printed), CM
  models.tsv      -- N, h, f of the printed model y^2 + h(x) y = f(x)
  jcheck.m        -- Magma script: compares the printed model with SmallModularCurve(N), checks every point
                     lies on it, computes j with jInvariant(P, N) and the CM discriminant.
The coordinates are converted from LaTeX to Magma syntax mechanically; '\\frac A B' takes single tokens
(a digit or a {group}) as in TeX, EXCEPT that '\\frac 1 32(' is read as 1/32 (see notes.md: under TeX rules
it would typeset as (1/3)*2(...), but the published version prints 1/32, and only 1/32 lies on the curve).
"""
import re, sys, os

HERE = os.path.dirname(os.path.abspath(__file__))


def tex_to_magma(e):
    e = e.strip()
    # the one known case of a two-digit denominator written without braces
    e = re.sub(r'\\frac\s*1\s*32\s*\(', r'(1/32)*(', e)
    e = re.sub(r'\\frac\s*(\{[^{}]*\}|\d)\s*(\{[^{}]*\}|\d)',
               lambda m: '(%s/%s)*' % (m.group(1).strip('{}').strip(), m.group(2).strip('{}').strip()), e)
    e = e.replace(' ', '')
    e = re.sub(r'\*(?=[+\-,)]|$)', '', e)          # stray '*' (e.g. '\frac 1 2' alone) -- should not occur
    e = re.sub(r'(\d)w', r'\1*w', e)
    e = re.sub(r'\)w', r')*w', e)
    e = re.sub(r'(\d)\(', r'\1*(', e)
    e = re.sub(r'\)\(', r')*(', e)
    assert re.fullmatch(r'[0-9w+\-*/()]+', e), e
    return e


def poly_to_magma(e):
    e = e.replace('{', '').replace('}', '').replace(' ', '')
    if not e:
        return '0'
    e = re.sub(r'(\d)x', r'\1*x', e)
    assert re.fullmatch(r'[0-9x+\-*^]+', e), e
    return e if e else '0'


def split_pair(s):
    depth = 0
    for i, ch in enumerate(s):
        if ch == '(':
            depth += 1
        elif ch == ')':
            depth -= 1
        elif ch == ',' and depth == 0:
            return s[:i], s[i + 1:]
    raise ValueError(s)


def main():
    tex = open(sys.argv[1], encoding='utf-8').read()
    sec = tex[tex.index('\\section{Exceptional points}'):tex.index('\\begin{thebibliography}')]
    rows, models = [], []
    for m in re.finditer(r'\\begin\{table\}(.*?)\\end\{table\}', sec, re.S):
        t = m.group(1)
        N = int(re.search(r'\\caption\{\$X_0\((\d+)\)\$\}', t).group(1))
        g = int(re.search(r'Genus:\s*(\d+)', t).group(1))
        hyp = re.search(r'Hyperelliptic involution:\s*(.*?)\n', t).group(1).strip()
        model = t[t.index('Model:') + 6:t.index('Genus:')]
        model = re.sub(r'\\begin\{aligned\}|\\end\{aligned\}|\\qquad|\\\\|&|\$', ' ', model)
        model = re.sub(r'\s+', ' ', model).strip()
        mm = re.fullmatch(r'y\^2\s*(?:\+\s*\((.*?)\)\s*y)?\s*=\s*(.*)', model)
        h = poly_to_magma(mm.group(1) or '')
        f = poly_to_magma(mm.group(2))
        models.append((N, g, hyp, h, f))
        tabs = re.findall(r'\\begin\{tabular\}\{cccc\}(.*?)\\end\{tabular\}', t, re.S)
        if not tabs:
            assert 'No exceptional points' in t, N
            rows.append((N, g, hyp, '-', '', '', '', '', '', ''))
            continue
        body = tabs[0]
        body = '\n'.join(l for l in body.split('\n') if not l.strip().startswith('%'))
        body = body.split('\\hline', 1)[1]
        for r in body.split('\\\\'):
            r = ' '.join(r.split())
            if not r:
                continue
            c = [x.strip() for x in r.split('&')]
            assert len(c) == 4, c
            name = c[0].strip('$')
            d = int(c[1].strip('$'))
            coords = c[2].strip('$').replace('\\left(', '').replace('\\right)', '').strip()
            xs, ys = split_pair(coords)
            rows.append((N, g, hyp, name, d, xs.strip(), ys.strip(), tex_to_magma(xs), tex_to_magma(ys),
                         c[3].strip('$')))
    with open(os.path.join(HERE, 'raw_tables.tsv'), 'w') as out:
        out.write('N\tgenus\thyp_inv\tpoint\td\tx_tex\ty_tex\tx_magma\ty_magma\tcm_printed\n')
        for r in rows:
            out.write('\t'.join(map(str, r)) + '\n')
    with open(os.path.join(HERE, 'models.tsv'), 'w') as out:
        out.write('N\tgenus\thyp_inv\th\tf\n')
        for r in models:
            out.write('\t'.join(map(str, r)) + '\n')
    # Magma script
    L = ['SetColumns(0);', 'Q := Rationals();', 'Px<x> := PolynomialRing(Q);']
    for (N, g, hyp, h, f) in models:
        L.append('// ---- N = %d' % N)
        L.append('C := SmallModularCurve(%d);' % N)
        L.append('fM, hM := HyperellipticPolynomials(C);')
        L.append('hP := Px!(%s); fP := Px!(%s);' % (h, f))
        L.append('printf "MODEL N=%%o same=%%o genus=%%o\\n", %d, (fM eq fP) and (hM eq hP), Genus(C);' % N)
        L.append('if not ((fM eq fP) and (hM eq hP)) then printf "MAGMAMODEL N=%%o h=%%o f=%%o\\n", %d, hM, fM; end if;' % N)
        for r in rows:
            if r[0] != N or r[3] == '-':
                continue
            _, _, _, name, d, _, _, xm, ym, cm = r
            L.append('K<w> := QuadraticField(%d); CK := ChangeRing(C, K);' % d)
            L.append('xx := K!(%s); yy := K!(%s);' % (xm, ym))
            L.append('on := IsPoint(CK, [xx, yy, 1]);')
            L.append('if on then P := CK![xx, yy, 1]; j := jInvariant(P, %d); '
                     'E := EllipticCurveWithjInvariant(j); cmb, D := HasComplexMultiplication(E); '
                     'if not cmb then D := 0; end if; '
                     'printf "PT N=%%o name=%%o d=%%o on=%%o xrat=%%o j=%%o jseq=%%o jmin=%%o cm=%%o cmprinted=%%o\\n", '
                     '%d, "%s", %d, on, xx in Q, j, Eltseq(j), MinimalPolynomial(j), D, "%s"; '
                     'else printf "PT N=%%o name=%%o d=%%o on=false\\n", %d, "%s", %d; end if;'
                     % (N, N, name, d, cm, N, name, d))
    L.append('print "SEARCH_DONE";')
    L.append('quit;')
    open(os.path.join(HERE, 'jcheck.m'), 'w').write('\n'.join(L) + '\n')


if __name__ == '__main__':
    main()
