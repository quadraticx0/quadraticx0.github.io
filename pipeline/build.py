#!/usr/bin/env python3
"""Build data/points.json, data/levels.json and data/sources.json from the per-point and per-level files.

Usage:
  python3 -I pipeline/build.py           # rebuild the three files
  python3 -I pipeline/build.py --check   # check the data and that the built files are up to date (CI)
"""
import datetime, glob, json, os, re, sys
from fractions import Fraction
from collections import OrderedDict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'pipeline'))
from common import field_info, genus_X0, j_display, write_json  # noqa: E402
import knowledge  # noqa: E402

LABEL = re.compile(r'^(\d+)\.(-?\d+)\.([a-z]+)$')


def read(pattern):
    out = []
    for fn in sorted(glob.glob(os.path.join(ROOT, pattern))):
        with open(fn, encoding='utf-8') as f:
            out.append((fn, json.load(f, object_pairs_hook=OrderedDict)))
    return out


def check_and_collect():
    errors = []
    points = []
    for fn, p in read('data/points/*.json'):
        lab = p['label']
        m = LABEL.match(lab)
        if not m or os.path.basename(fn) != lab + '.json':
            errors.append('%s: bad label or file name' % fn)
            continue
        N, d = int(m.group(1)), int(m.group(2))
        if p['N'] != N or p['field']['d'] != d:
            errors.append('%s: label does not match N or field' % lab)
        if p['genus'] != genus_X0(N):
            errors.append('%s: genus %s, formula gives %s' % (lab, p['genus'], genus_X0(N)))
        if p['field'] != field_info(d):
            errors.append('%s: field data inconsistent' % lab)
        a, b = Fraction(p['j']['a']), Fraction(p['j']['b'])
        if p['j']['display'] != j_display(a, b, d):
            errors.append('%s: j display inconsistent' % lab)
        if N not in knowledge.LEVELS:
            errors.append('%s: level %d not in knowledge.LEVELS' % (lab, N))
        for s in p['sources']:
            if s['key'] not in knowledge.SOURCES:
                errors.append('%s: unknown source %s' % (lab, s['key']))
        points.append(p)
    # points_with_this_j must count the points with the same (N, field, j up to conjugation)
    for p in points:
        same = [q for q in points if q['N'] == p['N'] and q['field']['d'] == p['field']['d']
                and Fraction(q['j']['a']) == Fraction(p['j']['a']) and abs(Fraction(q['j']['b'])) == abs(Fraction(p['j']['b']))]
        if p['points_with_this_j'] != len(same):
            errors.append('%s: points_with_this_j = %s, but %d such points' % (p['label'], p['points_with_this_j'], len(same)))
    levels = []
    for fn, lv in read('data/levels/*.json'):
        N = lv['N']
        if os.path.basename(fn) != '%d.json' % N:
            errors.append('%s: file name' % fn)
        if lv['genus'] != genus_X0(N):
            errors.append('level %d: genus' % N)
        if N not in knowledge.LEVELS or knowledge.LEVELS[N]['source'] != lv['source']:
            errors.append('level %d: source disagrees with knowledge.LEVELS' % N)
        mine = [p for p in points if p['N'] == N]
        ver = None
        vf = os.path.join(ROOT, 'data', 'verification', '%d.json' % N)
        if os.path.exists(vf):
            with open(vf, encoding='utf-8') as f:
                v = json.load(f)
            ver = OrderedDict([('status', v['status']), ('note', v['note']), ('date', v['date'])])
        levels.append(OrderedDict([
            ('N', N), ('genus', lv['genus']), ('source', lv['source']), ('complete', lv['complete']),
            ('isolation', lv['isolation']), ('families', knowledge.LEVELS[N].get('families', [])),
            ('families_text', knowledge.LEVELS[N].get('families_text', '')),
            ('note', getattr(knowledge, 'LEVEL_NOTES', {}).get(N, '')), ('n_points', len(mine)),
            ('n_noncm', len([p for p in mine if p['cm'] is None])),
            ('fields', sorted({p['field']['d'] for p in mine}, key=lambda d: (abs(d), d))),
            ('verification', ver)]))
    for N in knowledge.LEVELS:
        if not any(lv['N'] == N for lv in levels):
            errors.append('level %d in knowledge.LEVELS has no data/levels file' % N)
    points.sort(key=lambda p: (p['N'], abs(p['field']['d']), p['field']['d'], p['label']))
    levels.sort(key=lambda lv: lv['N'])
    return errors, points, levels


def built(points, levels, generated):
    return ({'generated': generated, 'points': points},
            {'generated': generated, 'levels': levels},
            {'generated': generated, 'sources': knowledge.SOURCES})


def main():
    check = '--check' in sys.argv
    errors, points, levels = check_and_collect()
    if errors:
        print('\n'.join(errors))
        sys.exit(1)
    names = ['points', 'levels', 'sources']
    paths = [os.path.join(ROOT, 'data', n + '.json') for n in names]
    if check:
        old = []
        for pth in paths:
            if not os.path.exists(pth):
                sys.exit('%s missing: run pipeline/build.py' % pth)
            with open(pth, encoding='utf-8') as f:
                old.append(json.load(f, object_pairs_hook=OrderedDict))
        gen = old[0].get('generated', '')
        new = [json.loads(json.dumps(x)) for x in built(points, levels, gen)]
        for n, o, w in zip(names, old, new):
            o['generated'] = w['generated'] = gen
            if o != w:
                sys.exit('data/%s.json is out of date: run pipeline/build.py' % n)
        print('build check passed: %d points on %d levels' % (len(points), len(levels)))
        return
    gen = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    for pth, obj in zip(paths, built(points, levels, gen)):
        write_json(pth, obj)
    print('built %d points on %d levels' % (len(points), len(levels)))


if __name__ == '__main__':
    main()
