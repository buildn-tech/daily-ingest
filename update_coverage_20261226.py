import json, datetime
P = '/root/Projects/daily-ingest-pages/topic-coverage.json'
d = json.load(open(P))
day = "2026-12-26"

ledger = json.load(open('/root/Projects/daily-ingest-pages/2026-12-26/ledger.json'))

# rolling theme summary
ts = d.get('rolling_theme_summary', {})
items_flat = []
for g in ledger['topic_groups']:
    slug = g['slug']
    e = ts.setdefault(slug, {"title": g['title'], "times_covered": 0, "last_covered": None})
    e['times_covered'] = e.get('times_covered', 0) + 1
    e['last_covered'] = day
    for s in g['sources']:
        items_flat.append({
            "date": day, "lane": slug, "title": s['title'], "url": s['url'],
            "source_type": s['source_type'], "rationale": s.get('why_selected','')[:200]
        })

d['rolling_theme_summary'] = ts

# item history: keep last 45 days of items
ih = d.get('item_history')
if not isinstance(ih, list):
    ih = []
for it in items_flat:
    ih.append(it)
cutoff = (datetime.date(2026,12,26) - datetime.timedelta(days=45)).isoformat()
ih = [x for x in ih if (x.get('date') or '2026-01-01') >= cutoff]
d['item_history'] = ih

# runs
runs = d.get('recent_runs')
if not isinstance(runs, list):
    runs = d.get('run_history')
    if not isinstance(runs, list):
        runs = []
        d['recent_runs'] = runs
runs.append({
    "date": day,
    "selected_lanes": [g['slug'] for g in ledger['topic_groups']],
    "items": [{"lane": g['slug'], "title": s['title'], "url": s['url'],
               "source_type": s['source_type'], "rationale": s.get('why_selected','')}
              for g in ledger['topic_groups'] for s in g['sources']],
    "rationale": ledger['editorial_thesis'],
})
d['recent_runs'] = runs[-120:]
d['last_run'] = day
d['updated_at'] = datetime.datetime.now(datetime.timezone.utc).isoformat()
d['last_editorial_thesis'] = ledger['editorial_thesis']
d['last_run_selection'] = {"date": day, "lanes": [g['slug'] for g in ledger['topic_groups']]}

json.dump(d, open(P, 'w'), indent=2)
print("updated:", P, "items:", len(ih), "runs:", len(runs))
