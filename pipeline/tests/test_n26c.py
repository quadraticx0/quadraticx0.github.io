"""Cross-check the proof links, labels, and downloadable calculation for levels 301 to 400."""
from ast import literal_eval
from collections import Counter
import csv
import hashlib
import io
import json
from pathlib import Path
import unittest
import zipfile


ROOT = Path(__file__).resolve().parents[2]
PROOFS = ROOT / 'proofs'
NAME = 'najman-2026-400'
SOURCE = ROOT / 'pipeline/sources/N26c'


def rows(blob):
    return list(csv.DictReader(io.StringIO(blob.decode('utf-8')), delimiter='\t'))


class TestNajman400(unittest.TestCase):
    def test_proof_by_level(self):
        proof = (PROOFS / (NAME + '.html')).read_text(encoding='utf-8')
        stage = rows((SOURCE / 'levels.tsv').read_bytes())
        levels = json.loads((ROOT / 'data/levels.json').read_text(encoding='utf-8'))['levels']
        counts = {r['N']: r['n_points'] for r in levels if r['source'] == 'N26c'}
        self.assertEqual(counts, {int(r['N']): int(r['n_isolated']) for r in stage})
        self.assertEqual(sum(v == 0 for v in counts.values()), 25)
        for n in range(301, 401):
            self.assertEqual(proof.count('id="N%s"' % n), 1)
            if n in counts:
                self.assertIn('href="../level.html?N=%s"' % n, proof)
        labels = rows((PROOFS / 'cm-301-400.tsv').read_bytes())
        self.assertEqual(len(labels), 372)
        self.assertEqual(len(rows((PROOFS / 'cusps-301-400.tsv').read_bytes())), 72)
        published = json.loads((ROOT / 'data/points.json').read_text(encoding='utf-8'))['points']
        points = {p['label']: p for p in published if p['N'] in counts}
        self.assertEqual(Counter(p['N'] for p in points.values()), +Counter(counts))
        for r in labels:
            n = int(r['N'])
            if n not in counts:
                self.assertFalse(r['label'])
                continue
            p = points.pop(r['label'])
            self.assertEqual((n, int(r['CM']), int(r['d'])), (p['N'], p['cm'], p['field']['d']))
            self.assertEqual((r['a'], r['b']), (p['j']['a'], p['j']['b']))
            ref = 'X_0(%d), $P_%s$, CM subgroup %s' % (n, r['i'], r['prime_power_coordinates'])
            self.assertIn({'key': 'N26c', 'where': ref}, p['sources'])
        self.assertEqual(list(points), ['311.39816211853.a'])
        pt = points['311.39816211853.a']
        self.assertIsNone(pt['cm'])
        self.assertEqual(pt['j']['b'], '156581053899805171539733968949219503507755126784000')
        self.assertIn('href="#galbraith"', proof)

    def test_disks(self):
        disks = []
        for n in (307,313,317,331,337,347,349,353,367,373,379,383,389,397):
            data = rows((PROOFS / ('disks-%d.tsv' % n)).read_bytes())
            self.assertEqual({int(r['disk']) for r in data}, set(range(1, len(data)+1)))
            for r in data:
                self.assertEqual(int(r['N']), n)
                solutions = literal_eval(r['solutions'])
                self.assertEqual(len(solutions), int(r['known']))
                self.assertTrue(all(i and i != '?' for i, _, _ in solutions))
            disks.extend(data)
        self.assertEqual(len(disks), 350)
        self.assertEqual(sum(int(r['known']) for r in disks), 114)

    def test_download(self):
        with zipfile.ZipFile(PROOFS / (NAME + '.zip')) as archive:
            def read(name):
                return archive.read(NAME + '/' + name)

            digests = read('SHA256SUMS').decode().splitlines()
            self.assertEqual(len(digests) + 1, len(archive.namelist()))
            for line in digests:
                digest, name = line.split('  ', 1)
                self.assertEqual(hashlib.sha256(read(name)).hexdigest(), digest, name)
            for name in ['levels.tsv', 'points.tsv']:
                self.assertEqual(read('site/' + name), (SOURCE / name).read_bytes())
            self.assertEqual(read('proof.md'), (PROOFS / (NAME + '.txt')).read_bytes())
            self.assertEqual(read('site/labels.tsv'), (PROOFS / 'cm-301-400.tsv').read_bytes())
            for name in ['sieve', 'cusps']:
                self.assertEqual(read(name + '.tsv'), (PROOFS / (name + '-301-400.tsv')).read_bytes())
            for line in read('runs').decode().splitlines():
                n = line.split('_')[0]
                self.assertEqual(read('disks_' + n + '.tsv'), (PROOFS / ('disks-' + n + '.tsv')).read_bytes())
                self.assertIn(b'DONE coefficients', read('qc/logs/' + line + '.log'))
                self.assertIn(b'DONE poles', read('logs/poles_' + line + '.log'))
