import csv
import hashlib
from pathlib import Path
from collections import Counter
import json
from math import ceil

root = Path(__file__).resolve().parent
state = json.loads((root / 'records/trainer_state.json').read_text())
with (root / 'smishing_data.csv').open(encoding='latin1', newline='') as f:
    rows = list(csv.DictReader(f))
labels = Counter(r['Label'] for r in rows)
if set(labels) != {'0', '1'} or any(not r['Message'].strip() for r in rows):
    raise ValueError('Check labels and empty messages')
messages = {r['Message'] for r in rows}
with (root / 'AI_Smishing_Examples.csv').open(encoding='latin1', newline='') as f:
    examples = list(csv.DictReader(f))
print('Training rows:', len(rows), 'Labels:', dict(labels))
print('Unique texts:', len(messages), 'Extra rows:', len(rows)-len(messages))
print('Example rows:', len(examples), 'Exact text matches:', sum(r['Message'] in messages for r in examples))
print('Expected steps:', ceil(len(rows)/state['train_batch_size'])*state['num_train_epochs'],
      'Recorded:', state['global_step'])
model = root / 'smishing-bert-model/model.safetensors'
if model.exists():
    with model.open('rb') as f:
        digest = hashlib.file_digest(f, 'sha256').hexdigest()
    print('Matches archived weights:', digest == 'c8d2584a524b92e2741d83cacd1448f99dc2b8e6326ee3daa38b43855f76a742')
