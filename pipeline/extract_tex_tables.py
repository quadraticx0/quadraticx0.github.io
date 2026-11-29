#!/usr/bin/env python3
"""Extract the point tables of a paper's LaTeX source into a TSV file.

Usage: python3 -I pipeline/extract_tex_tables.py SOURCE.tex SOURCE_KEY > pipeline/sources/KEY_tables.tsv

Reads the tables whose caption is "All non-cuspidal quadratic points on X_0(N)" and writes one line per
table row: source, N, genus, point name, field (d), j (as printed), CM (as printed), multiplicity (if the
table has such a column, else 1).  Levels with no points get one line with point name "-".
The TSV files in pipeline/sources/ are the provenance of the seed data; seed_import.py reads them.
"""
import re, sys

def clean(x):
    x = x.replace('\\begin{tiny}', '').replace('\\end{tiny}', '').replace('\\quad', '')
    x = re.sub(r'\\begin\{tabular\}\{(?:[^{}]|\{[^{}]*\})*\}|\\end\{tabular\}', '', x)
    x = x.replace('$', '').replace('\\left', '').replace('\\right', '')
    return re.sub(r'\s+', ' ', x).strip()

def field_d(cell):
    m = re.search(r'\\sqrt\{?(-?\d+)\}?', cell)
    return int(m.group(1))

def tables(path):
    s = open(path, encoding='utf-8').read()
    for m in re.finditer(r'\\begin\{table\}(.*?)\\end\{table\}', s, re.S):
        t = m.group(1)
        c = re.search(r'quadratic points on \\boldmath \$X_0\((\d+)\)\$', t)
        if not c:
            continue
        N = int(c.group(1))
        g = int(re.search(r'Genus:\s*\}?\s*(\d+)', t).group(1))
        rows = []
        for body in re.findall(r'\\midrule(.*?)\\bottomrule', t, re.S):
            # a long j-invariant may sit in a nested one-column tabular broken over two lines
            body = re.sub(r'\\begin\{tabular\}\{(?:[^{}]|\{[^{}]*\})*\}(.*?)\\end\{tabular\}',
                          lambda m: m.group(1).replace('\\\\', ' '), body, flags=re.S)
            for r in re.split(r'\\\\(?:\s*\[[^\]]*\])?', body):
                r = r.strip()
                if not r or r.startswith('%'):
                    continue
                rows.append([x.strip() for x in r.split('&')])
        yield N, g, rows

def main():
    path, key = sys.argv[1], sys.argv[2]
    print('\t'.join(['source', 'N', 'genus', 'point', 'd', 'j_printed', 'cm_printed', 'multiplicity']))
    for N, g, rows in tables(path):
        if not rows:
            print('\t'.join([key, str(N), str(g), '-', '', '', '', '0']))
        for r in rows:
            mult = clean(r[4]) if len(r) > 4 else '1'
            print('\t'.join([key, str(N), str(g), clean(r[0]), str(field_d(r[1])), clean(r[2]), clean(r[3]), mult]))

if __name__ == '__main__':
    main()
