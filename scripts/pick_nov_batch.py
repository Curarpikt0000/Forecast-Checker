import json, sys

t = json.load(open('data/daily_targets.json'))['targets']
b = json.load(open('data/batch_nov_backfill.json'))
done = {p['id'] for p in b}
start = int(open('data/.backfill_idx').read().strip() or 0)
n = int(sys.argv[1]) if len(sys.argv) > 1 else 5

picked = []
pos = start % len(t)
scan = 0
while len(picked) < n and scan < len(t):
    x = t[pos]
    if x['id'] not in done:
        picked.append((pos, x))
    pos = (pos + 1) % len(t)
    scan += 1

out = []
for p, x in picked:
    out.append({
        'pos': p,
        'id': x['id'],
        'display_name': x['display_name'],
        'person_type': x['person_type'],
        'official_url': x.get('official_url', ''),
        'existing': x.get('existing_summaries', []),
    })
print(json.dumps(out, ensure_ascii=False, indent=1))
print('NEXT_CURSOR', picked[-1][0] + 1 if picked else start, file=sys.stderr)
