"""Validate the repository's saved assembly STEPs against the composed scene."""
import json
from pathlib import Path
from export_assemblies import verify

ROOT = Path(__file__).resolve().parents[2]
parts = json.loads((Path(__file__).parent/'scene.json').read_text())['parts']
for name, rows in (
    ('Bimanual', parts),
    ('Left', [p for p in parts if p['side'] == 'Left']),
    ('Right', [p for p in parts if p['side'] == 'Right']),
):
    verify(rows, ROOT/'Assemblies'/(name+'_leader.step'))
