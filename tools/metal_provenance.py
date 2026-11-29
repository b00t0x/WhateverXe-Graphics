"""Check historical Metal stages separately from the currently shipped files."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HISTORY = ROOT / 'tools/fixtures/metal_patch_history.json'


def check_metal_provenance(provenance, current_hashes):
    # This corpus was captured from immutable signed Git blobs. Never refresh
    # historical outputs from the current payload: later patches supersede them.
    history = json.loads(HISTORY.read_text())['stages']
    for section, predecessor, output in (
        ('depth_stencil_surface', 'public', 'stencil'),
        ('mps_vector_conversions', 'stencil', 'mps'),
        ('counter_set_lifetime', 'mps', 'counter'),
    ):
        inputs = history[predecessor]['sha256']
        if section == 'depth_stencil_surface':
            inputs = {Path(name).parts[1]: digest for name, digest in inputs.items()}
        for field, expected in (('predecessor_sha256', inputs),
                                ('signed_sha256', history[output]['sha256'])):
            if provenance[section][field] != expected:
                raise ValueError(f'{section}.{field}: differs from signed Git history')
    if current_hashes != history['counter']['sha256']:
        raise ValueError('current Metal files differ from the final signed stage')
