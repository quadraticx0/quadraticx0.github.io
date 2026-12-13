"""Cross-check the proof links, labels, and downloadable calculation for levels 201 to 300."""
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
NAME = 'najman-2026-300'
SOURCE = ROOT / 'pipeline/sources/N26b'


def rows(blob):
    return list(csv.DictReader(io.StringIO(blob.decode('utf-8')), delimiter='\t'))


class TestNajmanExtension(unittest.TestCase):
    def test_proof_by_level(self):
        proof = (PROOFS / (NAME + '.html')).read_text(encoding='utf-8')
        stage = rows((SOURCE / 'levels.tsv').read_bytes())
        levels = json.loads((ROOT / 'data/levels.json').read_text(encoding='utf-8'))['levels']
        counts = {r['N']: r['n_points'] for r in levels if r['source'] == 'N26b'}
        self.assertEqual(counts, {int(r['N']): int(r['n_isolated']) for r in stage})
        self.assertEqual(sum(v == 0 for v in counts.values()), 26)
        for n in range(201, 301):
            self.assertEqual(proof.count('id="N%s"' % n), 1)
            if n in counts:
                self.assertIn('href="../level.html?N=%s"' % n, proof)
        labels = rows((PROOFS / 'cm-201-300.tsv').read_bytes())
        self.assertEqual(len(labels), 372)
        self.assertEqual(len(rows((PROOFS / 'cusps-201-300.tsv').read_bytes())), 62)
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
            self.assertIn({'key': 'N26b', 'where': ref}, p['sources'])
        self.assertFalse(points)

    def test_precision_277(self):
        disks = rows((PROOFS / 'disks-277.tsv').read_bytes())
        self.assertEqual({int(r['disk']) for r in disks}, set(range(1, 26)))
        for r in disks:
            prec = int(r['precision'])
            if r['known'] == '1':
                self.assertEqual(prec, 2)
                indices, depth, centre = literal_eval(r['solutions'])[0]
                self.assertEqual(depth, 1)
                _, _, divided, roots = literal_eval(r['steps'])[0]
                self.assertEqual(roots, [centre])
                self.assertIn(2, indices)
                self.assertEqual(divided[1], 1)
                for i in indices:
                    self.assertLess(divided[i - 1], prec)
            else:
                self.assertEqual(prec, 3)
                self.assertEqual(literal_eval(r['solutions']), [])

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
            self.assertEqual(read('site/labels.tsv'), (PROOFS / 'cm-201-300.tsv').read_bytes())
            for name in ['sieve', 'cusps']:
                self.assertEqual(read(name + '.tsv'), (PROOFS / (name + '-201-300.tsv')).read_bytes())
            for line in read('runs').decode().splitlines():
                n = line.split('_')[0]
                self.assertEqual(read('disks_' + n + '.tsv'), (PROOFS / ('disks-' + n + '.tsv')).read_bytes())
                self.assertIn(b'DONE coefficients', read('qc/logs/' + line + '.log'))
                self.assertIn(b'DONE poles', read('logs/poles_' + line + '.log'))
