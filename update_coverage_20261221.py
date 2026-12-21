#!/usr/bin/env python3
"""Update topic-coverage.json and seen-sources.json for the 2026-12-21 run."""
import json, datetime

TC = "/root/Projects/daily-ingest-pages/topic-coverage.json"
SS = "/root/Projects/daily-ingest-pages/seen-sources.json"

d = json.load(open(TC))
items = d.setdefault("item_history", [])

NEW = [
  ("2026-12-21", "The Anthropic Rupture", "anthropic-ecosystem-rupture", [
    ("Anthropic: Expanding Safeguards for AI Research", "https://www.anthropic.com/news/expanding-safeguards-ai-research", "release"),
    ("CNBC: Anthropic to block Claude from pretraining new models", "https://www.cnbc.com/2026/12/20/anthropic-ai-claude.html", "news"),
    ("verne.sh: Goodbye, Anthropic", "https://verne.sh/goodbye-anthropic/", "blog"),
    ("geohot: It's already too late", "https://geohot.github.io/blog/jekyll/update/2026/12/20/its-already-too-late.html", "blog"),
    ("LEXUGE/robotic: Block known Anthropic source networks", "https://github.com/LEXUGE/robotic", "repo"),
    ("Paul Koeck: Gemini chat titles leak (Punctual IDOR)", "https://paul.koeck.dev/writeups/gemini-chat-titles", "blog"),
  ]),
  ("2026-12-21", "Model Architecture + Frontier", "model-architecture-frontier", [
    ("Raschka: Mistral 5 Architecture Notes", "https://sebastianraschka.com/blog/2026/mistral-5-architecture-notes.html", "blog"),
    ("Mistral: Mistral 5 Nano and Flash", "https://mistral.ai/news/mistral-5/", "release"),
    ("arXiv 2611.34923: Mixture-of-Loops Transformer", "https://arxiv.org/abs/2611.34923", "paper"),
    ("wojfil/iskierka: synthetic-data language", "https://github.com/wojfil/iskierka", "repo"),
  ]),
  ("2026-12-21", "Hardware Identity + Search Infra", "identity-search-infra", [
    ("yubikey-agent PQ SSH keys (v0.2.0)", "https://words.filippo.io/yubikey-agent-pqc/", "blog"),
    ("FiloSottile/yubikey-agent", "https://github.com/FiloSottile/yubikey-agent", "repo"),
    ("Luxir hybrid search engine", "https://luxir.org/", "product"),
    ("yossarian.net: 17-year-old macOS bug", "https://blog.yossarian.net/2026/12/20/a-17-year-old-macos-bug", "blog"),
    ("fastrepl/anarlog: local-first meeting notepad", "https://github.com/fastrepl/anarlog", "repo"),
  ]),
  ("2026-12-21", "Operators Redesigning Work", "operator-work-redesign", [
    ("EY Work Reimagined: 95% adoption, 35% redesigned", "https://www.ey.com/en_gl/newsroom/2026/12/ey-study-finds-ai-is-everywhere-but-value-is-lost-where-work-hasnt-been-redesigned", "news"),
    ("xlwings: 13 years to a VBA successor", "https://www.xlwings.org/blog/it-took-me-13-years-to-build-a-vba-successor", "blog"),
    ("Maggie Appleton: Speculative Design in Unreasonable Times", "https://maggieappleton.com/unreasonable-times", "blog"),
  ]),
]

for date, title, slug, sources in NEW:
    for t, u, st in sources:
        items.append({"date": date, "topic": slug, "title": t, "url": u, "source_type": st,
                      "rationale": f"Selected for {slug} lane, {date}: fresh primary signal, distinct from prior coverage."})

# prune item detail older than 45 days, keep rolling summary durable
cutoff = "2026-11-06"
d["item_history"] = [it for it in items if it.get("date", "") >= cutoff]

themes = d.setdefault("rolling_theme_summary", {})
for _, title, slug, _ in NEW:
    k = slug
    prev = themes.get(k, {"title": title, "times_covered": 0, "last_covered": ""})
    prev["title"] = title
    prev["times_covered"] = prev.get("times_covered", 0) + 1
    prev["last_covered"] = "2026-12-21"
    themes[k] = prev
themes["frontier-provider-policy"] = {"title": "Frontier Provider Policy Risk", "times_covered": 1, "last_covered": "2026-12-21"}
d["last_run"] = "2026-12-21"
d["updated_at"] = datetime.datetime.now(datetime.timezone.utc).isoformat()

json.dump(d, open(TC, "w"), indent=1)

ss = json.load(open(SS))
now = "2026-12-21"
for date, title, slug, sources in NEW:
    for t, u, st in sources:
        e = ss["sources"].get(u) or {"first_seen": now, "title": t}
        e["last_seen"] = now
        e.setdefault("title", t)
        ss["sources"][u] = e
ss["updated_at"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
json.dump(ss, open(SS, "w"), indent=1)
print("coverage updated: items=%d themes=%d seen=%d" % (len(d["item_history"]), len(themes), len(ss["sources"])))
