import json, os
p = 'data/daily_targets.json'
targets = json.load(open(p))
if isinstance(targets, dict):
    targets = targets.get('targets') or targets.get('people') or list(targets.values())
N = len(targets)
idx = 0
if os.path.exists('data/.rotation_idx'):
    idx = int(open('data/.rotation_idx').read().strip() or 0)
idx = idx % N
batch = [targets[(idx + i) % N] for i in range(min(10, N))]
print('N=', N, 'start_idx=', idx)
for b in batch:
    print('---')
    print('id:', b.get('id'))
    print('name:', b.get('display_name') or b.get('name'))
    print('keys:', list(b.keys()))
    es = b.get('existing_summaries') or b.get('existing') or []
    print('existing_count:', len(es) if isinstance(es, list) else es)
    if isinstance(es, list):
        for s in es[-3:]:
            print('   last:', (s if isinstance(s, str) else json.dumps(s, ensure_ascii=False))[:200])
