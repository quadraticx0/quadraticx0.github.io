#!/usr/bin/env python3
"""Create data/points/*.json and data/levels/*.json from the source tables in pipeline/sources/.

Usage: python3 -I pipeline/seed_import.py [--force]

Each table row (one Galois orbit of points, or `multiplicity` of them) becomes one point file per
closed point.  Labels are N.d.x where Q(sqrt(d)) is the field of definition and x = a, b, c, ... runs
over the points of X_0(N) defined over that field, sorted by j-invariant (points with the same
j-invariant are consecutive, in the order of the source table).  Existing labels are never reused or
renumbered: the script refuses to overwrite data/points unless --force is given.
"""
import csv, json, os, re, string, sys
from collections import OrderedDict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'pipeline'))
from common import field_info, genus_X0, j_display, write_json  # noqa: E402
import knowledge  # noqa: E402

SOURCE_FILES = ['AKMNOV24_tables.tsv', 'NN26_tables.tsv', 'NN26-93_tables.tsv']


def parse_j(s, d):
    """'-5 \\sqrt{29} + 3' -> (3, -5): j = a + b*sqrt(d)."""
    s = s.replace(' ', '')
    a = b = 0
    for coef, root in re.findall(r'([+-]?\d+)(\\sqrt\{\d+\})?', s):
        if root:
            assert root == '\\sqrt{%d}' % d, (s, d)
            b += int(coef)
        else:
            a += int(coef)
    assert re.fullmatch(r'([+-]?\d+(\\sqrt\{\d+\})?)+', s), s
    return a, b


def rows():
    """The table rows, with knowledge.CORRECTIONS applied; each row gets a list of correction notes."""
    used = set()
    for fn in SOURCE_FILES:
        with open(os.path.join(ROOT, 'pipeline', 'sources', fn), encoding='utf-8') as f:
            for r in csv.DictReader(f, delimiter='\t'):
                r['corrections'] = []
                for i, c in enumerate(knowledge.CORRECTIONS):
                    if (c['source'], str(c['N']), c['point']) == (r['source'], r['N'], r['point']):
                        assert r[c['column']].replace(' ', '') == c['printed'], (c, r[c['column']])
                        r[c['column']] = c['corrected']
                        r['corrections'].append(OrderedDict([('column', c['column']), ('printed', c['printed']),
                                                             ('note', c['note'])]))
                        used.add(i)
                yield r
    assert used == set(range(len(knowledge.CORRECTIONS))), 'a correction matched no table row'


def main(force=False):
    pdir = os.path.join(ROOT, 'data', 'points')
    if os.listdir(pdir) and not force:
        sys.exit('data/points is not empty; refusing to relabel (use --force for the initial import only)')
    for fn in os.listdir(pdir):
        os.remove(os.path.join(pdir, fn))
    levels = OrderedDict()
    pts = []
    for r in rows():
        N, g = int(r['N']), int(r['genus'])
        assert genus_X0(N) == g, ('genus mismatch', N, g, genus_X0(N))
        src = r['source']
        assert knowledge.LEVELS[N]['source'] == src, (N, src)
        levels.setdefault(N, {'N': N, 'genus': g, 'source': src})
        if r['point'] == '-':
            continue
        d = int(r['d'])
        a, b = parse_j(r['j_printed'], d)
        cm = None if r['cm_printed'].upper() in ('NO', '') else int(r['cm_printed'])
        m = int(r['multiplicity'])
        for i in range(m):
            name = r['point']
            where = 'X_0(%d), %s' % (N, ('$%s$' % name) if name.startswith('P_') else name)
            if m > 1:
                where += ' (multiplicity %d)' % m
            pts.append({'N': N, 'd': d, 'a': a, 'b': b, 'cm_printed': cm, 'source': src, 'where': where,
                        'point_name': r['point'], 'copy': i + 1, 'copies': m, 'corrections': r['corrections']})
    # labels: per (N, d), groups by j up to conjugation, sorted by (|a|, a, |b|), then source order
    by_nd = OrderedDict()
    for p in pts:
        by_nd.setdefault((p['N'], p['d']), []).append(p)
    out = []
    for (N, d), lst in sorted(by_nd.items()):
        keyed = sorted(enumerate(lst), key=lambda t: (abs(t[1]['a']), t[1]['a'], abs(t[1]['b']), t[0]))
        for k, (_, p) in enumerate(keyed):
            letter = string.ascii_lowercase[k] if k < 26 else 'a' + string.ascii_lowercase[k - 26]
            label = '%d.%d.%s' % (N, d, letter)
            fi = field_info(d)
            same_j = [q for q in lst if q['a'] == p['a'] and abs(q['b']) == abs(p['b'])]
            rec = OrderedDict([
                ('label', label), ('N', N), ('genus', genus_X0(N)),
                ('field', fi),
                ('j', OrderedDict([('a', str(p['a'])), ('b', str(p['b'])), ('display', j_display(p['a'], p['b'], d))])),
                ('cm', p['cm_printed']),
                ('points_with_this_j', len(same_j)),
                ('isolated', True),
                ('isolation', knowledge.LEVELS[N]['isolation']),
                ('sources', [OrderedDict([('key', p['source']), ('where', p['where'])])]),
                ('verification', None),
            ])
            if p['corrections']:
                rec['corrections'] = p['corrections']
            out.append(rec)
    for rec in out:
        write_json(os.path.join(pdir, rec['label'] + '.json'), rec)
    for N, lv in levels.items():
        lv = OrderedDict(lv)
        lv['isolation'] = knowledge.LEVELS[N]['isolation']
        lv['complete'] = True
        write_json(os.path.join(ROOT, 'data', 'levels', '%d.json' % N), lv)
    print('wrote %d points on %d levels' % (len(out), len(levels)))


if __name__ == '__main__':
    main(force='--force' in sys.argv)
