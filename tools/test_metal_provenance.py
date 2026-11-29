#!/usr/bin/env python3
"""Reject corrupted stage history; optionally recheck its independent Git blobs.

The frozen corpus records public, stencil, MPS and counter signed executables.
It is not regenerated from today's payload or the provenance under test. These
checks do not run a generator, validate signatures or exercise a GPU.
"""
import argparse
import copy
import hashlib
import json
import subprocess
import unittest
from metal_provenance import ROOT, HISTORY, check_metal_provenance


class MetalProvenanceTests(unittest.TestCase):
    def setUp(self):
        self.provenance = json.loads((ROOT / 'docs/payload-provenance.json').read_text())
        self.current = {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
                        for p in (ROOT / 'payloads').rglob('AppleIntelTGLGraphicsMTLDriver')
                        if p.is_file()}

    def test_signed_history_and_current_payload(self):
        check_metal_provenance(self.provenance, self.current)

    def test_final_hash_copied_over_history(self):
        # The actual import regression: adjacency and final-file checks pass,
        # even though the intermediate generators reject these inputs.
        for section, field in (
            ('depth_stencil_surface', 'signed_sha256'),
            ('mps_vector_conversions', 'predecessor_sha256'),
            ('mps_vector_conversions', 'signed_sha256'),
            ('counter_set_lifetime', 'predecessor_sha256'),
        ):
            self.provenance[section][field] = copy.deepcopy(self.current)
        self.assertEqual(self.provenance['depth_stencil_surface']['signed_sha256'],
                         self.provenance['mps_vector_conversions']['predecessor_sha256'])
        self.assertEqual(self.provenance['mps_vector_conversions']['signed_sha256'],
                         self.provenance['counter_set_lifetime']['predecessor_sha256'])
        with self.assertRaisesRegex(ValueError, 'signed Git history'):
            check_metal_provenance(self.provenance, self.current)

    def test_distinct_but_fabricated_adjacent_stage(self):
        # Merely requiring distinct stage hashes would still accept this chain.
        wrong = {name: '0' * 64 for name in self.current}
        self.provenance['mps_vector_conversions']['signed_sha256'] = wrong
        self.provenance['counter_set_lifetime']['predecessor_sha256'] = wrong.copy()
        with self.assertRaisesRegex(ValueError, 'signed Git history'):
            check_metal_provenance(self.provenance, self.current)

    def test_missing_historical_os(self):
        self.provenance['depth_stencil_surface']['predecessor_sha256'].pop('Tahoe')
        with self.assertRaisesRegex(ValueError, 'signed Git history'):
            check_metal_provenance(self.provenance, self.current)

    def test_changed_final_file(self):
        self.current[next(iter(self.current))] = '0' * 64
        with self.assertRaisesRegex(ValueError, 'current Metal files'):
            check_metal_provenance(self.provenance, self.current)


def check_git_history():
    count = 0
    for stage, record in json.loads(HISTORY.read_text())['stages'].items():
        commit = record['commit']
        resolved = subprocess.check_output(
            ['git', '-C', str(ROOT), 'rev-parse', '--verify', commit + '^{commit}'], text=True).strip()
        assert resolved == commit, (stage, resolved)
        for name, expected in record['sha256'].items():
            data = subprocess.check_output(['git', '-C', str(ROOT), 'show', commit + ':' + name])
            assert hashlib.sha256(data).hexdigest() == expected, (stage, name)
            count += 1
    print(f'PASS: {count} historical signed Metal blobs match immutable Git commits', flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--git-history', action='store_true',
                        help='also validate the frozen corpus against local historical Git objects')
    args = parser.parse_args()
    if args.git_history:
        check_git_history()
    unittest.main(argv=[__file__])
