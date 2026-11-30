"""Generate model_checks.m: plug the points printed in the three sources into the models printed in
the same sources (LaTeX -> Magma by regex).  Run: python3 -I make_model_checks.py > model_checks.m"""
import re, sys

def eqs_from_tex(lines, offset):
    out = []
    joined = ' '.join(l.replace('&', ' ') for l in lines)
    if 'begin{align' in joined:
        joined = joined.split('begin{align', 1)[1].split('}', 1)[1]
    joined = joined.replace('$', '').replace('\\\\', ' ').replace('\\', ' ')
    joined = re.sub(r'(begin|end)\{align\*?\}', ' ', joined)
    parts = [p.strip().strip(',').strip('.').strip() for p in re.split(r'=\s*0', joined)]
    for l in parts:
        if not re.search(r'x_?\d', l):
            continue
        l = re.sub(r'(?<![_\[])x(\d)', r'x_\1', l)          # Balcik typo "x7^2"
        l = re.sub(r'x_(\d)', lambda m: 'x[%d]' % (int(m.group(1)) + offset), l)
        l = re.sub(r'(\d)\s*x\[', r'\1*x[', l)
        l = re.sub(r'\]\s*x\[', r']*x[', l)
        l = l.replace(' ', '')
        assert re.fullmatch(r'[0-9x\[\]\*\^\+\-/]+', l), l
        out.append(l)
    return out

def block(path, start_pat, end_pat):
    txt = open(path, encoding='utf-8', errors='replace').read().split('\n')
    i = next(k for k, l in enumerate(txt) if re.search(start_pat, l))
    j = next(k for k in range(i + 1, len(txt)) if re.search(end_pat, txt[k]))
    return txt[i:j]

def pt_conv(s):
    s = s.replace('\\left', '').replace('\\right', '').replace('$', '')
    s = re.sub(r'\\frac\{(\d+)\}\{(\d+)\}', r'(\1/\2)*', s)
    s = s.strip()
    if (s[0], s[-1]) in (('(', ')'), ('[', ']')):
        s = s[1:-1]
    s = s.replace(':', ',')
    s = re.sub(r'(\d)\s*w', r'\1*w', s)
    s = s.replace(' ', '')
    return '[' + s + ']'

out = ['SetColumns(0);', 'Q := Rationals();']
# ---- N = 77, Balcik
L = block('src_2111.11399/x/odd-torsion.tex', r'The model obtained for the modular curve', r'Genus of \$X_0\(77\)')
L = [l for l in L if re.search(r'x_\d', l) and '=' in l]
E = eqs_from_tex(L, 0)
assert len(E) == 10, len(E)
out.append('P<[x]> := PolynomialRing(Q, 7);')
out.append('F77 := [%s];' % ', '.join(E))
T = block('src_2111.11399/x/odd-torsion.tex', r'Name\s*&\s*\\ \$w\^2\$', r'end\{tabular\}')
for l in T:
    m = re.match(r'\s*\$P_(\d)\$\s*&\s*(-?\d+)\s*&\s*(.*?)\s*&\s*\\?[ \\]*(-?\d+)\s*&\s*(-?\d+)', l)
    if m:
        n, d, co, j, cm = m.groups()
        out.append('K<w> := QuadraticField(%s); c := %s; printf "MODEL 77 P_%s d=%s on_model=%%o j=%s cm=%s\\n", &and[Evaluate(f, c) eq 0 : f in F77];' % (d, pt_conv(co), n, d, j, cm))
# ---- N = 91, Vukorepa
L = block('src_2203.10672/x/IsogeniesQuadratic.tex', r'Model for \$X_0\(91\)', r'end\{align')
L = [l for l in L if re.search(r'x_\d', l) and '=' in l]
E = eqs_from_tex(L, 1)
assert len(E) == 10, len(E)
out.append('P<[x]> := PolynomialRing(Q, 7);')
out.append('F91 := [%s];' % ', '.join(E))
out.append('K<r13> := QuadraticField(13); alpha := (17 + 5*r13)/18; c := [(-8*alpha + 7)/5, (3*alpha - 7)/5, (-alpha + 9)/5, alpha, 1, 0, 0];')
out.append('printf "MODEL 91 P d=13 on_model=%o fixed_by_w91=%o not_rational=%o\\n", &and[Evaluate(f, c) eq 0 : f in F91], c eq [c[1],c[2],c[3],c[4],c[5],-c[6],-c[7]], not &and[a in Q : a in c];')
# cusps of the 91 model
out.append('cusps := [[1,0,0,0,0,1,0],[-1,0,0,0,0,1,0],[2,0,-1,-1,-1,1,1],[-2,0,1,1,1,1,1]]; printf "MODEL 91 cusps_on_model=%o\\n", &and[Evaluate(f, [Q!a : a in c]) eq 0 : f in F91, c in cusps];')
# ---- N = 125, 169, BNP v3
for N in (125, 169):
    L = block('src_2206.08891/x/mainv2.tex', r'Model for \$X_0\(%d\)' % N, r'end\{align')
    E = eqs_from_tex(L, 0)
    assert len(E) == 15, (N, len(E))
    out.append('P<[x]> := PolynomialRing(Q, 8);')
    out.append('F%d := [%s];' % (N, ', '.join(E)))
    T = block('src_2206.08891/x/mainv2.tex', r'begin\{tabular\}\{ccccc\}', r'end\{tabular\}') if N == 125 else \
        block('src_2206.08891/x/mainv2.tex', r'label\{tab:quad_169\}', r'end\{tabular\}')
    for l in T:
        m = re.match(r'\s*\$P_(\d)\$\s*&\s*\$(-?\d+)\$\s*&\s*\$(.*?)\$\s*&\s*\$(.*?)\$\s*&\s*\$?\s*([-\w]+)\s*\$?', l)
        if m:
            n, d, co, j, cm = m.groups()
            out.append('K<w> := QuadraticField(%s); c := %s; printf "MODEL %d P_%s d=%s on_model=%%o j=%s cm=%s\\n", &and[Evaluate(f, c) eq 0 : f in F%d];' % (d, pt_conv(co), N, n, d, j.replace('\\', ''), cm, N))
# sanity of the transcribed models: the cusps printed in the sources lie on them; the models are curves
out.append('printf "MODEL 77 neqs=%o cusps_on_model=%o\\n", #F77, &and[Evaluate(f, [Q!a : a in c]) eq 0 : f in F77, c in [[1,0,0,0,0,0,0],[1/2,1/2,1/2,1/2,1/2,1,0],[5,3,3,2,2,2,1],[5,3,3,2,2,9,1]]];')
out.append('printf "MODEL 125 neqs=%o cusps_on_model=%o\\n", #F125, &and[Evaluate(f, [Q!a : a in c]) eq 0 : f in F125, c in [[1,0,0,0,0,0,1,0],[-1,0,0,0,0,0,1,0]]];')
out.append('printf "MODEL 169 neqs=%o cusps_on_model=%o\\n", #F169, &and[Evaluate(f, [Q!a : a in c]) eq 0 : f in F169, c in [[1,0,0,0,0,1,0,0],[-1,0,0,0,0,1,0,0]]];')
out.append('for t in [* <77, F77, 7>, <91, F91, 7>, <125, F125, 8>, <169, F169, 8> *] do PP := ProjectiveSpace(Q, t[3] - 1); C := Scheme(PP, [Evaluate(f, [PP.i : i in [1..t[3]]]) : f in t[2]]); printf "MODEL %o dim=%o\\n", t[1], Dimension(C); end for;')
out.append('quit;')
print('\n'.join(out))
