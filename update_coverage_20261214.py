#!/usr/bin/env python3
"""Update topic-coverage.json with the 2026-12-14 run: item history + rolling theme summary."""
import json
from datetime import datetime, timezone
from pathlib import Path

P = Path('/root/Projects/daily-ingest-pages/topic-coverage.json')
LEDGER = Path('/root/Projects/artifact-library/artifacts/daily-ingest/daily-ingest-20261214.json')
DATE = '2026-12-14'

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
d['last_generated_at'] = '2026-12-14T10:00:00+01:00'
d['last_selection_rationale'] = 'Four lanes chosen for material updates over repeats: skill-governance (quantified benchmark evidence, first since Dec 11 observability angle), crypto exposure (distinct layer from Dec 13 orjson supply-chain), open distribution/durable state (different layer than Dec 12 inference), and server hygiene (onboarding + DNS + outage blast radius, vs Dec 7 patching).'
d['latest_selection'] = {'date': DATE, 'selected_lanes': ['skill-rules-vs-gates', 'cryptographic-exposure-wave', 'open-distribution-swarm', 'server-hygiene']}
d['successful_runs'] = DATE

# Keep 45 days of item-level history; fold older detail into the rolling summary.
CUTOFF = '2026-10-28'
d['item_history'] = [i for i in d['item_history'] if i.get('date', '') >= CUTOFF]

P.write_text(json.dumps(d, indent=2, ensure_ascii=False))
print('history items:', len(d['item_history']), '| themes:', len(d['rolling_theme_summary']))
