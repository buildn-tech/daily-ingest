#!/usr/bin/env python3
"""Append the 2026-12-09 run to topic-coverage.json."""
import json, datetime

p = '/root/Projects/daily-ingest-pages/topic-coverage.json'
d = json.load(open(p))

thesis = ("The week's thread tightened from what broke to who is allowed to touch it: "
          "Anthropic's new cryptanalysis policy and a public counter-essay moved the crypto "
          "story into permissions, while Anneal and Copilot Fusion pulled formal proof and "
          "governed routing into the everyday build, two annual measurement reports put hard "
          "numbers on the agent takeover, and visual assets learned to carry dimensions and layers.")

lanes = [
    ("policy-controls-cryptanalysis", "The Permission Layer: Cryptanalysis Meets Usage Policy"),
    ("verified-code-anneal", "Proofs Move Into the Build"),
    ("usage-intelligence", "The Year in Operating Data"),
    ("spatial-creative-assets", "Assets Gain Dimensions"),
    ("learning-worth-asking", "Learning in the Age of the Clone"),
]

ledger = json.load(open('/root/Projects/artifact-library/artifacts/daily-ingest/daily-ingest-20261209.json'))

items = []
for g in ledger['topic_groups']:
    for s in g['sources']:
        items.append({
            "date": "2026-12-09",
            "lane": g['slug'],
            "title": s['title'],
            "url": s['url'],
            "source_type": s['source_type'],
            "published_or_updated": s.get('published_or_updated'),
        })

rationale = ("Followed the crypto story as a material same-week update (migration to restriction), "
             "extended November's formal-proof lane into production CI (Anneal, Fusion GA), filled "
             "the data-report gap with two annual measurements, revived creative/3D after a month "
             "dark, and included learning because a 985-point thread plus Knuth's lecture is a "
             "genuine cultural moment. All lanes first-seen for their sources.")

run = {
    "date": "2026-12-09",
    "generated_at": "2026-12-09T09:05:00+00:00",
    "editorial_thesis": thesis,
    "selected_lanes": [s for s, _ in lanes],
    "items": items,
    "rationale": rationale,
}
d['last_run'] = run
recent = d.setdefault('recent_runs', [])
recent.append({"date": "2026-12-09", "lanes": [s for s, _ in lanes]})
d['recent_runs'] = recent[-10:]

hist = d.setdefault('item_history', [])
hist.extend(items)
d['item_history'] = hist[-600:]

summary = d['rolling_theme_summary']
for slug, title in lanes:
    e = summary.get(slug)
    if not e:
        e = summary[slug] = {"title": title, "times_covered": 0, "last_covered": None}
    e['title'] = title
    e['times_covered'] = e.get('times_covered', 0) + 1
    e['last_covered'] = "2026-12-09"
    e['last_selection_rationale'] = rationale

now = datetime.datetime.now(datetime.timezone.utc).isoformat()
d['updated_at'] = now
d['last_updated'] = now
d['last_successful_run'] = "2026-12-09"
d['last_editorial_thesis'] = thesis

json.dump(d, open(p, 'w'), indent=2)
print("updated: lanes=%d items=%d item_history=%d" % (len(lanes), len(items), len(d['item_history'])))
