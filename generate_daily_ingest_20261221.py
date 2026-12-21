#!/usr/bin/env python3
"""Generate 2026-12-21 daily ingest dossier: ledger, lane reports, dated overview."""
import json, os, datetime

BASE = "/root/Projects/daily-ingest-pages"
DATE = "2026-12-21"
D = DATE.replace("-", "")
OUT = os.path.join(BASE, DATE)
os.makedirs(OUT, exist_ok=True)

LEDGER = {
  "date": DATE,
  "generated_at": "2026-12-21T10:30:00+01:00",
  "editorial_thesis": "Anthropic's pretraining ban ruptured the frontier ecosystem, open architectures (Mistral 5) and hardware-backed identity are moving to fill the gap, and the operators who redesign work around AI — not just adopt it — capture the value.",
  "topic_groups": [
    {
      "slug": "anthropic-ecosystem-rupture",
      "title": "The Anthropic Rupture",
      "selection_rationale": "A major frontier provider publicly restricted research use of its model; user exit and crawler-blocking responses are immediate, new, and strategically relevant for Buildn's agent-stack posture.",
      "sources": [
        {"title": "Anthropic to block Claude from being used to pretrain new AI models (CNBC)", "url": "https://www.cnbc.com/2026/12/20/anthropic-ai-claude.html", "source_type": "news", "published_or_updated": "2026-12-20", "why_selected": "First major provider openly restricting research classes of work in its flagship model, the day before publication.", "usefulness": "Direct input for model-diversity and vendor-lock planning in Buildn's agent workflows."},
        {"title": "Goodbye, Anthropic (verne.sh)", "url": "https://verne.sh/goodbye-anthropic/", "source_type": "blog", "published_or_updated": "2026-12-20", "why_selected": "A maximal AI-spend power user publicly cancelling $5.9K/yr of subscriptions over the policy.", "usefulness": "Signal on how front-end-heavy agent workflows migrate off a locked provider."},
        {"title": "It's already too late (geohot)", "url": "https://geohot.github.io/blog/jekyll/update/2026/12/20/its-already-too-late.html", "source_type": "blog", "published_or_updated": "2026-12-20", "why_selected": "Contrarian economics read: IP-heavy businesses trend to zero under cheap intelligence.", "usefulness": "Sharpens Buildn positioning toward service- and leverage-based offers rather than IP moats."},
        {"title": "Block Anthropic source networks (LEXUGE/robotic)", "url": "https://github.com/LEXUGE/robotic", "source_type": "repo", "published_or_updated": "2026-12-20", "why_selected": "1.5K-point HN reaction: sites now hard-block frontier crawler networks at the network layer.", "usefulness": "A concrete control to know about for any owned web property."},
        {"title": "How I Got a Live Feed of Everyone's Gemini Chat Titles (Paul Koeck)", "url": "https://paul.koeck.dev/writeups/gemini-chat-titles", "source_type": "blog", "published_or_updated": "2026-12-19", "why_selected": "Unauthenticated IDOR in Google's Punctual watch feed streamed other users' chat titles; fixed, $31,337 bounty.", "usefulness": "Pattern for auditing long-lived server-push channels in Buildn's own surfaces."}
      ]
    },
    {
      "slug": "model-architecture-frontier",
      "title": "Model Architecture + Frontier",
      "selection_rationale": "Mistral 5 shipped a genuinely new open hybrid-sparse architecture this week; deep architecture reading is practical leverage for local inference decisions, distinct from the 2026-12-15 model-economics lane.",
      "sources": [
        {"title": "Mistral 5 Architecture Notes (Sebastian Raschka)", "url": "https://sebastianraschka.com/blog/2026/mistral-5-architecture-notes.html", "source_type": "blog", "published_or_updated": "2026-12-20", "why_selected": "Deep, measured teardown of the just-released Mistral 5 Flash/Nano (NemoChonk) hybrid sparse-MQA models.", "usefulness": "Grounded guidance for which open model actually fits a workstation/agent harness."},
        {"title": "Mistral 5: Nano and Flash (Mistral)", "url": "https://mistral.ai/news/mistral-5/", "source_type": "release", "published_or_updated": "2026-12-18", "why_selected": "Primary release: 422B-A24B Flash and 95B-A7B Nano, pretrained with NVIDIA's Nemotron coalition, open weights.", "usefulness": "Candidate open-weight models for local coding-agent serving."},
        {"title": "Mixture-of-Loops Transformer (arXiv 2611.34923)", "url": "https://arxiv.org/abs/2611.34923", "source_type": "paper", "published_or_updated": "2026-11", "why_selected": "Research signal pointing past softmax attention toward loop-based computation.", "usefulness": "Context for where hybrid architectures like Mistral 5 are heading."},
        {"title": "Iskierka — declarative synthetic-data language (wojfil/iskierka)", "url": "https://github.com/wojfil/iskierka", "source_type": "repo", "published_or_updated": "2026-12-20", "why_selected": "L-system-style language generating correlated natural-language/code pairs for model training data.", "usefulness": "Cheap, rule-governed synthetic data idea worth watching as datasets get restricted."}
      ]
    },
    {
      "slug": "identity-search-infra",
      "title": "Hardware Identity + Search Infra",
      "selection_rationale": "The PQC shift reached SSH tooling today (yubikey-agent v0.2.0), and a fast new open search engine launched; both are directly installable and under-covered lanes this month.",
      "sources": [
        {"title": "yubikey-agent, Now with Post-Quantum SSH Keys (Filippo Valsorda)", "url": "https://words.filippo.io/yubikey-agent-pqc/", "source_type": "blog", "published_or_updated": "2026-12-21", "why_selected": "Fresh v0.2.0 release generating per-server PQ SSH keys on YubiKey 4/5/6 hardware.", "usefulness": "Immediate, concrete hardening step for Buildn servers and dev workstations."},
        {"title": "Luxir — open source hybrid search engine (Yonik Seeley)", "url": "https://luxir.org/", "source_type": "product", "published_or_updated": "2026-12-20", "why_selected": "Solr's original author shipped a native full-text+vector+faceted engine with analytics; Apache 2.0.", "usefulness": "Self-hosted retrieval layer candidate for Buildn artifacts, notes, and client search."},
        {"title": "A 17 year old macOS bug (William Woodruff)", "url": "https://blog.yossarian.net/2026/12/20/a-17-year-old-macos-bug", "source_type": "blog", "published_or_updated": "2026-12-20", "why_selected": "install -C/chflags can make HFS-compressed files read as empty; surfaced during the eMudhra CA response.", "usefulness": "Caution for any macOS-side file-copy or certificate-bundle automation."},
        {"title": "anarlog — local-first AI meeting notepad (fastrepl)", "url": "https://github.com/fastrepl/anarlog", "source_type": "repo", "published_or_updated": "2026-12", "why_selected": "Trending open-source, bot-free meeting notepad: local transcription, SQLite storage, BYOK, MIT.", "usefulness": "Private meeting capture for client calls without third-party bots."}
      ]
    },
    {
      "slug": "operator-work-redesign",
      "title": "Operators Redesigning Work",
      "selection_rationale": "Strongest gap in the last month: no operator/business lane since mid-December. EY's 21,500-person study, a shipped VBA successor, and a design-practice talk give three different takes on redesigning work around AI.",
      "sources": [
        {"title": "EY Work Reimagined study: AI everywhere, value lost where work isn't redesigned", "url": "https://www.ey.com/en_gl/newsroom/2026/12/ey-study-finds-ai-is-everywhere-but-value-is-lost-where-work-hasnt-been-redesigned", "source_type": "news", "published_or_updated": "2026-12-09", "why_selected": "95% adoption vs 35% workflow redesign across 21,500 employees; the headline research finding of the month.", "usefulness": "Perfect framing for Buildn client proposals: sell workflow redesign, not tool adoption."},
        {"title": "It took me 13 years to build a successor to Excel VBA (xlwings)", "url": "https://www.xlwings.org/blog/it-took-me-13-years-to-build-a-vba-successor", "source_type": "blog", "published_or_updated": "2026-12-18", "why_selected": "xlwings Studio shipped as a real VBA replacement; a candid 13-year product-build story.", "usefulness": "Excel-bound client automation is a Buildn-adjacent opportunity; the essay is a product-craft lesson."},
        {"title": "Speculative Design in Unreasonable Times (Maggie Appleton)", "url": "https://maggieappleton.com/unreasonable-times", "source_type": "blog", "published_or_updated": "2026-12", "why_selected": "GitHub Next's design thesis: thicker interfaces than chat, malleable software for everyone.", "usefulness": "Directly informs Buildn OS product thinking on interfaces beyond chat threads."}
      ]
    }
  ]
}

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

CSS = """:root {
  --brand: #01dc82; --deep: #033330; --lime: #cfe66a; --red: #b3261e; --amber: #9a6700;
  --ink: #0f172a; --muted: #475569; --line: #e2e8f0; --bg: #fafaf9; --card: #ffffff;
  --serif: "Newsreader", Georgia, serif; --sans: "Plus Jakarta Sans", ui-sans-serif, system-ui, sans-serif;
}
* { box-sizing: border-box; }
body { margin: 0; background: var(--bg); color: var(--ink); font-family: var(--sans); line-height: 1.55; }
main { max-width: 64rem; margin: 0 auto; padding: 3rem 1.5rem; }
h1 { font-family: var(--serif); color: var(--deep); font-size: 2rem; font-weight: 600; margin: 0; }
h2 { font-family: var(--serif); color: var(--deep); font-size: 1.35rem; font-weight: 600; margin: 0 0 .5rem; }
h3 { font-family: var(--serif); color: var(--deep); font-size: 1.05rem; font-weight: 600; margin: 0 0 .25rem; }
a { color: #0a8f5b; }
p { margin: .35rem 0; font-size: .92rem; }
.readout { font-size: 1rem; color: var(--muted); max-width: 46rem; margin: .5rem 0 0; }
.wordmark { display: flex; align-items: center; gap: .6rem; font-weight: 700; color: var(--deep); letter-spacing: -0.01em; }
header { display: flex; flex-direction: column; gap: 1.25rem; margin-bottom: 2.5rem; }
section { display: flex; flex-direction: column; gap: 2rem; }
.card { background: var(--card); border: 1px solid var(--line); border-radius: .75rem; padding: 1.5rem; }
.badges { display: flex; flex-wrap: wrap; gap: .5rem; margin: .25rem 0 1rem; }
.badge { font-size: .7rem; text-transform: uppercase; letter-spacing: .06em; font-weight: 600;
         padding: .15rem .5rem; border-radius: .35rem; background: #f1f5f9; color: var(--muted); }
.badge.good { background: #dcfce7; color: #166534; }
.badge.warn { background: #fef3c7; color: var(--amber); }
.badge.spec { background: #e2e8f0; color: #334155; }
.badge.hot { background: #fee2e2; color: var(--red); }
.facts { font-family: ui-monospace, "SF Mono", Menlo, monospace; font-size: .8rem; color: var(--muted);
         margin: 0 0 1rem; padding: 0; list-style: none; }
.facts li { padding: .1rem 0; }
.diagram { border: 1px solid var(--line); border-radius: .5rem; background: #fff; padding: 1rem; margin: 1rem 0; }
.diagram svg { display: block; max-width: 100%; height: auto; }
.label { font-size: .7rem; text-transform: uppercase; letter-spacing: .08em; fill: var(--muted); color: var(--muted); }
.wins { margin: .5rem 0 0; padding-left: 1.1rem; }
.wins li { margin: .15rem 0; font-size: .9rem; }
.callout { border-left: 3px solid var(--amber); background: #fffbeb; color: #713f12;
           padding: .6rem .9rem; border-radius: .25rem; font-size: .9rem; margin-top: 1rem; }
.hl { background: color-mix(in srgb, var(--lime) 60%, transparent); padding: 0 .15em; }
.seam { stroke-dasharray: 4 4; } .accent { stroke: var(--red); }
.matrix td { padding: .45rem .6rem; font-size: .88rem; border-top: 1px solid var(--line); vertical-align: top; }
.matrix th { text-align: left; font-size: .7rem; text-transform: uppercase; letter-spacing: .06em; color: var(--muted); padding: .35rem .6rem; }
.trail { font-size: .85rem; color: var(--muted); }
.trail li { margin: .2rem 0; }
.grid2 { display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 1.5rem; }
.kicker { font-size: .72rem; text-transform: uppercase; letter-spacing: .1em; color: var(--muted); font-weight: 600; }"""

HEAD = """<!doctype html>
<html lang="en"><head><meta charset="utf-8" /><meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com" /><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Newsreader:opsz,wght@6..72,400;6..72,500;6..72,600&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap" rel="stylesheet" />
<style>{css}</style></head><body><main>
<header>
  <div class="wordmark"><svg viewBox="0 0 164 195" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" width="22"><path d="M117 194.5H0L12 73C17.47 66.63 21.30 65.46 28.5 64.5L34.5 0H151.5C158.44 4.40 161.28 7.18 163.5 13L153 119.5C148.80 127.15 144.97 129.55 135.5 130.5L131 184.5C127.71 190.35 125.13 192.98 117 194.5Z" fill="#01dc82"/><path d="M64 33L61 64.5H93.5L91 97H123L127.5 46.5C125.53 37.94 122.01 35.19 112.5 33H64Z" fill="#033330"/><path d="M37 147.5L41.5 98H74.5L71.5 129.5L104 130.5L100.5 162H49.5C41.82 159.35 39.68 155.53 37 147.5Z" fill="#033330"/></svg><span>Buildn</span></div>
  <div><div class="kicker">Daily Ingest Dossier &middot; {date}</div><h1>{title}</h1><p class="readout">{readout}</p></div>
</header>
<section id="cards">
"""

FOOT = """
</section>
{tail}
</main></body></html>"""

ARROW_DEFS = '<defs><marker id="a" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 z" fill="#94a3b8"/></marker></defs>'

def box(x, y, w, label, stroke="#cbd5e1", fill="#fff", yy=None):
    t = yy if yy is not None else y + 24
    return f'<rect x="{x}" y="{y}" width="{w}" height="40" rx="6" fill="{fill}" stroke="{stroke}"/><text x="{x+w/2}" y="{t}" text-anchor="middle" class="label">{esc(label)}</text>'

def arrow(x1, y, x2, accent=False):
    cls = ' class="accent seam"' if accent else ''
    return f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}"{cls} stroke="{"var(--red)" if accent else "#94a3b8"}" marker-end="url(#a)"/>'

# ---------- Lane A: Anthropic rupture ----------
A_READOUT = ("Anthropic's next Opus will refuse research help on LLM pretraining, tokenizers, and architectures — the first openly research-restrictive policy from a frontier provider. "
"Maximal users are cancelling, HN is at war over blocking Anthropic's crawler networks, and the strategic read for anyone shipping agent stacks is unambiguous: keep the model layer swappable.")
tail = """
<section id="matrix"><article class="card"><h2>Use-Case Matrix</h2>
<table class="matrix" style="width:100%;border-collapse:collapse">
<tr><th>Theme</th><th>Buildn OS</th><th>Client work</th><th>Agent workflows</th><th>Personal leverage</th></tr>
<tr><td>Provider policy risk</td><td>Keep model routing configurable</td><td>Contract for model swaps</td><td>Multi-provider agent harness</td><td>Avoid single-vendor spend</td></tr>
<tr><td>Crawler blocking</td><td>Decide ingest posture</td><td>Protect client sites</td><td>Respect / expect 403s</td><td>Apply to own properties</td></tr>
<tr><td>Server-push leaks</td><td>Audit Punctual-like channels</td><td>Feed lessons into security reviews</td><td>Assume cross-tenant risk</td><td>Bounty-hunting pattern</td></tr>
</table></article></section>
<section id="actions"><article class="card"><h2>Top Actions</h2><ol class="wins">
<li>Verify your agent stack runs at parity on a second provider this week.</li>
<li>Review LEXUGE/robotic before deciding a stance for buildn.tech.</li>
<li>Add Punctual-style watch channels to your security-audit checklist.</li></ol></article></section>
<section id="trail"><article class="card"><h2>Source Trail</h2><ul class="trail">
<li><a href="https://www.anthropic.com/news/expanding-safeguards-ai-research">Anthropic: Expanding Safeguards for AI Research</a></li>
<li><a href="https://www.cnbc.com/2026/12/20/anthropic-ai-claude.html">CNBC: Anthropic to block Claude from pretraining new models</a></li>
<li><a href="https://verne.sh/goodbye-anthropic/">verne.sh: Goodbye, Anthropic</a></li>
<li><a href="https://geohot.github.io/blog/jekyll/update/2026/12/20/its-already-too-late.html">geohot: It's already too late</a></li>
<li><a href="https://github.com/LEXUGE/robotic">LEXUGE/robotic: Block known Anthropic source networks</a></li>
<li><a href="https://paul.koeck.dev/writeups/gemini-chat-titles">Paul Koeck: Gemini chat titles leak write-up</a></li>
</ul></article></section>
"""

cards_a = []
cards_a.append(f"""
<article class="card"><h2>The Policy Itself</h2><div class="badges"><span class="badge hot">Breaking</span><span class="badge">Policy</span></div>
<ul class="facts"><li>Announced: 2026-12-20 (late Friday)</li><li>Scope: pretraining data, tokenizers, architectures, optimizers, scaling — at all sizes</li><li>Context: ANT market cap crossed $2T on 2026-12-18</li></ul>
<div class="diagram"><svg viewBox="0 0 620 90" role="img" aria-label="Claude refuses research work; researcher migrates to open models">{ARROW_DEFS}
{box(8, 25, 150, "Researcher")}
{arrow(158, 45, 218)}
{box(218, 25, 140, "Claude (Opus)", stroke="var(--red)")}
{arrow(358, 45, 418, accent=True)}
{box(418, 25, 190, "Open weights (Mistral/DeepSeek)", yy=45)}
</svg></div>
<p><span class="hl">Problem:</span> Anthropic's stated aim is preventing uncontrollable capability gains; critics (Hugging Face's Delangue, NVIDIA's Huang) read it as concentrating power and slowing legitimate research.</p>
<p><span class="hl">Opportunity:</span> every restriction on the closed frontier raises the practical value of open-weight parity — Mistral 5 shipped into exactly this gap days earlier.</p>
<ul class="wins"><li>First openly research-restrictive frontier policy.</li><li>Expected to be unpopular, by their own admission.</li><li>Directly boosts open-weight routing value.</li></ul></article>""")

cards_a.append(f"""
<article class="card"><h2>User Exit Is Real, Not Rhetorical</h2><div class="badges"><span class="badge warn">Signal</span><span class="badge">Growth</span></div>
<ul class="facts"><li>verne.sh: $5,945.90 spent since Mar 2024</li><li>Cancelled all Claude Ultra, exported data, deleted the app</li><li>Hated losing Fable for front-end design — left anyway</li></ul>
<div class="diagram"><svg viewBox="0 0 620 90" role="img" aria-label="Subscription value vs trust: trust failure outweighs capability">{ARROW_DEFS}
{box(8, 25, 130, "Max spend user")}
<text x="220" y="50" text-anchor="middle" class="label">trust breach</text>
{arrow(138, 45, 300, accent=True)}
{box(300, 25, 150, "Full cancel + export")}
{arrow(450, 45, 510)}
{box(510, 25, 100, "Alt stack")}
</svg></div>
<p>Trust is the binding constraint on frontier subscriptions, not capability or price. A maximal user accepting worse front-end output to escape control is the strongest demand-side signal this month.</p>
<ul class="wins"><li>Capability premium has a trust ceiling.</li><li>Portability is now a purchasing criterion.</li></ul>
<div class="callout">geohot's counter-read: the outrage is the product — stock-pumping FUD — while open models already surpass the restricted surfaces. Watch actions, not statements.</div></article>""")

cards_a.append(f"""
<article class="card"><h2>Crawler Blocklists Go Mainstream</h2><div class="badges"><span class="badge spec">Opinionated tool</span><span class="badge">Infra</span></div>
<ul class="facts"><li>repo: LEXUGE/robotic</li><li>Blocks known Anthropic source networks</li><li>1544 points on HN, 620 comments, forked 106x</li></ul>
<div class="diagram"><svg viewBox="0 0 620 90" role="img" aria-label="Anthropic crawlers blocked at network edge">{ARROW_DEFS}
{box(8, 25, 150, "Anthropic nets")}
{arrow(158, 45, 230, accent=True)}
{box(230, 25, 160, "robotic blocklist")}
{arrow(390, 45, 450)}
{box(450, 25, 160, "Your web property")}
</svg></div>
<p>Whether you agree or not, the web is now fragmenting by which AI company you let read it. Owning a public property means choosing a stance deliberately.</p>
<ul class="wins"><li>Network-layer, not robots.txt.</li><li>Set a stance for buildn.tech and client sites.</li></ul></article>""")

cards_a.append(f"""
<article class="card"><h2>Server-Push Channels Are a Leak Class</h2><div class="badges"><span class="badge warn">Fixed, but pattern persists</span><span class="badge">Security</span></div>
<ul class="facts"><li>Reporter: Paul Koeck (Vienna)</li><li>Bug: Punctual watch matched public topic path, no user scope</li><li>Worked signed-out; streamed other users' Gemini chat titles live</li><li>Reward $31,337 &middot; reported 2026-09-07, fixed by 2026-11-19</li></ul>
<div class="diagram"><svg viewBox="0 0 620 90" role="img" aria-label="Browser opens unscoped watch, receives other users' updates">{ARROW_DEFS}
{box(8, 25, 130, "Browser watch")}
{arrow(138, 45, 200, accent=True)}
{box(200, 25, 140, "Punctual feed", stroke="var(--red)")}
{arrow(340, 45, 400, accent=True)}
{box(400, 25, 210, "Other users' chat titles")}
</svg></div>
<p>Long-lived server-push channels (WebChannel, SSE, websockets) drift toward missing tenant scoping as their path filters grow. If a watch matches a prefix, it must also match the owner.</p>
<ul class="wins"><li>Audit Buildn's real-time surfaces against this exact pattern.</li><li>Retest with no credentials — that's the killer test.</li></ul></article>""")

# ---------- Lane B: Model architecture ----------
B_READOUT = ("Mistral shipped two open hybrid models this week: 422B-A24B Flash and 95B-A7B Nano, co-pretrained with NVIDIA's Nemotron coalition. "
"Raschka's teardown shows sparse multi-query attention over a 1M-token window, hybrid linear attention, and honest local-inference numbers — Nano vs Qwen4 on a DGX Spark, measured.")
tail = """
<section id="matrix"><article class="card"><h2>Use-Case Matrix</h2>
<table class="matrix" style="width:100%;border-collapse:collapse">
<tr><th>Theme</th><th>Buildn OS</th><th>Client work</th><th>Agent workflows</th><th>Personal leverage</th></tr>
<tr><td>Open-weight serving</td><td>Embeddings/critique tier</td><td>On-prem deployments</td><td>Nano as router worker</td><td>Local coding-agent model</td></tr>
<tr><td>Sparse attention</td><td>Long-context artifact search</td><td>Document-heavy pipelines</td><td>1M-context agents</td><td>Understand cost curve</td></tr>
<tr><td>Synthetic data</td><td>Skill-corpus generation</td><td>Domain data without leak risk</td><td>Rule-governed training pairs</td><td>Worth a prototype</td></tr>
</table></article></section>
<section id="actions"><article class="card"><h2>Top Actions</h2><ol class="wins">
<li>Read the architecture gallery diff for Flash vs Nano side by side.</li>
<li>Check whether Nano 95B-A7B fits your local rig and serves a coding agent.</li>
<li>Bookmark Iskierka for a rule-governed synthetic-data experiment.</li></ol></article></section>
<section id="trail"><article class="card"><h2>Source Trail</h2><ul class="trail">
<li><a href="https://sebastianraschka.com/blog/2026/mistral-5-architecture-notes.html">Raschka: Mistral 5 Architecture Notes</a></li>
<li><a href="https://mistral.ai/news/mistral-5/">Mistral: Mistral 5. Nano and Flash</a></li>
<li><a href="https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview">HF: NemoChonk-Flash-422B-A24B-Preview</a></li>
<li><a href="https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview">HF: NemoChonk-Nano-95B-A7B-Preview</a></li>
<li><a href="https://arxiv.org/abs/2611.34923">arXiv: Mixture-of-Loops Transformer</a></li>
<li><a href="https://github.com/wojfil/iskierka">wojfil/iskierka</a></li>
</ul></article></section>
"""

cards_b = []
cards_b.append(f"""
<article class="card"><h2>Mistral 5 Flash: 422B-A24B, Hybrid Sparse Attention</h2><div class="badges"><span class="badge good">Open weights</span><span class="badge">Release</span><span class="badge warn">Preview</span></div>
<ul class="facts"><li>422B total / ~24B active per token</li><li>52 decoder blocks: 36 MoE, 4 dense FFN, 12 no-FFN</li><li>Only a minority of blocks use softmax attention</li><li>Sparse indexer selects up to 2,048 positions per token</li></ul>
<div class="diagram"><svg viewBox="0 0 640 100" role="img" aria-label="Each token attends to 2048 of 1M positions">{ARROW_DEFS}
{box(8, 30, 140, "Token query")}
{arrow(148, 50, 208)}
{box(208, 30, 150, "Sparse indexer")}
{arrow(358, 50, 418)}
{box(418, 30, 210, "2,048 / 1M positions", yy=50)}
</svg></div>
<p>At a full 1M-token context each query head attends to about <span class="hl">0.2% of tokens</span>. MQA shares one key/value head across all query heads; DeepSeek-style sparse selection is shared across heads too. This is the recipe modern long-context open models converge on.</p>
<ul class="wins"><li>MQA = extreme GQA: single K/V head.</li><li>Sparse mask shared across all query heads.</li><li>Nemotron-coalition lineage, familiar hybrid design.</li></ul></article>""")

cards_b.append(f"""
<article class="card"><h2>Nano on a DGX Spark: Measured, Not Marketed</h2><div class="badges"><span class="badge good">Real numbers</span><span class="badge">Local inference</span></div>
<ul class="facts"><li>Nano 95B-A7B: ~21.8 GiB peak, 54.7 tok/s generation</li><li>vs Qwen4 (Xhigh): 34.4 GiB less RAM, ~2.5x faster</li><li>1M context raises Nano to 77.5 GiB</li><li>AA Intelligence Index: Nano (Max) &gt; Qwen4 (Xhigh) on quality</li></ul>
<div class="diagram"><svg viewBox="0 0 640 130" role="img" aria-label="Nano vs Qwen4: RAM and speed tradeoff">
<text x="16" y="20" class="label">Peak RAM (GiB)</text>
<rect x="16" y="30" width="150" height="18" rx="4" fill="var(--brand)"/><text x="172" y="44" class="label">Qwen4 21.8</text>
<rect x="16" y="56" width="560" height="18" rx="4" fill="#f1f5f9" stroke="#cbd5e1"/><text x="582" y="70" class="label">Nano 56.2</text>
<text x="16" y="100" class="label">Generation speed: Qwen4 ~2.5x faster, Nano higher quality at Max effort</text>
</svg></div>
<p>The honest takeaway: quality-per-active-parameter is impressive, but the n-gram/speculative machinery costs RAM and speed. Pick by workload — quality-critical drafting vs throughput-critical routing.</p>
<ul class="wins"><li>7B active keeps Nano cheap per token.</li><li>Hybrid attention keeps the KV cache small.</li><li>Context length dominates memory cost.</li></ul>
<div class="callout">Speeds are single warm runs on a DGX Spark with llama.cpp — directional, not benchmark-grade.</div></article>""")

cards_b.append(f"""
<article class="card"><h2>Where the Field Is Heading</h2><div class="badges"><span class="badge spec">Research</span><span class="badge">Signal</span></div>
<ul class="facts"><li>arXiv 2611.34923: Mixture-of-Loops Transformer</li><li>Iskierka: L-system-style correlated NL/code pair generator (MIT, header-only C++)</li><li>HN: 105 and 79 points respectively</li></ul>
<div class="diagram"><svg viewBox="0 0 640 90" role="img" aria-label="Softmax attention to hybrid to loops">{ARROW_DEFS}
{box(8, 25, 170, "Softmax attention")}
{arrow(178, 45, 238)}
{box(238, 25, 170, "Hybrid + sparse (Mistral 5)")}
{arrow(408, 45, 468)}
{box(468, 25, 160, "Loop-based computation")}
</svg></div>
<p>Mistral 5 is the mainstream proof of the hybrid trend; Mixture-of-Loops sketches the next step. Iskierka is orthogonal: deterministic, rule-governed synthetic training pairs — cheap correlated data as open datasets tighten.</p>
<ul class="wins"><li>Hybrid architecture is now table stakes.</li><li>Watch loop-based designs for 2027.</li><li>Synthetic-data languages fill restricted-data gaps.</li></ul></article>""")

# ---------- Lane C: identity + search infra ----------
C_READOUT = ("The post-quantum shift reached SSH tooling: yubikey-agent v0.2.0 ships per-server PQ key selection on YubiKey hardware. "
"Around it, a fast new open search engine from Solr's original author, a 17-year-old macOS file-flag bug, and a local-first meeting notepad — all installable this week.")
tail = """
<section id="matrix"><article class="card"><h2>Use-Case Matrix</h2>
<table class="matrix" style="width:100%;border-collapse:collapse">
<tr><th>Theme</th><th>Buildn OS</th><th>Client work</th><th>Agent workflows</th><th>Personal leverage</th></tr>
<tr><td>SSH / PQC</td><td>Server access hardening</td><td>Compliance-friendly auth</td><td>Agent SSH with touch consent</td><td>Upgrade your own keys</td></tr>
<tr><td>Hybrid search</td><td>Artifact/notes search</td><td>Site + doc search</td><td>Retrieval tool for agents</td><td>Personal knowledge base</td></tr>
<tr><td>Local-first capture</td><td>Meeting notes into OS</td><td>Client-call summaries</td><td>SQLite = agent-readable</td><td>Granola without the bot</td></tr>
</table></article></section>
<section id="actions"><article class="card"><h2>Top Actions</h2><ol class="wins">
<li>Install yubikey-agent v0.2.0 and rerun -setup today.</li>
<li>Drop Luxir into a scratch dir and index your own notes.</li>
<li>Audit any macOS CI steps that copy files with flag-preservation.</li></ol></article></section>
<section id="trail"><article class="card"><h2>Source Trail</h2><ul class="trail">
<li><a href="https://words.filippo.io/yubikey-agent-pqc/">Filippo Valsorda: yubikey-agent PQ SSH keys</a></li>
<li><a href="https://github.com/FiloSottile/yubikey-agent">FiloSottile/yubikey-agent</a></li>
<li><a href="https://luxir.org/">Luxir</a> &middot; <a href="https://github.com/luxir-search/luxir">GitHub</a></li>
<li><a href="https://blog.yossarian.net/2026/12/20/a-17-year-old-macos-bug">yossarian.net: A 17 year old macOS bug</a></li>
<li><a href="https://github.com/fastrepl/anarlog">fastrepl/anarlog</a></li>
</ul></article></section>
"""

cards_c = []
cards_c.append(f"""
<article class="card"><h2>yubikey-agent v0.2.0: PQ Keys, Per-Server Choice</h2><div class="badges"><span class="badge good">Ship it</span><span class="badge">Security</span><span class="badge">Released 2026-12-21</span></div>
<ul class="facts"><li>ssh-mldsa44-ed25519: OpenSSH 10.6 (Oct 2026)</li><li>ssh-mldsa87-p384: on master, not in distros yet</li><li>Ed25519 in hardware: YubiKey 5.7+ only (PIV)</li><li>Rule: never put all keys on the same server</li></ul>
<div class="diagram"><svg viewBox="0 0 640 110" role="img" aria-label="Agent offers three key types per server">{ARROW_DEFS}
{box(8, 15, 150, "yubikey-agent v0.2.0", yy=35)}
<line x1="83" y1="55" x2="83" y2="70" stroke="#94a3b8" marker-end="url(#a)"/>
{box(8, 70, 150, "Hardware touch = consent", yy=90)}
{arrow(158, 90, 218)}
{box(218, 70, 400, "ML-DSA-44+Ed25519 (new) &middot; ML-DSA-87+P-384 (soon) &middot; P-384 (legacy)", yy=90)}
</svg></div>
<p>No one-size-fits-all SSH key type survives the PQ transition. The agent now generates a small set — strongest PQ option per YubiKey generation — and offers them all, so each server gets the most secure key it supports. Authentication is as weak as the weakest option in <span class="hl">authorized_keys</span>.</p>
<ul class="wins"><li>One-touch consent per login stays.</li><li>Hybrid: PQ half as secret, EC half in hardware.</li><li>10-minute migration, big posture win.</li></ul>
<div class="callout">ssh-copy-id uploads every offered key — pick keys manually per server.</div></article>""")

cards_c.append(f"""
<article class="card"><h2>Luxir: Full-Text + Vector + Facets, One Engine</h2><div class="badges"><span class="badge good">Open source</span><span class="badge">Self-hosted</span><span class="badge">Apache 2.0</span></div>
<ul class="facts"><li>Author: Yonik Seeley (created Apache Solr)</li><li>Native, no GC, immutable memory-mapped segments</li><li>HTTP/JSON on :9400; field types from suffix (title_t, year_i)</li><li>HN: 141 points, front page</li></ul>
<div class="diagram"><svg viewBox="0 0 640 100" role="img" aria-label="Documents into Luxir, searched full-text vector faceted">{ARROW_DEFS}
{box(8, 30, 150, "JSONL docs")}
{arrow(158, 50, 218)}
{box(218, 30, 150, "Luxir engine")}
{arrow(368, 50, 428)}
{box(428, 30, 200, "full-text / vector / facets", yy=50)}
</svg></div>
<p>Designed to scale up first: SIMD postings and scoring, block-max pruning, work-stealing across cores. For anything where you'd otherwise glue Postgres FTS to a vector store, this is a serious single-binary alternative.</p>
<ul class="wins"><li>One engine replaces a two-system retrieval stack.</li><li>curl and JSON — agents can drive it directly.</li><li>Cheaper per query than cloud-inefficiency forever.</li></ul></article>""")

cards_c.append(f"""
<article class="card"><h2>Two Small Traps</h2><div class="badges"><span class="badge warn">Caution</span><span class="badge">macOS / capture</span></div>
<ul class="facts"><li>macOS bug: install -C / chflags can empty HFS-compressed files (since ~2009)</li><li>Found during the eMudhra intermediate-CA compromise response</li><li>anarlog: MIT, Rust/GPUI, local SQLite, BYOK, no meeting bot</li></ul>
<div class="diagram"><svg viewBox="0 0 640 90" role="img" aria-label="Copy with flag reset turns compressed file empty">{ARROW_DEFS}
{box(8, 25, 160, "Compressed file")}
{arrow(168, 45, 228, accent=True)}
{box(228, 25, 170, "install -C / chflags", stroke="var(--red)")}
{arrow(398, 45, 458, accent=True)}
{box(458, 25, 170, "Appears empty", stroke="var(--red)")}
</svg></div>
<p>The macOS bug matters exactly when you're shipping cert-bundle fixes — the same files that carry HFS compression. And anarlog is the practical counterweight: meeting capture that never leaves your machine and lands in SQLite your agents can already read.</p>
<ul class="wins"><li>Check CI copy steps that reset file flags.</li><li>anarlog = private Granola alternative.</li><li>SQLite storage means zero integration work.</li></ul></article>""")

# ---------- Lane D: operator redesign ----------
D_READOUT = ("EY's 21,500-employee study lands the month's most quotable number: 95% of employees use AI, only 35% work in redesigned workflows — and AI-confident employees are 8x more likely to report high organizational performance. "
"Two practical complements: xlwings Studio shipping as a real VBA successor, and GitHub Next's design thesis on interfaces beyond chat.")
tail = """
<section id="matrix"><article class="card"><h2>Use-Case Matrix</h2>
<table class="matrix" style="width:100%;border-collapse:collapse">
<tr><th>Theme</th><th>Buildn OS</th><th>Client work</th><th>Agent workflows</th><th>Personal leverage</th></tr>
<tr><td>Work redesign</td><td>Shape task templates</td><td>Sell redesign, not tools</td><td>Define the work, then automate</td><td>Time-block around leverage</td></tr>
<tr><td>Excel automation</td><td>—</td><td>xlwings Studio offers</td><td>Python over macros</td><td>13-year persistence lesson</td></tr>
<tr><td>Interface bets</td><td>Thicker than chat</td><td>Review surfaces</td><td>Manage outcomes not threads</td><td>Speculate deliberately</td></tr>
</table></article></section>
<section id="actions"><article class="card"><h2>Top Actions</h2><ol class="wins">
<li>Steal the 95/35 stat for the next client proposal deck.</li>
<li>Map one client workflow worth redesigning, not just accelerating.</li>
<li>Skim Appleton's three GitHub Next bets for Buildn OS interface thinking.</li></ol></article></section>
<section id="trail"><article class="card"><h2>Source Trail</h2><ul class="trail">
<li><a href="https://www.ey.com/en_gl/newsroom/2026/12/ey-study-finds-ai-is-everywhere-but-value-is-lost-where-work-hasnt-been-redesigned">EY Work Reimagined press release</a></li>
<li><a href="https://www.xlwings.org/blog/it-took-me-13-years-to-build-a-vba-successor">xlwings: 13 years to a VBA successor</a></li>
<li><a href="https://marketplace.microsoft.com/en-us/product/WA200008175">xlwings Studio on Microsoft Marketplace</a></li>
<li><a href="https://maggieappleton.com/unreasonable-times">Maggie Appleton: Speculative Design in Unreasonable Times</a></li>
</ul></article></section>
"""

cards_d = []
cards_d.append(f"""
<article class="card"><h2>The 95/35 Gap</h2><div class="badges"><span class="badge good">Headline research</span><span class="badge">Operators</span></div>
<ul class="facts"><li>21,500 employees &middot; 70+ countries &middot; 19 sectors</li><li>AI use at work: 75% (2024) &rarr; 95% (2026); daily use 23% &rarr; 68%</li><li>Workflows redesigned around AI: 35%</li><li>46% understand their org's AI strategy</li></ul>
<div class="diagram"><svg viewBox="0 0 640 110" role="img" aria-label="Adoption at 95 percent versus redesign at 35 percent">
<text x="16" y="22" class="label">Adoption vs redesign</text>
<rect x="16" y="32" width="580" height="20" rx="4" fill="var(--brand)"/><text x="480" y="47" class="label">AI used: 95%</text>
<rect x="16" y="60" width="207" height="20" rx="4" fill="#fef3c7"/><text x="232" y="75" class="label">Workflows redesigned: 35%</text>
</svg></div>
<p>Tools stopped being the differentiator. AI-confident employees — backed by organizational support — are <span class="hl">8x more likely</span> to report high performance than AI-cautious ones. The dividing line is deliberate redesign of work, not license count.</p>
<ul class="wins"><li>Adoption is universal; redesign is rare.</li><li>Value concentrates in supported, confident teams.</li><li>Perfect client-proposal framing for Buildn.</li></ul></article>""")

cards_d.append(f"""
<article class="card"><h2>xlwings Studio: A 13-Year VBA Successor Ships</h2><div class="badges"><span class="badge good">Shipped</span><span class="badge">Client work</span></div>
<ul class="facts"><li>First commit 2013-12-15; Studio (ex-Lite) now on MS Marketplace</li><li>Free install, Python in Excel, file-local automation</li><li>VBA's four wins: ships with Excel, code in file, one language, beginner-friendly</li><li>Python in Excel misses native UDFs and workbook automation</li></ul>
<div class="diagram"><svg viewBox="0 0 640 100" role="img" aria-label="VBA strengths, Python successor">{ARROW_DEFS}
{box(8, 30, 160, "VBA (2000-era, unsafe)")}
{arrow(168, 50, 228, accent=True)}
{box(228, 30, 180, "xlwings Studio (2026)", stroke="var(--brand)", yy=50)}
{arrow(408, 50, 468)}
{box(468, 30, 160, "Same file, real Python")}
</svg></div>
<p>The candid engineering history is the product lesson: replacing VBA took 13 years because it meant matching four product properties, not just swapping a language. For Excel-heavy clients, this is a modern automation offer that survives Microsoft's macro blocks.</p>
<ul class="wins"><li>Finance/ops clients: strong entry wedge.</li><li>Product-craft masterclass in one essay.</li></ul></article>""")

cards_d.append(f"""
<article class="card"><h2>Designing Beyond Chat</h2><div class="badges"><span class="badge spec">Directional</span><span class="badge">Product</span></div>
<ul class="facts"><li>Speaker: Maggie Appleton, GitHub Next</li><li>Venue: LGTM, GitHub's internal design conference</li><li>Core claim: capabilities shift faster than design cycles</li></ul>
<div class="diagram"><svg viewBox="0 0 640 90" role="img" aria-label="Chat threads evolve to thick interfaces and malleable software">{ARROW_DEFS}
{box(8, 25, 170, "Chat thread per task")}
{arrow(178, 45, 238)}
{box(238, 25, 180, "Thicker interfaces")}
{arrow(418, 45, 478)}
{box(478, 25, 150, "Malleable software")}
</svg></div>
<p>GitHub Next's three bets: complex problems need interfaces thicker than chat; we graduate out of managing individual threads; software becomes malleable enough that everyone runs their own version. That maps almost one-to-one onto Buildn OS's artifacts-over-chat structure — worth reading as external validation.</p>
<ul class="wins"><li>Anchor decisions on durable bets, not today's limits.</li><li>Build environments for higher-quality thought.</li></ul></article>""")

def lane_file(slug, title, readout, cards, tail):
    html = HEAD.format(title=f"Daily Ingest Dossier — {title}", css=CSS, date=DATE, readout=readout) + "\n".join(cards) + FOOT.format(tail=tail)
    path = os.path.join(OUT, f"daily-ingest-{slug}.html")
    open(path, "w").write(html)
    return path

paths = {
    "anthropic-ecosystem-rupture": lane_file("anthropic-ecosystem-rupture", "The Anthropic Rupture", A_READOUT, cards_a, tail),
    "model-architecture-frontier": lane_file("model-architecture-frontier", "Model Architecture + Frontier", B_READOUT, cards_b, tail),
    "identity-search-infra": lane_file("identity-search-infra", "Hardware Identity + Search Infra", C_READOUT, cards_c, tail),
    "operator-work-redesign": lane_file("operator-work-redesign", "Operators Redesigning Work", D_READOUT, cards_d, tail),
}

LANES = [
    ("anthropic-ecosystem-rupture", "The Anthropic Rupture",
     "Frontier provider restricts research use; users exit; the web fragments by which AI may crawl it.",
     "Keep the model layer swappable. Read the policy, then read the exits — both are demand-side signals for open-weight routing."),
    ("model-architecture-frontier", "Model Architecture + Frontier",
     "Mistral 5 Flash/Nano ship a hybrid sparse-MQA architecture with honest local numbers.",
     "Open weights keep closing the quality gap. Nano (95B-A7B, ~22 GiB) is a realistic local agent worker."),
    ("identity-search-infra", "Hardware Identity + Search Infra",
     "PQ SSH keys land on YubiKey hardware; Luxir ships a native hybrid search engine.",
     "Two install-today wins: yubikey-agent v0.2.0 for server auth, Luxir for self-hosted retrieval."),
    ("operator-work-redesign", "Operators Redesigning Work",
     "EY: 95% AI adoption, 35% workflow redesign, 8x performance gap for supported teams.",
     "Sell workflow redesign, not tool adoption — the market's own research says that's where value survives."),
]

# dated overview
overview_cards = "\n".join(f"""
<article class="card"><div class="badges"><span class="badge good">Lane {i+1}</span></div>
<h2><a href="daily-ingest-{slug}.html">{esc(title)}</a></h2>
<p>{esc(summ)}</p><p><span class="hl">Read:</span> {esc(read)}</p>
<p><a href="daily-ingest-{slug}.html">Open dossier &rarr;</a></p></article>""" for i, (slug, title, summ, read) in enumerate(LANES))

overview = HEAD.format(title="Daily Ingest Dossier — Overview", css=CSS, date=DATE, readout="Six days of signal distilled into four lanes: a frontier-policy rupture, a new open architecture, installable security and search tooling, and the month's sharpest operator research.") + """<section id="top"><article class="card"><h2>Top Three Today</h2><ol class="wins">
<li><a href="daily-ingest-identity-search-infra.html">yubikey-agent v0.2.0</a> — PQ SSH keys on hardware, installable in ten minutes.</li>
<li><a href="daily-ingest-anthropic-ecosystem-rupture.html">Anthropic's research restriction</a> — verify agent-stack provider parity this week.</li>
<li><a href="daily-ingest-operator-work-redesign.html">The 95/35 gap</a> — 8x performance edge for teams that redesign work; pitch redesign, not tools.</li>
</ol></article></section>
"""
ov_path = os.path.join(OUT, "index.html")
open(ov_path, "w").write(overview)

# ledger + lane index stub
json.dump(LEDGER, open(os.path.join(OUT, "ledger.json"), "w"), indent=2)

print("wrote:", *[paths[k] for k in paths], ov_path, sep="\n  ")
