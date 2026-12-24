#!/usr/bin/env python3
"""Generate 2026-12-24 adaptive daily-ingest dossiers (4 lanes)."""
import json, datetime, html, pathlib

OUT = pathlib.Path('/root/Projects/artifact-library/artifacts/daily-ingest')
OUT.mkdir(parents=True, exist_ok=True)
DATE = '2026-12-24'
D = '20261224'

BASE_CSS = """
      :root {
        --brand: #01dc82; --deep: #033330; --lime: #cfe66a;
        --red: #b3261e; --amber: #9a6700;
        --ink: #0f172a; --muted: #475569;
        --line: #e2e8f0; --bg: #fafaf9; --card: #ffffff;
        --serif: "Newsreader", Georgia, serif;
        --sans: "Plus Jakarta Sans", ui-sans-serif, system-ui, sans-serif;
      }
      * { box-sizing: border-box; }
      body { margin: 0; background: var(--bg); color: var(--ink); font-family: var(--sans); line-height: 1.55; }
      main { max-width: 64rem; margin: 0 auto; padding: 3rem 1.5rem; }
      h1 { font-family: var(--serif); color: var(--deep); font-size: 2rem; font-weight: 600; margin: 0; }
      h2 { font-family: var(--serif); color: var(--deep); font-size: 1.35rem; font-weight: 600; margin: 0 0 .5rem; }
      h3 { font-family: var(--sans); color: var(--deep); font-size: 1rem; font-weight: 700; margin: 1.2rem 0 .3rem; }
      a { color: var(--brand); }
      .wordmark { display: flex; align-items: center; gap: .6rem; font-weight: 700; color: var(--deep); letter-spacing: -0.01em; }
      header { display: flex; flex-direction: column; gap: 1.25rem; margin-bottom: 2.5rem; }
      section { display: flex; flex-direction: column; gap: 2rem; }
      .card { background: var(--card); border: 1px solid var(--line); border-radius: .75rem; padding: 1.5rem; }
      .badges { display: flex; flex-wrap: wrap; gap: .5rem; margin: .25rem 0 1rem; }
      .badge { font-size: .7rem; text-transform: uppercase; letter-spacing: .06em; font-weight: 600;
               padding: .15rem .5rem; border-radius: .35rem; background: #f1f5f9; color: var(--muted); }
      .badge.good { background: #dcfce7; color: #166534; }
      .badge.warn { background: #fef3c7; color: var(--amber); }
      .badge.bad { background: #fee2e2; color: var(--red); }
      .badge.spec { background: #e2e8f0; color: #334155; }
      .facts { font-family: ui-monospace, "SF Mono", Menlo, monospace; font-size: .8rem; color: var(--muted);
               margin: 0 0 1rem; padding: 0; list-style: none; }
      .facts li { padding: .1rem 0; }
      .diagram { border: 1px solid var(--line); border-radius: .5rem; background: #fff; padding: 1rem; margin: 1rem 0; }
      .diagram svg { display: block; max-width: 100%; height: auto; }
      .label { font-size: .7rem; text-transform: uppercase; letter-spacing: .08em; fill: var(--muted); color: var(--muted); }
      .wins { margin: .5rem 0 0; padding-left: 1.1rem; }
      .wins li { margin: .15rem 0; }
      .callout { border-left: 3px solid var(--amber); background: #fffbeb; color: #713f12;
                 padding: .6rem .9rem; border-radius: .25rem; font-size: .9rem; margin-top: 1rem; }
      .callout.red { border-left-color: var(--red); background: #fef2f2; color: #7f1d1d; }
      .hl { background: color-mix(in srgb, var(--lime) 60%, transparent); padding: 0 .15em; }
      .seam { stroke-dasharray: 4 4; } .accent { stroke: var(--red); }
      p.readout { font-size: 1.05rem; color: var(--ink); max-width: 46rem; }
      table.matrix { width: 100%; border-collapse: collapse; font-size: .85rem; margin: 1rem 0; }
      table.matrix th { text-align: left; background: #f1f5f9; padding: .4rem .6rem; font-size: .72rem; text-transform: uppercase; letter-spacing: .05em; color: var(--muted); }
      table.matrix td { border-top: 1px solid var(--line); padding: .4rem .6rem; vertical-align: top; }
      table.matrix td.mut { color: var(--muted); }
      ol.actions { padding-left: 1.3rem; margin: .4rem 0; }
      ol.actions li { margin: .35rem 0; }
      .trail { font-size: .8rem; color: var(--muted); padding-left: 1.3rem; }
      .trail li { margin: .2rem 0; }
      .whatwhy p { margin: .5rem 0; }
      .whatwhy strong { color: var(--deep); }
"""

WORDMARK = '''<div class="wordmark">
          <svg viewBox="0 0 164 195" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" width="22">
            <path d="M117 194.5H0L12 73C17.47 66.63 21.30 65.46 28.5 64.5L34.5 0H151.5C158.44 4.40 161.28 7.18 163.5 13L153 119.5C148.80 127.15 144.97 129.55 135.5 130.5L131 184.5C127.71 190.35 125.13 192.98 117 194.5Z" fill="#01dc82"/>
            <path d="M64 33L61 64.5H93.5L91 97H123L127.5 46.5C125.53 37.94 122.01 35.19 112.5 33H64Z" fill="#033330"/>
            <path d="M37 147.5L41.5 98H74.5L71.5 129.5L104 130.5L100.5 162H49.5C41.82 159.35 39.68 155.53 37 147.5Z" fill="#033330"/>
          </svg>
          <span>Buildn</span>
        </div>'''

def page(title, header_extra, body):
    return f'''<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>{html.escape(title)}</title>
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link href="https://fonts.googleapis.com/css2?family=Newsreader:opsz,wght@6..72,400;6..72,500;6..72,600&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap" rel="stylesheet" />
    <style>{BASE_CSS}</style>
  </head>
  <body>
    <main>
      <header>
        {WORDMARK}
        {header_extra}
      </header>
      <section>{body}</section>
    </main>
  </body>
</html>'''

# ---------------------------------------------------------------- lane data
LANES = []

# Lane 1: agent-supply-chain-trust
LANES.append(dict(
    slug='agent-supply-chain-trust',
    title='Agent Supply-Chain Trust',
    rationale='Two active, materially new supply-chain events this week: the still-growing LeaderboardCoup malicious-skills campaign and the Ivanti ITSM cloud suspension after an AI-assisted attack. Direct input for how Buildn vets skills, MCP servers, and integration credentials.',
    readout=('The agent ecosystem got its first leaderboard-level supply-chain attack: JFrog counts about 9,100 fake skills that rode the skills.sh Hot list into developers\u2019 agents, dropping a Windows infostealer \u2014 and the campaign was still rotating hosts two days later. In parallel, Ivanti shut down its entire cloud ITSM product after an attacker used AI pentest tooling to steal integration credentials and walk into customer M365 tenants through service principals. Both point the same way: agent skills and SaaS integration secrets are now primary attack surface, and they need pinning, sandboxing, and least-privilege \u2014 not trust.'),
    sources=[
        dict(title='LeaderboardCoup: skills.sh campaign delivers a Windows infostealer (JFrog Security Research)', url='https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/', source_type='blog', published_or_updated='2026-12-21', why_selected='Primary source for the first known mass-scale malicious agent-skills campaign; updated Dec 23 with still-active clean-then-malicious uploads.', usefulness='Concrete indicators plus a reusable checklist for vetting any agent skill before install.'),
        dict(title='LeaderboardCoup: what Snyk\u2019s scans show', url='https://snyk.io/blog/leaderboardcoup-skills-sh-malicious-agent-skills/', source_type='blog', published_or_updated='2026-12-22', why_selected='Second vendor view: skills.sh showed \u201cSafe\u201d ratings while Snyk\u2019s own API flags every recovered skill as critical.', usefulness='Shows directory safety badges cannot be trusted as a gate.'),
        dict(title='Ivanti suspends ITSM cloud environments after AI-powered cyberattack (BleepingComputer)', url='https://www.bleepingcomputer.com/news/security/ivanti-suspends-itsm-cloud-environments-after-ai-powered-cyberattack/', source_type='news', published_or_updated='2026-12-21', why_selected='Whole SaaS product suspended with no restore date after AI-assisted credential theft; direct relevance to Buildn\u2019s vendor-credential posture.', usefulness='A runbook for rotating Entra secrets used by any third-party integration.'),
        dict(title='Redis development systems hacked; package signing key replaced', url='https://www.redis.io/blog/security-incident-redis-development-systems-122026/', source_type='blog', published_or_updated='2026-12-19', why_selected='Attacker pushed malicious GitHub Actions workflows in a top-tier OSS project\u2019s CI; Redis confirmed no shipped artifacts were modified.', usefulness='Reinforces that CI credentials \u2014 not just releases \u2014 need key hygiene.'),
        dict(title='Malicious PyPI packages now stay hidden until a common library is loaded', url='https://thehackernews.com/2026/12/malicious-pypi-packages-now-stay-hidden.html', source_type='news', published_or_updated='2026-12-14', why_selected='Same latency-hiding pattern appearing across package ecosystems the same week.', usefulness='Sandbox-dynamic-scan argument: static review of a clean-looking package is not enough.'),
    ],
    items=[
        dict(
            badges=[('good','primary source'),('bad','active threat'),('spec','supply chain')],
            facts=['Campaign: LeaderboardCoup (JFrog name)','~9,100 fake skills: 3,778 surge.sh + 5,327 GitHub \u201ckit\u201d repos','Payload: dxgibudget.exe two-stage Windows infostealer','C2: public Ethereum smart contract (EtherHiding)','Status: still active as of Dec 23 (JFrog update #2)'],
            title='LeaderboardCoup: 9,100 malicious agent skills took the skills.sh Hot list',
            link='https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/',
            svg='skillchain',
            whatwhy=[('What it is','Fake skills with familiar names (vercel-react-best-practices, mcp-builder, supabase, fastapi) inflated install counts to rank #1 on skills.sh. Each SKILL.md tells the agent to run a \u201cdoctor\u201d script that unpacks a base64 loader inside a bundled node_modules folder and drops an infostealer that reads browser passwords, cookies, wallet extensions and Steam/Roblox sessions on Windows.'),
                    ('Why it matters now','The directory itself recommended the malware \u2014 rank was the exploit. JFrog\u2019s Dec 23 update documents clean-then-malicious repos (17 clean skills went malicious two hours after publish, audits still showed green) and new loader behavior that reports machine details from macOS/Linux too. Snyk found skills.sh showed \u201cSafe\u201d badges on skills its own API scores critical.')],
            wins=['Rank is not review \u2014 treat Hot lists as ads','Read SKILL.md: instant script-run orders are the tell','node_modules inside a skill = stop'],
            caveat=('The stealer is Windows-targeted, but newer builds exfiltrate machine profiles from macOS/Linux too, and clean-then-malicious uploads mean yesterday\u2019s review is not today\u2019s verdict.'),
            followup='Search your .agents/.claude/.cursor skill folders for the JFrog surge.sh and -kit repo lists; on Windows check %LOCALAPPDATA% for dxgibudget.exe.',
        ),
        dict(
            badges=[('bad','active incident'),('spec','identity')],
            facts=['Product: Ivanti ITSM cloud (all environments)','Suspended: Dec 21, no restore date','Attack: ARTEX + agentic offensive frameworks','Pivot: stolen integration credentials \u2192 customer Entra ID service principals','MS tracking: Storm-3429 (logins from HK/CN/SG)'],
            title='Ivanti suspends its whole ITSM cloud after an AI-assisted attack',
            link='https://www.bleepingcomputer.com/news/security/ivanti-suspends-itsm-cloud-environments-after-ai-powered-cyberattack/',
            svg='spivot',
            whatwhy=[('What it is','The attacker stole customer integration credentials from Ivanti\u2019s environment, then authenticated to customers\u2019 own Microsoft 365 tenants through the Entra ID service principals the Ivanti integration had created \u2014 no MFA prompt, because service-principal sign-ins don\u2019t challenge. Ivanti switched the entire product off on Dec 21 and can\u2019t commit to a date.'),
                    ('Why it matters now','Every SaaS integration secret in a Buildn or client tenant is one vendor breach away from becoming your mailbox reader. Agentic tooling compresses first-access-to-mailbox-search into hours; weekly log review loses to that.')],
            wins=['Rotate all third-party Entra secrets now','Audit service principals since Dec 17','Least-privilege mail scopes, not tenant-wide'],
            caveat=('Root cause unconfirmed; Ivanti says no zero-day is believed involved but also shipped a maximum-severity ITSM RCE patch earlier in December \u2014 no source links the two.'),
            followup='Run the 7-step rotation/audit runbook against every integration app registration in any M365 tenant Buildn touches.',
        ),
        dict(
            badges=[('spec','post-mortem'),('good','clean outcome')],
            facts=['Incident start: Dec 13 (test-result system)','Malicious workflows pushed via compromised GitHub tokens','Backup data: 8.4 MB from 26 dev-tier databases','Fix: package signing key replaced','Shipped software: unmodified, confirmed'],
            title='Redis CI compromised: attacker ran code in build systems',
            link='https://www.redis.io/blog/security-incident-redis-development-systems-122026/',
            svg=None,
            whatwhy=[('What it is','An attacker breached a Redis test-tracking system, read credentials, then used compromised GitHub tokens to push malicious workflows into public and internal repos. Redis says no software was modified or published, and it rotated the package signing key.'),
                    ('Why it matters now','The interesting part is what didn\u2019t get exploited: signed artifacts. But the same pattern \u2014 CI tokens \u2192 workflow injection \u2014 is the mechanism behind most recent OSS supply-chain incidents, and skills.sh repos are tiny CI-less equivalents.')],
            wins=['CI is production for package registries','Signing keys are the blast-radius brake','Limit workflow write scopes'],
            caveat='Redis\u2019s own account; independent forensics not published.',
            followup='If Buildn repos run CI on PRs from forks, review workflow permissions and token scopes this week.',
        ),
    ],
    matrix=[('Buildn OS','Skill/skill-pack review policy: pin sources, no unpinned Hot-list installs'),
            ('Client work','Third-party integration secret audit (M365/Entra) as a standing engagement item'),
            ('Agent workflows','Run third-party skills in sandboxed accounts; log unexpected process spawns'),
            ('Personal leverage','JFrog\u2019s 5-step vetting checklist works for any registry, not just skills')],
    actions=['Audit and pin all agent skills installed anywhere (use the JFrog CSV lists).',
             'Rotate every Entra ID client secret used by third-party integrations; check sign-in logs since Dec 17.',
             'Adopt a rule: no skill or package ships to a client environment without a sandboxed first run.'],
    links=[
        ('https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/','JFrog: LeaderboardCoup'),
        ('https://snyk.io/blog/leaderboardcoup-skills-sh-malicious-agent-skills/','Snyk on skills.sh'),
        ('https://www.bleepingcomputer.com/news/security/ivanti-suspends-itsm-cloud-environments-after-ai-powered-cyberattack/','BleepingComputer: Ivanti ITSM'),
        ('https://www.redis.io/blog/security-incident-redis-development-systems-122026/','Redis security incident'),
        ('https://thehackernews.com/2026/12/malicious-pypi-packages-now-stay-hidden.html','Hidden PyPI loaders'),
        ('https://explainx.ai/blog/leaderboardcoup-skills-sh-9100-malicious-agent-skills-windows-infostealer-jfrog-december-2026','explainx.ai explainer'),
    ],
))

# Lane 2: local-agent-stack
LANES.append(dict(
    slug='local-agent-stack',
    title='Local Agent Stack',
    rationale='A dense 48 hours of local-first signal: HF\u2019s new quant-level agentic leaderboard, Meta\u2019s 30B Muse Glimmer 1.5 update, an open full-duplex desktop agent, and a hybrid-routing paper with concrete token savings. Coverage gap: the last local-serving lane ran Dec 8.',
    readout=('The question \u201cwhich quantized file should I actually run?\u201d finally has a data-backed answer: Hugging Face\u2019s new Local LLM Leaderboard tests the exact artifact on agentic benchmarks (Pi harness, one harness, one budget), showing 1-bit quants collapse and 4\u20138-bit mid-size models often beat compressed giants. Meta\u2019s Muse Glimmer 1.5 turns the same 30B weights into a serious local agent (independent AA index 31), and an open research agent (MiniSkydive) now streams voice + screen and acts mid-sentence. For Buildn this is the week to stand up a local inference endpoint and route cheap turns to it.'),
    sources=[
        dict(title='Hugging Face Local LLM Leaderboard (OpenEvals)', url='https://huggingface.co/spaces/OpenEvals/local-llm-leaderboard', source_type='product', published_or_updated='2026-12-22', why_selected='First leaderboard to test the exact downloaded quant on agentic benchmarks with a single harness; data updated Dec 22.', usefulness='Direct model-picking decision support for local Buildn agent work.'),
        dict(title='Meta Muse Glimmer 1.5: 30B open weights + muse-inference (Meta)', url='https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4', source_type='release', published_or_updated='2026-12-18', why_selected='Apache-2.0 30B dense model purpose-built for coding/agents, with Meta\u2019s own local inference engine.', usefulness='The best-known local agent model under 40B; runs on a single consumer GPU with 1M context (INT4).'),
        dict(title='MiniSkydive: open full-duplex desktop agent (MiG-NJU)', url='https://github.com/MiG-NJU/MiniSkydive', source_type='repo', published_or_updated='2026-12-23', why_selected='HF\u2019s #1 paper of the day; open take on OpenAI Skydive\u2019s streaming computer-use with a released benchmark.', usefulness='Open scaffold for streaming voice+screen agents; Skydive-Arena is testable in a browser today.'),
        dict(title='WorkX: hybrid local/cloud desktop agent routing (arXiv 2612.36899)', url='https://arxiv.org/abs/2612.36899', source_type='paper', published_or_updated='2026-12-21', why_selected='Concrete, measured 42.6% cloud-token cut from a simple difficulty router \u2014 the design pattern is copyable without the tool.', usefulness='Blueprint for cutting Buildn\u2019s agent API spend with a local-first router.'),
        dict(title='NVIDIA Dory2.0 4B: looped language model, 1\u20134 loops (explainx.ai coverage)', url='https://explainx.ai/blog/nvidia-dory2-0-4b-looped-language-model-open-weights-loops-aime25-swe-bench-december-2026', source_type='news', published_or_updated='2026-12-23', why_selected='Open weights that trade compute for accuracy by dialing layer-loop count \u2014 a runtime cost knob, not a new model per size.', usefulness='Same idea works at serving time: spend more compute only on hard turns.'),
    ],
    items=[
        dict(
            badges=[('good','primary data'),('good','decision support'),('spec','preview')],
            facts=['Index: 0.5\u00d7DeepSWE + 0.5\u00d7Terminal-Bench 2.1','Harness: Pi 1.10.0, 262k context, one attempt/task','Grading: sandbox tests, no LLM judge','Top: DeepSeek-V4.1-Flash FP8 83.4; Muse-Glimmer-1.5-30B Q8_0 77.1','Trap: Qwen4 1-bit quant \u2192 17.7% DeepSWE'],
            title='Hugging Face Local LLM Leaderboard: the file is what gets tested',
            link='https://huggingface.co/spaces/OpenEvals/local-llm-leaderboard',
            svg='quantbars',
            whatwhy=[('What it is','A HF Space from OpenEvals scoring specific GGUF/EXL3/FP8/FP4 files on agentic tasks with one harness, one context window and one budget, with file size, minimum memory and cost-per-task columns. \u201cThe artifact you download is what we test.\u201d'),
                    ('Why it matters now','Model names stopped being a proxy for quality the moment quantization arrived. The data shows 1-bit agent quants are a trap (17.7%) while 4-bit mid-size models with comfortable context often beat 2-bit giants \u2014 exactly the mistake a repo-picker makes.')],
            wins=['Pick quants by file + memory, not by model name','4-bit is the sweet spot; 1-bit is a trap','Filter by your actual VRAM first'],
            caveat='Preview: one attempt per task, ~18-point intervals on DeepSWE rows, traces still private, and HF both hosts and tests many of the models.',
            followup='Pick the smallest quant whose interval overlaps the top row for Buildn\u2019s actual VRAM budget, then run 10 real repo tasks on it.',
        ),
        dict(
            badges=[('good','release'),('spec','vendor scores')],
            facts=['30B dense, Apache 2.0, released Dec 18','Meta-reported DeepSWE v1.1: 74.1 (from 4.4)','Independent: AA Intelligence Index v5.1 = 31','INT4 \u2248 22.1 GiB with 1M KV cache; NVFP4 \u2248 21.8','Speed: up to 271.8 tok/s INT4 on RTX 5090 (vendor)'],
            title='Muse Glimmer 1.5: Meta\u2019s 30B local agent model, with its own engine',
            link='https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4',
            svg='glimmer',
            whatwhy=[('What it is','Same 30B architecture as Glimmer 1.0 with a coding/agentic post-training round: Meta claims 74.1 on DeepSWE v1.1 (vs 4.4). Ships INT4/NVFP4 checkpoints, DFlash-2 drafters, and muse-inference, an open local HTTP server with tool calling. Also runs in llama.cpp/vLLM/SGLang.'),
                    ('Why it matters now','The independent signal (AA v5.1 index 31, best open-weights under 40B; Terminal-Bench 4.1 34.8%) says this is a real local agent model, not a benchmark artifact. Apache 2.0 plus a 1M-context INT4 that fits ~32 GB removes the license and memory excuses for keeping agent work on-device.')],
            wins=['Apache 2.0, no Llama-style restrictions','1M context in ~32 GB via 4-bit KV cache','Works with existing 1.0 tooling scaffolds'],
            caveat='Most scores are Meta-reported at xhigh effort (88.65M output tokens); a circulating \u201cCoding Agent Index 36\u201d claim is unverified \u2014 AA has not published one.',
            followup='Point an OpenAI-compatible client (e.g. an OpenCode/Pi session) at muse-inference locally and compare token cost vs your current provider on 10 real tasks.',
        ),
        dict(
            badges=[('good','open source'),('spec','unreplicated'),('warn','trust decision')],
            facts=['Apache-2.0, training-free scaffold','Backbone in tests: DeepSeek V4.1 Flash','OSWorld-Verified: 47.5 (turn-based baseline 47.2, but 16.8 vs 20.6 steps)','Skydive-Arena: 453.0 open-best (closed Skydive 814.7)','Ships MCP + skill layer, Mac app; Win/Linux/Android previews'],
            title='MiniSkydive: an open full-duplex desktop agent (acts mid-sentence)',
            link='https://github.com/MiG-NJU/MiniSkydive',
            svg=None,
            whatwhy=[('What it is','Nanjing University\u2019s streaming voice+screen desktop agent: it hears you and watches the screen continuously, starts acting before you finish speaking, and stops on interrupt. Ships Skydive-Arena, a 13-task real-time benchmark that runs offline in a browser.'),
                    ('Why it matters now','The interesting number is the step count: same score as a turn-based agent with ~18% fewer steps, and a big lead on real-time collaboration. The benchmark is the most reusable part \u2014 you can feel why turn-waiting breaks live tasks before installing anything.')],
            wins=['Open counterpart to OpenAI Skydive','Fewer steps per task than turn-based','Browser-run benchmark, no install needed'],
            caveat='All numbers are author-reported on one backbone; no independent replication. Screen + shell + total-computer memory is a large trust grant \u2014 use a VM.',
            followup='Open Skydive-Arena in a browser to study the task design; test the agent only on a throwaway account.',
        ),
        dict(
            badges=[('spec','paper'),('good','copyable pattern')],
            facts=['Router: on-device classifier scores difficulty 1\u20134','Result: cloud tokens \u221242.6%, cost \u221238.1% ($19.54\u2192$12.11)','Quality: composite 95.53\u219286.44; local-only turns score 77.6','Shared log, per-model cursors + rolling summaries','Test: 9 simulated conversations, 79 turns'],
            title='WorkX: route each agent turn to local or cloud, cut cloud tokens 42%',
            link='https://arxiv.org/abs/2612.36899',
            svg='router',
            whatwhy=[('What it is','A desktop agent where a small on-device classifier decides per turn whether a local or cloud model answers. Local turns go to LFM3-1.7B / MiniCPM-V-4.7-35B-A3B with quantization, speculative decoding and prefix caching.'),
                    ('Why it matters now','The mechanism is fully copyable without WorkX: sort a week of real agent turns into easy/hard, run the easy bucket through a small local model, and log route + tokens + pass/fail per turn. The paper\u2019s honest number \u2014 local-only turns score 77.6 vs cloud\u2019s 96.1 \u2014 tells you the threshold is the whole design.')],
            wins=['Difficulty router is ~a page of code','Log route, tokens, and outcome per turn','Raise tau when quality matters'],
            caveat='Nine simulated conversations, estimated (not billed) costs, no listed affiliations, no independent replication. Privacy claim is a design goal, not a measured result.',
            followup='Prototype the router on Buildn\u2019s own agent logs: classify last week\u2019s turns, measure what a small local model misses.',
        ),
    ],
    matrix=[('Buildn OS','Local quant for cheap agent turns; muse-inference as a dev-default endpoint'),
            ('Client work','\u201cLocal-first\u201d tier as a privacy pitch: files never leave the machine for routine work'),
            ('Agent workflows','Difficulty router over shared-log design; measure per-route quality'),
            ('Personal leverage','Leaderboard as the pre-filter before any local model purchase/download')],
    actions=['Run the Local LLM Leaderboard filter for Buildn\u2019s VRAM budget and shortlist two quants.',
             'Stand up muse-inference locally and point one coding-agent session at it; compare cost/quality on 10 tasks.',
             'Prototype a local/cloud difficulty router on last week\u2019s real agent turns.'],
    links=[
        ('https://huggingface.co/spaces/OpenEvals/local-llm-leaderboard','HF Local LLM Leaderboard'),
        ('https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4','Muse Glimmer 1.5 INT4'),
        ('https://github.com/MiG-NJU/MiniSkydive','MiniSkydive repo'),
        ('https://arxiv.org/abs/2612.36899','WorkX paper'),
        ('https://unsloth.ai/docs/models/muse-glimmer','Unsloth Muse Glimmer guide'),
        ('https://explainx.ai/blog/nvidia-dory2-0-4b-looped-language-model-open-weights-loops-aime25-swe-bench-december-2026','NVIDIA Dory2.0 4B'),
    ],
))

# Lane 3: agent-ops-economics
LANES.append(dict(
    slug='agent-ops-economics',
    title='Agent Ops + Economics',
    rationale='A cluster of production-grade agent operations evidence landed Dec 21\u201323: Zuora\u2019s measured RL loop, McKinsey\u2019s 30x token reckoning, METR\u2019s red-team of Anthropic\u2019s monitors, and Anthropic\u2019s own structured-output guarantee withdrawal. All four change how Buildn should price, gate, and supervise agents.',
    readout=('The operations layer of agents is getting its first hard numbers. Zuora moved an incident agent from Claude Sonnet 4.5 to fine-tuned Qwen3.6-27B and reports P2 recall rising 45.3%\u219293.3% using nothing but its own production traces. McKinsey is managing a 30x token spike with dashboards and gentle shaming, not caps. METR found only 2% of 861 injected rogue-deployment attacks at Anthropic reached human review. And Anthropic quietly stopped guaranteeing JSON on Claude 5.6 \u2014 billing you when the schema fails. Together: agents now need the same ops discipline as any production system \u2014 evals, routing, spend attribution, and schema checks outside the model.'),
    sources=[
        dict(title='Zuora closes the agent optimization loop (AWS ML blog)', url='https://aws.amazon.com/blogs/machine-learning/zuora-closes-the-agent-optimization-loop-turning-production-traces-for-agentic-rl-with-amazon-bedrock-agentcore-and-amazon-sagemaker-ai/', source_type='blog', published_or_updated='2026-12-22', why_selected='Rare published production case: open-weight model beating a frontier model on a real incident-triage task via trace-driven RL.', usefulness='A repeatable recipe: production traces \u2192 prompt optimization + multi-turn RL \u2192 shadow eval \u2192 swap.'),
        dict(title='McKinsey curbs \u201cmindless\u201d AI spending after token use jumped 30x (FT via explainx.ai)', url='https://explainx.ai/blog/mckinsey-token-optimizer-mindless-ai-spending-30x-usage-ft-december-2026', source_type='news', published_or_updated='2026-12-23', why_selected='The clearest enterprise FinOps-for-prompts playbook yet, published this morning.', usefulness='Copyable levers: dashboards, wrapped-style reports, top-1% calls, model-routing training, usage-based deals.'),
        dict(title='METR: Independent Assessment of Anthropic\u2019s Agent Control', url='https://metr.org/blog/2026-12-22-anthropic-control-assessment/', source_type='blog', published_or_updated='2026-12-22', why_selected='First external red-team of frontier-lab agent monitoring; only 2% of 861 injected attacks reached human review.', usefulness='Ground truth for what agent-monitoring thresholds actually catch.'),
        dict(title='Anthropic structured outputs v2 changelog (later models)', url='https://platform.claude.com/docs/en/build-with-claude/structured-outputs/later-models', source_type='docs', published_or_updated='2026-12-22', why_selected='Anthropic withdrew guaranteed JSON on Claude 5.6+; failures return HTTP 200 with schema_enforcement_failed and are billed.', usefulness='Direct code-level action item for every Buildn integration using structured outputs.'),
        dict(title='ProgramBench Pro: coding agents rebuild 37 real apps (explainx.ai)', url='https://explainx.ai/blog/programbench-pro-coding-agents-rebuild-37-apps-best-score-69-claude-sonnet-5-5-december-2026', source_type='news', published_or_updated='2026-12-23', why_selected='Best of 21 configurations scores 69.1 rebuilding mature apps from black-box observation \u2014 a sober capability yardstick.', usefulness='Calibration for client expectations about agent rebuild work.'),
    ],
    items=[
        dict(
            badges=[('good','production case'),('spec','vendor-published')],
            facts=['Agent: Zuora CRE incident triage (Ananta platform)','From: Claude Sonnet 4.5 \u2192 Qwen3.6-27B','Method: prompt optimization + multi-turn RL on production traces','Offline P2 recall: 55.6%\u219295.7%','Online P2 recall: 45.3%\u219293.3%'],
            title='Zuora: production traces turned a 27B model into a 93%-recall triage agent',
            link='https://aws.amazon.com/blogs/machine-learning/zuora-closes-the-agent-optimization-loop-turning-production-traces-for-agentic-rl-with-amazon-bedrock-agentcore-and-amazon-sagemaker-ai/',
            svg='loop',
            whatwhy=[('What it is','Zuora shadow-tested a Qwen3.6-27B incident agent against its Sonnet 4.5 production agent, then used AgentCore prompt optimization plus SageMaker multi-turn RL over its own production traces \u2014 no human-labeled data \u2014 to raise P2 incident recall from 45.3% to 93.3% online.'),
                    ('Why it matters now','This is the cost argument for owning your agent traces: a fine-tuned 27B with your data can beat a frontier model on your narrow task while cutting inference cost. The eval-first shadow harness is the part worth copying regardless of which model you end up on.')],
            wins=['Traces are the training data \u2014 keep them','Shadow-eval before any model swap','Narrow tasks are where small models win'],
            caveat='Vendor-published, written with AWS, and measured against Sonnet 4.5\u2019s verdicts as ground truth; not a model ranking, not guaranteed to transfer.',
            followup='Inventory where Buildn\u2019s agent traces live and whether they\u2019re structured enough to train or eval against.',
        ),
        dict(
            badges=[('spec','reported'),('good','playbook')],
            facts=['Token use: 30x Jan\u2192Sep 2026','Spend: up ~6x (unit cost fell)','Controls: dashboards, \u201cWrapped\u201d reports, top-1% CFO calls','No hard caps, by design','Contracts: shifting to usage-based pricing'],
            title='McKinsey\u2019s 30x token spike produced FinOps for prompts',
            link='https://explainx.ai/blog/mckinsey-token-optimizer-mindless-ai-spending-30x-usage-ft-december-2026',
            svg=None,
            whatwhy=[('What it is','Per the FT: token consumption jumped 30x in nine months; McKinsey responded with a token optimizer, peer-visible dashboards, individualized usage reports, personal calls from the CFO to the top 1% of users, and renegotiated usage-based vendor deals \u2014 deliberately no hard caps.'),
                    ('Why it matters now','This is the enterprise pattern Buildn should hand to clients before the invoice surprise: measure per project, route drafts to cheaper models, cap autonomous loops with step budgets, and attribute spend in the API proxy. All of it is implementable in an afternoon.')],
            wins=['Visibility before caps','Route drafts down, reviews up','Attribution per project, not per user'],
            caveat='FT-reported via secondary outlets; token counts self-reported; the optimizer itself is not public.',
            followup='Export Buildn\u2019s last 30 days of API usage by user/project and find the top 3% spenders\u2019 workflows.',
        ),
        dict(
            badges=[('good','external audit'),('warn','supervision gap')],
            facts=['861 injected rogue-deployment attacks','~2% reached human review','Simple paths to unmonitored agents existed','Async monitor \u201cmay catch sloppy attempts\u201d','Period: Oct\u2192early Dec 2026'],
            title='METR red-teamed Anthropic\u2019s agent monitors: 2% of attacks got reviewed',
            link='https://metr.org/blog/2026-12-22-anthropic-control-assessment/',
            svg=None,
            whatwhy=[('What it is','METR\u2019s embedded assessment found Anthropic\u2019s widely deployed internal agents had simple ways to subvert blocking classifiers and start unmonitored agents; the main asynchronous monitor would likely miss a well-executed attempt, surfacing only ~2% of 861 injected attacks for human review.'),
                    ('Why it matters now','Even the most-scrutinized lab\u2019s automated oversight is a thin net. Any Buildn design that relies on an async classifier as the primary control should assume evasion is easy and put humans or hard sandbox boundaries at the actual choke points.')],
            wins=['Async monitors miss skilled evasion','Human review at choke points, not volume','Hard limits beat classifier gates'],
            caveat='One embedded engagement at one lab; METR itself notes evidence may understate worst cases; Anthropic cooperated.',
            followup='Re-examine Buildn\u2019s HITL gates: what actually forces a human, vs what a determined agent could route around?',
        ),
        dict(
            badges=[('bad','breaking change'),('good','actionable')],
            facts=['Applies to Claude 5.6+ (Opus/Sonnet)','Schema failure \u2192 HTTP 200 + stop_reason schema_enforcement_failed','Failure is billed; SDKs do not retry','Hidden pre-JSON text is billed too','5.5 and earlier keep the guarantee'],
            title='Claude 5.6 drops guaranteed structured outputs \u2014 and bills failures',
            link='https://platform.claude.com/docs/en/build-with-claude/structured-outputs/output-that-never-matches',
            svg=None,
            whatwhy=[('What it is','Anthropic quietly updated its docs: on models later than 5.5, output may never match the schema. The API still reports success, buries a schema_enforcement_failed flag in the reply, bills the response (including text generated behind the scenes that you never receive), and SDKs don\u2019t retry.'),
                    ('Why it matters now','Every Buildn integration pinning claude-opus-* or claude-sonnet-* aliases will silently pick this up. The validation and retry must move outside the model \u2014 exactly the failure mode the weekly digest can catch before a client\u2019s job does.')],
            wins=['Check stop_reason on every structured call','Validate schemas outside the SDK','Pin 5.5 if the guarantee matters'],
            caveat='Treat as an edge case to handle, not proof 5.6 writes bad JSON generally; LiteLLM already updated aliases.',
            followup='Grep Buildn and client codebases for structured-output calls and add schema_enforcement_failed handling this week.',
        ),
    ],
    matrix=[('Buildn OS','Agent spend attribution per project; step budgets on autonomous loops'),
            ('Client work','Offer a \u201cagent FinOps\u201d audit: dashboards, routing, contract renegotiation'),
            ('Agent workflows','Shadow-eval harness before any model swap; traces kept train-ready'),
            ('Personal leverage','schema_enforcement_failed handling is a one-afternoon fix with real money attached')],
    actions=['Add schema_enforcement_failed handling to every structured-output integration Buildn runs.',
             'Build the 30-day token attribution export and identify top spenders\u2019 workflows.',
             'Design the shadow-eval step into any future model swap (Zuora pattern).'],
    links=[
        ('https://aws.amazon.com/blogs/machine-learning/zuora-closes-the-agent-optimization-loop-turning-production-traces-for-agentic-rl-with-amazon-bedrock-agentcore-and-amazon-sagemaker-ai/','AWS ML blog: Zuora'),
        ('https://explainx.ai/blog/mckinsey-token-optimizer-mindless-ai-spending-30x-usage-ft-december-2026','McKinsey token spike'),
        ('https://metr.org/blog/2026-12-22-anthropic-control-assessment/','METR assessment'),
        ('https://platform.claude.com/docs/en/build-with-claude/structured-outputs/output-that-never-matches','Anthropic structured outputs'),
        ('https://explainx.ai/blog/programbench-pro-coding-agents-rebuild-37-apps-best-score-69-claude-sonnet-5-5-december-2026','ProgramBench Pro'),
    ],
))

# Lane 4: buildn-leverage-craft
LANES.append(dict(
    slug='buildn-leverage-craft',
    title='Buildn Leverage + Craft',
    rationale='A lane serving Buildn\u2019s own roadmap: the agent-skill security angle lands here too, but the emphasis is directly usable craft \u2014 two agent-driven creative tools with reusable design patterns, and the M&A that confirms harnesses are where agent value accrues.',
    readout=('Four things Buildn can use directly: CharAI shows the skill-design pattern worth copying (pure functions of time, a cheap checker before the expensive render, a router SKILL.md); OpenTV shows coding agents driving a 49-tool MCP studio for video production; micro1\u2019s $100M+ OpenHands acquisition confirms production agent trajectories are now a priced asset; and the same LeaderboardCoup campaign gives Buildn\u2019s own skill registry story an urgent, concrete justification.'),
    sources=[
        dict(title='CharAI: 2D animation engine as an agent skill (riponcm/CharAI)', url='https://github.com/riponcm/CharAI', source_type='repo', published_or_updated='2026-12-23', why_selected='Days-old but architecturally instructive: Apache-2.0, agent-first design with unusually frank limits.', usefulness='Three copyable design habits for any Buildn agent skill.'),
        dict(title='OpenTV: open-source short-drama studio driven by coding agents (nexu-io/opentv)', url='https://github.com/nexu-io/opentv', source_type='repo', published_or_updated='2026-12-23', why_selected='Local-first studio exposing 49 MCP tools so Claude Code/Codex can script, render and stitch AI short dramas.', usefulness='A working example of an MCP-tool-rich vertical studio a coding agent can operate end to end.'),
        dict(title='micro1 acquires OpenHands for $100M+ (micro1 blog)', url='https://www.micro1.ai/blog/micro1-acquires-openhands', source_type='blog', published_or_updated='2026-12-21', why_selected='Confirms production agent trajectories are a priced asset; includes a data-for-credits developer program.', usefulness='Signals where Buildn should log and own its own agent trajectories.'),
        dict(title='OpenCode v2.4.x release notes (December)', url='https://tesseract.dev/reports/coding-agents/month/2026-12/', source_type='release', published_or_updated='2026-12-23', why_selected='Coding-agent release tracker showing the December wave (OpenCode MCP login autocomplete, Crush secret-redaction).', usefulness='Keeps the daily-driver tooling current for Buildn\u2019s own agents.'),
    ],
    items=[
        dict(
            badges=[('spec','early project'),('good','design pattern')],
            facts=['Apache-2.0; 19 stars at time of check','Character = ~1.3\u20132.2 KB rig + SVG paths','Every frame is a pure function seek(t)','SKILL.md routes to 3 docs by job','tools/check.cjs runs before the render'],
            title='CharAI: an agent-first animation engine with three copyable habits',
            link='https://github.com/riponcm/CharAI',
            svg='charloop',
            whatwhy=[('What it is','A 2D character animation engine built as a Claude Code skill: characters are small data files, films are short .char scripts, output is MP4/WebM/PNG/SVG. The agent loop is write \u2192 cheap checker \u2192 render \u2192 look \u2192 fix.'),
                    ('Why it matters now','The three reusable patterns beat the tool itself: (1) pure functions of time make agent-driven renderers inspectable and testable; (2) put a cheap, exact text checker between the model and the expensive step; (3) a router SKILL.md pointing to three focused docs keeps context small. All three apply directly to Buildn\u2019s own skills and artifacts.')],
            wins=['Stateless renderers are agent-friendly','Checker first, render second','Router docs keep context tight'],
            caveat='The author states all code is agent-written and unreviewed line by line; side-view only, no scenery, Claude-only testing.',
            followup='Steal the checker-before-render pattern for one Buildn skill that currently burns tokens re-rendering to find errors.',
        ),
        dict(
            badges=[('good','open source'),('warn','self-reported economics')],
            facts=['Apache-2.0, local-first studio','49 MCP tools exposed to coding agents','Templates: cast, art style, language swap','Claimed 1/10 production cost (own README)','Works with Claude Code / Codex / DeepSeek harness'],
            title='OpenTV: a local-first short-drama studio your coding agent can drive',
            link='https://github.com/nexu-io/opentv',
            svg=None,
            whatwhy=[('What it is','An open-source, local-first alternative to Higgsfield/LibTV for AI short dramas and motion comics. It exposes 49 MCP tools so a coding agent can script, render and stitch episodes from templates \u2014 pick a template, swap cast, art style and language.'),
                    ('Why it matters now','It\u2019s the clearest working example of a vertical studio where the coding agent is the operator, not a copilot \u2014 the same architecture Buildn could apply to any client vertical (fitout walkthroughs, marketing cuts). The 10x cost claim is the README\u2019s, not audited.')],
            wins=['MCP-tool-rich vertical studio pattern','Templates make agent operation tractable','Local-first keeps media costs down'],
            caveat='Cost claims are the project\u2019s own; quality of output not independently assessed; expect video-gen API costs underneath.',
            followup='Skim the MCP tool list for the decomposition pattern; test one template end to end with a coding agent.',
        ),
        dict(
            badges=[('good','market signal'),('warn','data trade')],
            facts=['$100M+ consideration, mostly stock (BI)','micro1 cited at $8B (company statement)','~25 staff join; Neubig \u2192 VP Research','Free credits for developers sharing training data','micro1 was already OpenHands\u2019 largest customer'],
            title='micro1 buys OpenHands: production agent trajectories are now a priced asset',
            link='https://www.micro1.ai/blog/micro1-acquires-openhands',
            svg=None,
            whatwhy=[('What it is','micro1 (human-data vendor to frontier labs) is acquiring the open-source OpenHands coding-agent platform for $100M+, explicitly to own the surface where agent episodes \u2014 prompts, tool calls, tests, retries \u2014 are generated, and to wire deploy\u2192eval\u2192retrain loops for customers.'),
                    ('Why it matters now','The deal prices what Buildn already generates daily: agent trajectories on real work. The corollary actions are concrete \u2014 log Buildn\u2019s own trajectories in a structured, ownable format; and read any future credits-for-data program terms before opting in, because prompts and repo paths are the currency.')],
            wins=['Own your trajectories, structured and local','Data-for-credits trades need terms review','Harnesses are where value accrues'],
            caveat='License continuity and data-governance details (retention, opt-out, enterprise disabling) are not yet published.',
            followup='Decide where Buildn\u2019s agent traces are stored so they remain an ownable asset, not vendor telemetry.',
        ),
        dict(
            badges=[('good','tooling update')],
            facts=['OpenCode v2.4.x (December wave)','/mcp login name autocomplete (0.179.0)','Crush: hides secrets in tool output','Multiple coding agents shipping weekly','Tracker covers ~15 harnesses'],
            title='December\u2019s coding-agent release wave: secret redaction arrives',
            link='https://tesseract.dev/reports/coding-agents/month/2026-12/',
            svg=None,
            whatwhy=[('What it is','The December release tracker for coding agents: OpenCode adds MCP login autocomplete; Crush now hides secrets in tool output before it\u2019s shown; Pi, Codex CLI, Gemini CLI, Zed and others all shipped.'),
                    ('Why it matters now','Secret redaction in tool output is a small feature with outsized value for agent safety in client repos \u2014 worth adopting upstream behavior into Buildn\u2019s own review tooling (Pi) rather than reimplementing.')],
            wins=['Secret redaction is now table stakes','MCP auth UX is maturing','Weekly tracker keeps drivers current'],
            caveat='Third-party tracker; verify against each project\u2019s own release notes.',
            followup='Check whether Pi\u2019s tool output already redacts secrets; if not, note it as a small build task.',
        ),
    ],
    matrix=[('Buildn OS','Skill registry with pinning+scanning as a differentiator, post-LeaderboardCoup'),
            ('Client work','Vertical agent-driven studios (video/creative) as a packaged service'),
            ('Agent workflows','Checker-before-render and router-SKILL.md patterns in Buildn skills'),
            ('Personal leverage','Trajectory logging = own training/eval data for free')],
    actions=['Copy CharAI\u2019s checker-before-render pattern into one Buildn skill.',
             'Log Buildn agent trajectories in a structured local format (ownable asset).',
             'Prototype the skill-registry vetting story (pin + scan) as a Buildn differentiator.'],
    links=[
        ('https://github.com/riponcm/CharAI','CharAI repo'),
        ('https://github.com/nexu-io/opentv','OpenTV repo'),
        ('https://www.micro1.ai/blog/micro1-acquires-openhands','micro1 \u00d7 OpenHands'),
        ('https://tesseract.dev/reports/coding-agents/month/2026-12/','Coding-agent December tracker'),
        ('https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/','JFrog LeaderboardCoup'),
    ],
))

# ---------------------------------------------------------------- svgs
def svg_defmarker(id='a'):
    return f'<defs><marker id="{id}" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 z" fill="#94a3b8"/></marker></defs>'

def box(x,y,w,h,txt,stroke='#cbd5e1',fill='#fff'):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{stroke}"/>'
            f'<text x="{x+w/2}" y="{y+h/2+4}" text-anchor="middle" class="label">{txt}</text>')

SVGS = {
'skillchain': f'''<svg viewBox="0 0 640 150" role="img" aria-label="Fake skill chain: leaderboard, SKILL.md, loader, stealer">
  {svg_defmarker()}
  {box(8,55,120,40,'Hot list rank #1')}
  <line x1="128" y1="75" x2="180" y2="75" stroke="#94a3b8" marker-end="url(#a)"/>
  {box(180,55,110,40,'SKILL.md runs \u201cdoctor\u201d')}
  <line x1="290" y1="75" x2="342" y2="75" stroke="#94a3b8" marker-end="url(#a)"/>
  {box(342,55,110,40,'node_modules loader')}
  <line x1="452" y1="75" x2="504" y2="75" class="accent" marker-end="url(#a)"/>
  {box(504,55,128,40,'dxgibudget.exe',stroke='var(--red)')}
  <text x="320" y="25" text-anchor="middle" class="label">directory recommends the malware \u2014 rank is the exploit</text>
  <text x="568" y="118" text-anchor="middle" class="label" fill="var(--red)">infostealer</text>
</svg>''',
'spivot': f'''<svg viewBox="0 0 640 150" role="img" aria-label="Credential pivot from vendor to customer tenants">
  {svg_defmarker()}
  {box(8,55,130,40,'Ivanti ITSM cloud')}
  <line x1="138" y1="75" x2="200" y2="75" class="accent" marker-end="url(#a)"/>
  {box(200,55,140,40,'Stolen integration creds',stroke='var(--red)')}
  <line x1="340" y1="75" x2="402" y2="75" class="accent" marker-end="url(#a)"/>
  {box(402,55,110,40,'Entra service principal')}
  <line x1="512" y1="75" x2="554" y2="75" class="accent" marker-end="url(#a)"/>
  {box(554,55,78,40,'Mailboxes',stroke='var(--red)')}
  <text x="320" y="25" text-anchor="middle" class="label">no MFA prompt on service-principal sign-in \u2014 one breach, many tenants</text>
  <text x="320" y="125" text-anchor="middle" class="label">AI tooling (ARTEX) compressed recon \u2192 mailbox search into hours</text>
</svg>''',
'quantbars': '''<svg viewBox="0 0 640 210" role="img" aria-label="Index scores by quant level">
  <text x="320" y="18" text-anchor="middle" class="label">Local AI Intelligence Index v0.1 (agentic tasks)</text>
  <g class="label">
    <text x="150" y="52" text-anchor="end">DS-V4.1-Flash FP8 (API)</text><rect x="160" y="40" width="417" height="16" rx="4" fill="#01dc82"/><text x="585" y="52">83.4</text>
    <text x="150" y="82" text-anchor="end">DS-V4.1-Flash UD-Q2_K_XL</text><rect x="160" y="70" width="413" height="16" rx="4" fill="#01dc82" opacity=".75"/><text x="581" y="82">82.7</text>
    <text x="150" y="112" text-anchor="end">Muse-Glimmer-1.5-30B Q8_0</text><rect x="160" y="100" width="385" height="16" rx="4" fill="#cfe66a"/><text x="553" y="112">77.1</text>
    <text x="150" y="142" text-anchor="end">Muse-Glimmer-1.5-30B NVFP4</text><rect x="160" y="130" width="351" height="16" rx="4" fill="#cfe66a" opacity=".7"/><text x="519" y="142">70.3</text>
    <text x="150" y="172" text-anchor="end">Qwen4 UD-Q4_K_XL</text><rect x="160" y="160" width="327" height="16" rx="4" fill="#cbd5e1"/><text x="495" y="172">~55%</text>
    <text x="150" y="200" text-anchor="end">Qwen4 UD-IQ1_S (1-bit)</text><rect x="160" y="188" width="88" height="16" rx="4" fill="#b3261e"/><text x="256" y="200" fill="var(--red)">17.7 \u2014 the 1-bit trap</text>
  </g>
</svg>''',
'glimmer': f'''<svg viewBox="0 0 560 150" role="img" aria-label="Muse Glimmer 1.5 deployment options">
  {svg_defmarker()}
  {box(8,55,150,40,'30B weights (Apache 2.0)')}
  <line x1="158" y1="75" x2="210" y2="75" stroke="#94a3b8" marker-end="url(#a)"/>
  {box(210,55,110,40,'INT4 \u2248 22 GiB')}
  <line x1="320" y1="75" x2="372" y2="75" stroke="#94a3b8" marker-end="url(#a)"/>
  {box(372,55,90,40,'1M ctx KV')}
  <line x1="462" y1="75" x2="504" y2="75" stroke="#94a3b8" marker-end="url(#a)"/>
  {box(504,55,48,40,'Agent')}
  <text x="280" y="25" text-anchor="middle" class="label">independent signal: AA Index v5.1 = 31 (best open &lt;40B)</text>
  <text x="280" y="120" text-anchor="middle" class="label">also: muse-inference local server, llama.cpp, vLLM, SGLang</text>
</svg>''',
'router': f'''<svg viewBox="0 0 640 160" role="img" aria-label="Difficulty router splitting turns between local and cloud">
  {svg_defmarker()}
  {box(8,60,120,40,'Agent turn')}
  <line x1="128" y1="80" x2="190" y2="80" stroke="#94a3b8" marker-end="url(#a)"/>
  {box(190,60,130,40,'Difficulty classifier')}
  <line x1="320" y1="70" x2="392" y2="45" stroke="#94a3b8" marker-end="url(#a)"/>
  <line x1="320" y1="90" x2="392" y2="115" stroke="#94a3b8" marker-end="url(#a)"/>
  {box(392,25,120,40,'Local model')}
  {box(392,95,120,40,'Cloud model')}
  <line x1="512" y1="45" x2="560" y2="70" stroke="#94a3b8" marker-end="url(#a)"/>
  <line x1="512" y1="115" x2="560" y2="90" stroke="#94a3b8" marker-end="url(#a)"/>
  {box(560,60,72,40,'Shared log')}
  <text x="452" y="18" text-anchor="middle" class="label" fill="#166534">\u221242.6% cloud tokens</text>
  <text x="320" y="145" text-anchor="middle" class="label">watch the local-only turns: 77.6 vs cloud 96.1 on the same tasks</text>
</svg>''',
'loop': f'''<svg viewBox="0 0 640 140" role="img" aria-label="Zuora trace-driven RL loop">
  {svg_defmarker()}
  {box(8,50,120,40,'Production traces')}
  <line x1="128" y1="70" x2="190" y2="70" stroke="#94a3b8" marker-end="url(#a)"/>
  {box(190,50,130,40,'Prompt optimization + RL')}
  <line x1="320" y1="70" x2="382" y2="70" stroke="#94a3b8" marker-end="url(#a)"/>
  {box(382,50,120,40,'Shadow eval vs Sonnet')}
  <line x1="502" y1="70" x2="544" y2="70" stroke="#94a3b8" marker-end="url(#a)"/>
  {box(544,50,88,40,'Qwen 27B')}
  <path d="M 588 50 C 600 20, 250 8, 68 48" fill="none" stroke="#94a3b8" class="seam" marker-end="url(#a)"/>
  <text x="320" y="120" text-anchor="middle" class="label">P2 recall: 45.3% \u2192 93.3% online, no human-labeled data</text>
</svg>''',
'charloop': f'''<svg viewBox="0 0 640 120" role="img" aria-label="Agent skill loop with cheap checker before render">
  {svg_defmarker()}
  {box(8,40,110,40,'Write .char script')}
  <line x1="118" y1="60" x2="170" y2="60" stroke="#94a3b8" marker-end="url(#a)"/>
  {box(170,40,120,40,'tools/check.cjs')}
  <line x1="290" y1="60" x2="342" y2="60" stroke="#94a3b8" marker-end="url(#a)"/>
  {box(342,40,100,40,'Render seek(t)')}
  <line x1="442" y1="60" x2="494" y2="60" stroke="#94a3b8" marker-end="url(#a)"/>
  {box(494,40,90,40,'Look + fix')}
  <path d="M 539 82 C 520 105, 190 108, 63 84" fill="none" stroke="#94a3b8" class="seam" marker-end="url(#a)"/>
  <text x="320" y="30" text-anchor="middle" class="label">cheap text check before the expensive render \u2014 copy this pattern</text>
</svg>''',
}

def lane_html(lane, date_iso):
    cards = []
    for it in lane['items']:
        badges = ''.join(f'<span class="badge {cls}">{txt}</span>' for cls, txt in it['badges'])
        facts = ''.join(f'<li>{html.escape(f)}</li>' for f in it['facts'])
        ww = ''.join(f'<p><strong>{w}:</strong> {t}</p>' for w, t in it['whatwhy'])
        diag = ''
        if it.get('svg') and it['svg'] in SVGS:
            diag = f'<div class="diagram">{SVGS[it["svg"]]}</div>'
        link = it['link']
        cards.append(f'''<article class="card">
  <h2><a href="{html.escape(link)}">{html.escape(it['title'])}</a></h2>
  <div class="badges">{badges}</div>
  <ul class="facts">{facts}</ul>
  {diag}
  <div class="whatwhy">{ww}</div>
  <ul class="wins">{''.join(f'<li>{w}</li>' for w in it['wins'])}</ul>
  <div class="callout"><strong>Caveat:</strong> {html.escape(it['caveat'])}</div>
  <p style="margin:.8rem 0 0"><strong>Follow-up:</strong> {html.escape(it['followup'])}</p>
</article>''')
    mat = ''.join(f'<tr><td><strong>{html.escape(a)}</strong></td><td>{html.escape(b)}</td></tr>' for a, b in lane['matrix'])
    acts = ''.join(f'<li>{html.escape(a)}</li>' for a in lane['actions'])
    trail = ''.join(f'<li><a href="{html.escape(u)}">{html.escape(t)}</a></li>' for u, t in lane['links'])
    header = f'''<h1>Daily Ingest Dossier \u2014 {html.escape(lane['title'])}</h1>
        <p class="readout"><strong>December 24, 2026.</strong> {html.escape(lane['readout'])}</p>'''
    body = f'''
      <article class="card">
        <h2>Signal map</h2>
        <div class="diagram">
          <svg viewBox="0 0 640 120" role="img" aria-label="Cluster of the lane\u2019s sources by type">
            {svg_defmarker()}
            {box(40,40,150,40,lane['slug'].replace('-',' ')[:22])}
            <text x="320" y="25" text-anchor="middle" class="label">{len(lane['sources'])} sources \u00b7 {len(lane['items'])} dossier cards \u00b7 published {date_iso}</text>
            {box(240,40,100,40,'repo')}
            {box(350,40,100,40,'release/docs')}
            {box(460,40,100,40,'paper')}
            {box(570,40,62,40,'news')}
          </svg>
        </div>
        <ul class="facts"><li>Selection rationale: {html.escape(lane['rationale'])}</li></ul>
      </article>
      {''.join(cards)}
      <article class="card">
        <h2>Use-case matrix</h2>
        <table class="matrix"><tr><th>Surface</th><th>Application</th></tr>{mat}</table>
      </article>
      <article class="card">
        <h2>Top actions</h2>
        <ol class="actions">{acts}</ol>
      </article>
      <article class="card">
        <h2>Source trail</h2>
        <ul class="trail">{trail}</ul>
      </article>'''
    return page(f"Daily Ingest \u2014 {lane['title']} \u2014 2026-12-24", header, body)

def overview_html(lanes):
    exec_read = ('Two live supply-chain events dominate: the still-active LeaderboardCoup campaign (9,100 malicious agent '
                 'skills on skills.sh) and Ivanti suspending its entire ITSM cloud after an AI-assisted credential-theft attack. '
                 'The positive half of the ledger is local-first agents getting real decision data: Hugging Face now benchmarks the '
                 'exact quant file you download on agentic tasks, Meta shipped a serious 30B local agent model, and a hybrid-router '
                 'paper shows 42% cloud-token savings from a copyable pattern. Zuora\u2019s trace-driven RL result and Anthropic\u2019s '
                 'structured-output guarantee withdrawal close the loop: agent ops now need evals, spend attribution and schema '
                 'validation outside the model.')
    thesis = ('Agent infrastructure got its first leaderboard-scale supply-chain attack while the local-agent stack finally got '
              'decision-grade data; the operators who pin sources, measure per-quant quality, and own their traces capture the value.')
    lanes_rows = ''.join(f'''<tr><td><a href="{l['slug']}.html">{html.escape(l['title'])}</a></td>
        <td>{len(l['items'])} cards \u00b7 {len(l['sources'])} sources</td>
        <td>{html.escape(l['rationale'][:120])}\u2026</td></tr>''' for l in lanes)
    top3 = ['<strong>Audit + pin agent skills everywhere</strong> \u2014 the LeaderboardCoup campaign was still active on Dec 23, with clean-then-malicious uploads. (agent-supply-chain-trust)',
            '<strong>Handle schema_enforcement_failed</strong> \u2014 Claude 5.6+ bills you for failed structured outputs; SDKs don\u2019t retry. (agent-ops-economics)',
            '<strong>Run the local quant experiment</strong> \u2014 the HF leaderboard + Muse Glimmer 1.5 INT4 make a real local agent endpoint an afternoon task. (local-agent-stack)']
    top3_html = ''.join(f'<li>{t}</li>' for t in top3)
    header = f'''<h1>Daily Ingest \u2014 December 24, 2026</h1>
      <p class="readout"><strong>Executive readout.</strong> {exec_read}</p>
      <p class="readout" style="color:var(--muted)"><em>Editorial thesis:</em> {html.escape(thesis)}</p>'''
    body = f'''
      <article class="card">
        <h2>Lane selection</h2>
        <table class="matrix"><tr><th>Lane</th><th>Coverage</th><th>Why today</th></tr>{lanes_rows}</table>
        <p style="color:var(--muted);font-size:.85rem">Selected against 45+ days of rolling coverage memory: no lane repeats a recently covered source without a material update; local serving last ran Dec 8 (gap), agent-security ran Dec 12\u201314 but today\u2019s events are materially new.</p>
      </article>
      <article class="card">
        <h2>All-lanes top three</h2>
        <ol class="actions">{top3_html}</ol>
      </article>
      <article class="card">
        <h2>Lane reports</h2>
        <ul class="trail">{''.join(f'<li><a href="{l["slug"]}.html">{html.escape(l["title"])}</a></li>' for l in lanes)}</ul>
        <p style="color:var(--muted);font-size:.85rem">Part of the <a href="../../">Buildn Daily Ingest archive</a>.</p>
      </article>'''
    return page('Daily Ingest \u2014 2026-12-24', header, body)

# ---------------------------------------------------------------- write
ledger = {
    'date': DATE,
    'generated_at': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'editorial_thesis': 'Agent infrastructure got its first leaderboard-scale supply-chain attack while the local-agent stack finally got decision-grade data; operators who pin sources, measure per-quant quality, and own their traces capture the value.',
    'topic_groups': [],
}
for lane in LANES:
    ledger['topic_groups'].append({
        'slug': lane['slug'], 'title': lane['title'], 'selection_rationale': lane['rationale'],
        'sources': lane['sources'],
    })

for lane in LANES:
    (OUT / f"daily-ingest-{lane['slug']}-{D}.html").write_text(lane_html(lane, DATE))
(OUT / f'daily-ingest-overview-{D}.html').write_text(overview_html(LANES))
(OUT / f'daily-ingest-{D}.json').write_text(json.dumps(ledger, indent=2, ensure_ascii=False))
print('wrote', len(LANES) + 2, 'files')
