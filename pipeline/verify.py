#!/usr/bin/env python3
"""Recheck the points of one or more levels with Magma and record the result.

Usage:
  python3 -I pipeline/verify.py --write-groups N ...   # write pipeline/work/groups_N.txt
  python3 -I pipeline/verify.py --run N ...            # run Magma (slow; one job per level), log to pipeline/logs/N.log
  python3 -I pipeline/verify.py --record N ...         # parse pipeline/logs/N.log, write data/verification/N.json
                                                       # and the "verification" field of the points
  python3 -I pipeline/verify.py --cm                   # run cm_check.m on all j-invariants, log to pipeline/logs/cm.log
  python3 -I pipeline/verify.py --record-cm            # compare pipeline/logs/cm.log with the CM field of every point

For N26, N26b, N26c, MJN and N = 169 use the canonical pencil or the CM orbit computation in pipeline/magma.
For the other sources we recheck the genus of the canonical model, and for every pair (K, j) occurring among
the points of X_0(N), the number of closed quadratic points of X_0(N) above j, which must equal the number
of points listed with that (K, j).  The model of X_0(N) and its j-map are computed with the code of
[AKMNOV24] as shipped in the q100 repository (pipeline/external/q100).  Completeness of the list of
points on a level is NOT rechecked; it is the theorem of the source.
"""
import glob, json, os, re, subprocess, sys, datetime
from collections import OrderedDict
from fractions import Fraction

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'pipeline'))
from common import write_json  # noqa: E402
import knowledge  # noqa: E402

SCRIPT = 'fibre_counts_v2.m'   # fibre_counts.m (v1, no family test) produced the first logs of 2026-11-29

Q100 = os.environ.get('Q100', os.path.join(ROOT, 'pipeline', 'external', 'q100'))
MAGMA = os.environ.get('MAGMA', 'magma')


def points_of(N=None):
    out = []
    for fn in sorted(glob.glob(os.path.join(ROOT, 'data', 'points', '*.json'))):
        with open(fn, encoding='utf-8') as f:
            p = json.load(f, object_pairs_hook=OrderedDict)
        if N is None or p['N'] == N:
            out.append((fn, p))
    return out


def groups(N):
    """(d, a, b) -> list of point labels, j taken up to conjugation (first occurrence fixes the sign of b)."""
    g = OrderedDict()
    for _, p in points_of(N):
        d, a, b = p['field']['d'], Fraction(p['j']['a']), Fraction(p['j']['b'])
        key = next((k for k in g if k[0] == d and k[1] == a and abs(k[2]) == abs(b)), (d, a, b))
        g.setdefault(key, []).append(p['label'])
    return g


def write_groups(N):
    path = os.path.join(ROOT, 'pipeline', 'work', 'groups_%d.txt' % N)
    with open(path, 'w') as f:
        for (d, a, b) in groups(N):
            f.write('%d %s %s\n' % (d, a, b))
    return path


def run(N):
    gpath = write_groups(N)
    log = os.path.join(ROOT, 'pipeline', 'logs', '%d.log' % N)
    fams = ','.join(knowledge.LEVELS[N].get('families', []))
    cmd = [MAGMA, '-b', 'N:=%d' % N, 'Groups:=%s' % gpath, 'Q100:=%s' % Q100, 'Families:=%s' % fams, SCRIPT]
    if N == 169 or knowledge.LEVELS[N]['source'] in ('N26', 'N26b', 'N26c', 'MJN'):
        canonical = {111, 118, 123, 133, 137, 141, 142, 143, 145, 147, 155, 159, 169, 178, 183, 185, 187, 191, 193, 311}
        script = 'fibres.m' if N in canonical else 'cm_orbits.m'
        cmd = [MAGMA, '-b', 'LevelN:=%d' % N, 'Groups:=%s' % gpath, script]
    with open(log, 'w') as f:
        subprocess.run(cmd, cwd=os.path.join(ROOT, 'pipeline', 'magma'), stdout=f, stderr=subprocess.STDOUT, check=False)


def magma_version():
    try:
        out = subprocess.run([MAGMA, '-b'], input='print GetVersion(); quit;', capture_output=True, text=True, timeout=120).stdout
        v = re.findall(r'\d+', out)
        return 'V%s.%s-%s' % tuple(v[:3]) if len(v) >= 3 else 'unknown'
    except Exception:
        return 'unknown'


def record(N, version):
    log = os.path.join(ROOT, 'pipeline', 'logs', '%d.log' % N)
    text = open(log).read()
    g = groups(N)
    found = {}
    for m in re.finditer(r'^FIBRE (\d+) (-?\d+) (\S+) (\S+) (\d+) (\d+) (\d+) (\d+)$', text, re.M):
        d, a, b = int(m.group(2)), Fraction(m.group(3)), Fraction(m.group(4))
        found[(d, a, b)] = int(m.group(7))
    # with fibre_counts_v2.m: the number of points above (K, j) outside the infinite families
    for m in re.finditer(r'^ISOLATED (\d+) (-?\d+) (\S+) (\S+) (\d+) (\d+)$', text, re.M):
        d, a, b = int(m.group(2)), Fraction(m.group(3)), Fraction(m.group(4))
        found[(d, a, b)] = int(m.group(5))
    genus = re.search(r'^GENUS %d (\d+)$' % N, text, re.M)
    done = re.search(r'^DONE %d$' % N, text, re.M) is not None
    undetermined = re.findall(r'^UNDETERMINED .*$', text, re.M)
    rows, ok = [], done and not undetermined
    method = None
    if N == 169 or knowledge.LEVELS[N]['source'] in ('N26', 'N26b', 'N26c', 'MJN'):
        assert 'error' not in text.lower() and '>>' not in text and done and genus
        assert int(genus[1]) == points_of(N)[0][1]['genus']
        assert set(g) == set(found)
        method = 'CM orbits' if 'METHOD CM orbits' in text else 'canonical pencil'
    for (d, a, b), labels in g.items():
        n = found.get((d, a, b))
        rows.append(OrderedDict([('d', d), ('a', str(a)), ('b', str(b)), ('listed', len(labels)), ('found', n), ('labels', labels)]))
        ok = ok and n == len(labels)
    date = datetime.date.fromtimestamp(os.path.getmtime(log)).isoformat()
    if ok:
        status, note = 'verified', 'Magma %s, %s: the number of closed quadratic points above each (K, j) agrees with the list' % (version, date)
    elif not done:
        status, note = 'incomplete', 'the Magma run did not finish'
    else:
        status, note = 'mismatch', 'Magma %s, %s: ' % (version, date) + '; '.join(
            'K = Q(√%d), j = %s%s: listed %d, found %s' % (r['d'], r['a'], '' if r['b'] == '0' else ' + (%s)√%d' % (r['b'], r['d']), r['listed'], r['found'])
            for r in rows if r['found'] != r['listed']) + ('; undetermined base points' if undetermined else '')
    v = OrderedDict([('N', N), ('status', status), ('note', note), ('date', date), ('magma', version),
                     ('genus_of_model', int(genus.group(1)) if genus else None), ('groups', rows),
                     ('log', 'pipeline/logs/%d.log' % N)])
    if method:
        v['method'] = method
        v['note'] += ' (' + method + ')'
    write_json(os.path.join(ROOT, 'data', 'verification', '%d.json' % N), v)
    for fn, p in points_of(N):
        row = next(r for r in rows if p['label'] in r['labels'])
        p['verification'] = OrderedDict([
            ('status', 'verified' if ok else status),
            ('note', ('%d %spoint%s of X_0(%d) over this field with this j-invariant (Magma %s, %s)'
                      % (row['found'], 'isolated ' if knowledge.LEVELS[N].get('families') else '', '' if row['found'] == 1 else 's', N, version, date)) if row['found'] is not None else note),
            ('log', 'pipeline/logs/%d.log' % N)])
        if method:
            p['verification']['note'] += ' (' + method + ')'
        write_json(fn, p)
    print('level %d: %s' % (N, status if ok else note))


def cm_run():
    seen = OrderedDict()
    for _, p in points_of():
        seen[(p['field']['d'], Fraction(p['j']['a']), Fraction(p['j']['b']))] = 1
    gpath = os.path.join(ROOT, 'pipeline', 'work', 'cm_groups.txt')
    with open(gpath, 'w') as f:
        for (d, a, b) in seen:
            f.write('%d %s %s\n' % (d, a, b))
    with open(os.path.join(ROOT, 'pipeline', 'logs', 'cm.log'), 'w') as f:
        subprocess.run([MAGMA, '-b', 'Groups:=%s' % gpath, 'cm_check.m'], cwd=os.path.join(ROOT, 'pipeline', 'magma'),
                       stdout=f, stderr=subprocess.STDOUT, check=False)


def cm_record():
    text = open(os.path.join(ROOT, 'pipeline', 'logs', 'cm.log')).read()
    assert 'CM_DONE' in text
    cm = {}
    for m in re.finditer(r'^CM (-?\d+) (\S+) (\S+) (-?\d+)$', text, re.M):
        cm[(int(m.group(1)), Fraction(m.group(2)), Fraction(m.group(3)))] = int(m.group(4)) or None
    bad = []
    for fn, p in points_of():
        key = (p['field']['d'], Fraction(p['j']['a']), Fraction(p['j']['b']))
        if cm[key] != p['cm']:
            bad.append('%s: listed CM %s, Magma %s' % (p['label'], p['cm'], cm[key]))
    print('\n'.join(bad) if bad else 'all CM discriminants agree with Magma')
    return bad


if __name__ == '__main__':
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    mode, levels = args[0], [int(x) for x in args[1:]]
    if mode == '--write-groups':
        for N in levels: print(write_groups(N))
    elif mode == '--run':
        for N in levels: run(N)
    elif mode == '--record':
        ver = magma_version()
        for N in levels: record(N, ver)
    elif mode == '--cm':
        cm_run()
    elif mode == '--record-cm':
        sys.exit(1 if cm_record() else 0)
    else:
        sys.exit(__doc__)
