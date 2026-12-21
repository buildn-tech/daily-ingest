#!/usr/bin/env python3
"""Update topic-coverage.json with the 2026-12-15 run."""
import json, datetime, os

P = os.path.expanduser("/root/Projects/daily-ingest-pages/topic-coverage.json")
d = json.load(open(P))

DATE = "2026-12-15"
LANES = {
    "agent-computer-surfaces": ("Agents Take the Desktop",
        "Skydive's live-video computer use is the strongest fresh signal and pairs with Gemini Agent, AgentJam, and Nubank's first-party MCP — four new angles on agents acting in the world."),
    "model-economics": ("Model Economics + Memory Math",
        "DeepSeek's 1214 agent refresh is a material update (agent capability axis, not chat) and Raschka's calculator + Grad complete the practical cost picture."),
    "platform-trust-incidents": ("Platform Trust Incidents",
        "HashiCorp CI compromise cascading into HCP Terraform is the week's biggest operational risk story; contrasted with Oxide's public review process."),
    "workstation-cert-hygiene": ("Workstation + Certificate Hygiene",
        "Gap-fill lane untouched since Nov 22 in this form: sensor side channels, macOS consent churn, SSH key custody, and the P-256 to P-384 rotation."),
}

ITEMS = [
    ("agent-computer-surfaces", "OpenAI Skydive", "https://openai.com/index/meet-skydive/", "product", "2026-12-14"),
    ("agent-computer-surfaces", "Gemini Agent", "https://gemini.google/overview/agent/", "product", "2026-12-14"),
    ("agent-computer-surfaces", "AgentJam (YC W25)", "https://agentjam.com/", "product", "2026-12-14"),
    ("agent-computer-surfaces", "Nubank for Agents (MCP)", "https://nu-mcp.nubank.com.br/?lang=en", "product", "2026-12-15"),
    ("agent-computer-surfaces", "Antigravity CLI 287 GB write bug", "https://github.com/google-antigravity/antigravity-cli/issues/1641", "repo", "2026-12-14"),
    ("model-economics", "DeepSeek V4.1-Flash-1214", "https://api-docs.deepseek.com/news/news261214/", "release", "2026-12-14"),
    ("model-economics", "LLM Memory Calculator", "https://sebastianraschka.com/llm-architecture-gallery/memory-calculator/", "product", "2026-12-15"),
    ("model-economics", "Grad — open post-training stack", "https://github.com/gradiated/grad", "repo", "2026-12-14"),
    ("platform-trust-incidents", "HashiCorp HCP Terraform unauthorized access", "https://status.hashicorp.com/incidents/01M9DS6RZCX399J3JDHHHVJ65W", "news", "2026-12-09"),
    ("platform-trust-incidents", "Aikido incident timeline", "https://www.aikido.dev/blog/hcp-terraform-unauthorized-access", "blog", "2026-12-10"),
    ("platform-trust-incidents", "Microsoft 365 degradation", "https://status.cloud.microsoft/#2026-12-14", "news", "2026-12-14"),
    ("platform-trust-incidents", "GitHub Sponsors not paying maintainers", "https://tadhglewis.dev/github-sponsors-not-paid/", "blog", "2026-12-14"),
    ("platform-trust-incidents", "Oxide RFD 0801: Technical Review", "https://rfd.shared.oxide.computer/rfd/0801", "docs", "2026-12-14"),
    ("workstation-cert-hygiene", "keytremor", "https://github.com/ds-kimi/keytremor", "repo", "2026-12-14"),
    ("workstation-cert-hygiene", "macOS 27.3 accessibility permission change", "https://www.recall.ai/blog/ax-app-access", "blog", "2026-12-15"),
    ("workstation-cert-hygiene", "Don't keep SSH keys on disk", "https://jola.dev/", "blog", "2026-12-14"),
    ("workstation-cert-hygiene", "P-384 from Let's Encrypt", "https://sslboard.com/blog/p384-certificates-lets-encrypt.md/", "docs", "2026-12-12"),
    ("workstation-cert-hygiene", "ZeroSSL: SSL/TLS in late 2026", "https://zerossl.com/p/ssl-in-late-2026", "product", "2026-12-14"),
]

rs = d["rolling_theme_summary"]
for slug, (title, why) in LANES.items():
    e = rs.get(slug) or {"title": title, "times_covered": 0, "last_covered": DATE}
    e["title"] = title
    e["times_covered"] = e.get("times_covered", 0) + 1
    e["last_covered"] = DATE
    e["last_selection_rationale"] = why
    rs[slug] = e

ih = d.setdefault("item_history", [])
for lane, title, url, st, pub in ITEMS:
    ih.append({"date": DATE, "lane": lane, "title": title, "url": url,
               "source_type": st, "published_or_updated": pub})
d["item_history"] = ih[-500:]  # prune beyond ~45 days of runs
d["last_updated"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
d["last_run"] = DATE
d["last_editorial_thesis"] = ("The frontier moved from answering to acting: OpenAI's Skydive streams your desktop to a model in real time, "
                              "banks and agent networks opened official rails, and the day's trust stories show where the safety net must sit — "
                              "in the platform, the workstation, and the certificate chain.")
runs = d.setdefault("daily_runs", [])
runs.append({"date": DATE, "lanes": list(LANES), "items": len(ITEMS),
             "published": "https://buildn-tech.github.io/daily-ingest/2026-12-15/"})
json.dump(d, open(P, "w"), indent=2, ensure_ascii=False)
print("coverage updated:", DATE, "lanes:", len(LANES), "items:", len(ITEMS), "history:", len(ih))
