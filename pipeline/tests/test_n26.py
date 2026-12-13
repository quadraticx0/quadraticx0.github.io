"""The published 2026 computation and the point labels used to cite it."""
import csv
import hashlib
import io
import json
from fractions import Fraction
from pathlib import Path
import unittest
import zipfile


ROOT = Path(__file__).resolve().parents[2]


def rows(blob):
    return list(csv.DictReader(io.StringIO(blob.decode('utf-8')), delimiter='\t'))


class TestNajman2026(unittest.TestCase):
    def test_links_and_counts(self):
        proof = (ROOT / 'proofs/najman-2026.html').read_text(encoding='utf-8')
        staged = rows((ROOT / 'pipeline/sources/N26/levels.tsv').read_bytes())
        self.assertEqual(len(staged), 89)
        self.assertEqual([r['N'] for r in staged if r['source'] == 'MJN'], ['163'])
        self.assertEqual(sum(r['n_isolated'] == '0' for r in staged), 19)
        for r in staged:
            if r['source'] == 'N26':
                self.assertEqual(proof.count('id="N%s"' % r['N']), 1, r['N'])

    def test_download(self):
        proofs = ROOT / 'proofs'
        with zipfile.ZipFile(proofs / 'najman-2026.zip') as archive:
            def read(name):
                return archive.read('najman-2026/' + name)

            for line in read('SHA256SUMS').decode().splitlines():
                digest, name = line.split('  ', 1)
                self.assertEqual(hashlib.sha256(read(name)).hexdigest(), digest, name)
            for name, path in [('proof.md', 'najman-2026.txt'), ('sieve.tsv', 'sieve.tsv'),
                               ('precision.md', 'precision-193.txt'), ('recheck/disks.tsv', 'disks-193.tsv')]:
                self.assertEqual(read(name), (proofs / path).read_bytes())
            for name in ['levels.tsv', 'points.tsv']:
                self.assertEqual(read('site/' + name), (ROOT / 'pipeline/sources/N26' / name).read_bytes())
            labels = rows(read('labels.tsv'))
            pairs = {r['id']: r for r in rows(read('replay/isolated.tsv'))}
        self.assertEqual(len(labels), 665)
        self.assertEqual(len({r['db_label'] for r in labels}), 665)
        self.assertEqual({r['computation_id'] for r in labels}, set(pairs))
        published = json.loads((ROOT / 'data/points.json').read_text(encoding='utf-8'))['points']
        points = {p['label']: p for p in published}
        for entry in labels:
            r = pairs[entry['computation_id']]
            p = points[entry['db_label']]
            self.assertEqual((int(r['N']), int(r['d'])), (p['N'], p['field']['d']))
            self.assertEqual(Fraction(r['a']), Fraction(p['j']['a']))
            self.assertEqual(abs(Fraction(r['b'])), abs(Fraction(p['j']['b'])))
            self.assertEqual(r['cm'], str(p['cm'] or 'no'))
            if entry['source_key'] in ('N26', 'MJN'):
                self.assertIn({'key': entry['source_key'], 'where': entry['source_reference']}, p['sources'])
