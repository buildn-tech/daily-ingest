#!/usr/bin/env python3
"""Update topic-coverage.json with the 2026-12-10 run: item history + rolling theme summary."""
import json
from datetime import datetime, timezone
from pathlib import Path

P = Path('/root/Projects/daily-ingest-pages/topic-coverage.json')
LEDGER = Path('/root/Projects/artifact-library/artifacts/daily-ingest/daily-ingest-20261210.json')
DATE = '2026-12-10'

d = json.loads(P.read_text())
led = json.loads(LEDGER.read_text())

seen = {(i.get('date'), i.get('url')) for i in d.get('item_history', [])}
for g in led['topic_groups']:
    for s in g['sources']:
        key = (DATE, s['url'])
        if key in seen:
            continue
        d['item_history'].append({
            'date': DATE,
            'lane': g['slug'],
            'title': s['title'],
            'url': s['url'],
            'source_type': s['source_type'],
            'published_or_updated': s['published_or_updated'],
        })

for g in led['topic_groups']:
    t = d['rolling_theme_summary'].setdefault(g['slug'], {})
    t['title'] = g['title']
    t['times_covered'] = t.get('times_covered', 0) + 1
    t['last_covered'] = DATE
    t['last_selection_rationale'] = g['selection_rationale']

d['updated_at'] = datetime.now(timezone.utc).isoformat()

# Prune item-level history older than 45 days, folding nothing further (rolling summary already durable).
CUTOFF = '2026-10-26'
d['item_history'] = [i for i in d['item_history'] if i.get('date', '') >= CUTOFF]

P.write_text(json.dumps(d, indent=2, ensure_ascii=False))
print('history items:', len(d['item_history']), '| themes:', len(d['rolling_theme_summary']))
