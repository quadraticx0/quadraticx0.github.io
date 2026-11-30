#!/usr/bin/env python3
"""Add the levels of a staged source (pipeline/sources/<KEY>/points.tsv and levels.tsv) to data/.

Usage: python3 -I pipeline/import_source.py KEY

Only levels that are not on the site yet are added (the script refuses otherwise), so existing labels
never change.  Labels are N.d.x as in seed_import.py: per level and field, sorted by j-invariant, points
with the same j-invariant consecutive in the order of the source table.
points.tsv columns: source N genus point d a b cm multiplicity ref note  (j = a + b*sqrt(d), a, b rational)
"""
import csv, glob, os, string, sys
from collections import OrderedDict
from fractions import Fraction

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'pipeline'))
from common import field_info, genus_X0, j_display, write_json  # noqa: E402
import knowledge  # noqa: E402


def main(key):
    base = os.path.join(ROOT, 'pipeline', 'sources', key)
    with open(os.path.join(base, 'levels.tsv'), encoding='utf-8') as f:
        levels = list(csv.DictReader(f, delimiter='\t'))
    with open(os.path.join(base, 'points.tsv'), encoding='utf-8') as f:
        rows = list(csv.DictReader(f, delimiter='\t'))
    corr = {}
    cpath = os.path.join(base, 'corrections.tsv')
    if os.path.exists(cpath):
        with open(cpath, encoding='utf-8') as f:
            for c in csv.DictReader(f, delimiter='\t'):
                corr.setdefault((int(c['N']), c['point']), []).append(
                    OrderedDict([('column', c['column']), ('printed', c['printed']), ('note', c['note'])]))
    used = set()
    present = {int(os.path.basename(p)[:-5]) for p in glob.glob(os.path.join(ROOT, 'data', 'levels', '*.json'))}
    newN = {int(r['N']) for r in levels}
    clash = sorted(newN & present)
    if clash:
        sys.exit('levels already on the site: %s' % clash)
    pts = []
    for r in rows:
        N = int(r['N'])
        assert N in newN, (key, N)
        assert genus_X0(N) == int(r['genus']), ('genus', N)
        assert r['source'] in knowledge.SOURCES, (N, r['source'])   # a row may credit another source than its level
        m = int(r['multiplicity'])
        if r['point'] == '-' or m == 0:
            continue
        d = int(r['d'])
        a, b = Fraction(r['a']), Fraction(r['b'])
        cm = None if r['cm'].strip().lower() in ('no', '') else int(r['cm'])
        for i in range(m):
            where = 'X_0(%d), $%s$' % (N, r['point']) if r['point'].startswith('P_') else 'X_0(%d), %s' % (N, r['point'])
            if r.get('ref'):
                where += ', %s' % r['ref']
            if m > 1:
                where += ' (multiplicity %d)' % m
            pts.append({'N': N, 'd': d, 'a': a, 'b': b, 'cm': cm, 'source': r['source'], 'where': where,
                        'note': r.get('note', ''), 'corrections': corr.get((N, r['point']), [])})
            if (N, r['point']) in corr:
                used.add((N, r['point']))
    assert used == set(corr), ('corrections that match no row', set(corr) - used)
    by_nd = OrderedDict()
    for p in pts:
        by_nd.setdefault((p['N'], p['d']), []).append(p)
    out = []
    for (N, d), lst in sorted(by_nd.items()):
        keyed = sorted(enumerate(lst), key=lambda t: (abs(t[1]['a']), t[1]['a'], abs(t[1]['b']), t[0]))
        for k, (_, p) in enumerate(keyed):
            letter = string.ascii_lowercase[k] if k < 26 else 'a' + string.ascii_lowercase[k - 26]
            same_j = [q for q in lst if q['a'] == p['a'] and abs(q['b']) == abs(p['b'])]
            out.append(OrderedDict([
                ('label', '%d.%d.%s' % (N, d, letter)), ('N', N), ('genus', genus_X0(N)), ('field', field_info(d)),
                ('j', OrderedDict([('a', str(p['a'])), ('b', str(p['b'])), ('display', j_display(p['a'], p['b'], d))])),
                ('cm', p['cm']), ('points_with_this_j', len(same_j)), ('isolated', True),
                ('isolation', knowledge.LEVELS[N]['isolation']),
                ('sources', [OrderedDict([('key', p['source']), ('where', p['where'])])]),
                ('verification', None)]))
            if p['corrections']:
                out[-1]['corrections'] = p['corrections']
    for rec in out:
        path = os.path.join(ROOT, 'data', 'points', rec['label'] + '.json')
        assert not os.path.exists(path), path
        write_json(path, rec)
    for r in levels:
        N = int(r['N'])
        write_json(os.path.join(ROOT, 'data', 'levels', '%d.json' % N), OrderedDict([
            ('N', N), ('genus', genus_X0(N)), ('source', r['source']), ('isolation', knowledge.LEVELS[N]['isolation']),
            ('complete', True)]))
    print('%s: added %d points on %d levels' % (key, len(out), len(levels)))


if __name__ == '__main__':
    main(sys.argv[1])
