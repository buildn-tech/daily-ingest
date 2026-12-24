#!/usr/bin/env python3
"""Update topic-coverage.json for the 2026-12-24 run."""
import json, datetime, pathlib

P = pathlib.Path('/root/Projects/daily-ingest-pages/topic-coverage.json')
d = json.loads(P.read_text())
DATE = '2026-12-24'
now = datetime.datetime.now(datetime.timezone.utc).isoformat()

s = d.get('rolling_theme_summary', {})
runs = d.get('recent_runs') or d.get('run_history') or []
if isinstance(runs, list):
    runs = [r for r in runs if isinstance(r, dict)]
else:
    runs = []

lanes = [
    ('agent-supply-chain-trust', 'Agent Supply-Chain Trust'),
    ('local-agent-stack', 'Local Agent Stack'),
    ('agent-ops-economics', 'Agent Ops + Economics'),
    ('buildn-leverage-craft', 'Buildn Leverage + Craft'),
]
sources_by_lane = {
    'agent-supply-chain-trust': [
        ('https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/', 'LeaderboardCoup (JFrog)', 'blog'),
        ('https://snyk.io/blog/leaderboardcoup-skills-sh-malicious-agent-skills/', 'Snyk on skills.sh', 'blog'),
        ('https://www.bleepingcomputer.com/news/security/ivanti-suspends-itsm-cloud-environments-after-ai-powered-cyberattack/', 'Ivanti ITSM suspension', 'news'),
        ('https://www.redis.io/blog/security-incident-redis-development-systems-122026/', 'Redis CI compromise', 'blog'),
        ('https://thehackernews.com/2026/12/malicious-pypi-packages-now-stay-hidden.html', 'Hidden PyPI loaders', 'news'),
    ],
    'local-agent-stack': [
        ('https://huggingface.co/spaces/OpenEvals/local-llm-leaderboard', 'HF Local LLM Leaderboard', 'product'),
        ('https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4', 'Muse Glimmer 1.5 INT4', 'release'),
        ('https://github.com/MiG-NJU/MiniSkydive', 'MiniSkydive', 'repo'),
        ('https://arxiv.org/abs/2612.36899', 'WorkX hybrid routing', 'paper'),
        ('https://explainx.ai/blog/nvidia-dory2-0-4b-looped-language-model-open-weights-loops-aime25-swe-bench-december-2026', 'NVIDIA Dory2.0 4B', 'news'),
    ],
    'agent-ops-economics': [
        ('https://aws.amazon.com/blogs/machine-learning/zuora-closes-the-agent-optimization-loop-turning-production-traces-for-agentic-rl-with-amazon-bedrock-agentcore-and-amazon-sagemaker-ai/', 'Zuora agent RL loop', 'blog'),
        ('https://explainx.ai/blog/mckinsey-token-optimizer-mindless-ai-spending-30x-usage-ft-december-2026', 'McKinsey token spike (FT)', 'news'),
        ('https://metr.org/blog/2026-12-22-anthropic-control-assessment/', 'METR Anthropic control assessment', 'blog'),
        ('https://platform.claude.com/docs/en/build-with-claude/structured-outputs/later-models', 'Claude 5.6 structured outputs', 'docs'),
        ('https://explainx.ai/blog/programbench-pro-coding-agents-rebuild-37-apps-best-score-69-claude-sonnet-5-5-december-2026', 'ProgramBench Pro', 'news'),
    ],
    'buildn-leverage-craft': [
        ('https://github.com/riponcm/CharAI', 'CharAI agent skill', 'repo'),
        ('https://github.com/nexu-io/opentv', 'OpenTV studio', 'repo'),
        ('https://www.micro1.ai/blog/micro1-acquires-openhands', 'micro1 x OpenHands', 'blog'),
        ('https://tesseract.dev/reports/coding-agents/month/2026-12/', 'Coding-agent December tracker', 'release'),
    ],
}

for slug, title in lanes:
    e = s.setdefault(slug, {'title': title, 'times_covered': 0, 'last_covered': None})
    e['title'] = title
    e['times_covered'] = int(e.get('times_covered', 0)) + 1
    e['last_covered'] = DATE

run = {
    'date': DATE,
    'lanes': [slug for slug, _ in lanes],
    'selection_rationale': 'Four lanes: two active supply-chain events (LeaderboardCoup still active Dec 23; Ivanti ITSM suspension) drive the trust lane; local serving had a Dec 8 coverage gap and got dense new primary signal (HF quant leaderboard, Muse Glimmer 1.5, MiniSkydive, WorkX); agent-ops economics had four production-grade items land Dec 21-23 (Zuora RL, McKinsey tokens, METR, structured-output change); Buildn-leverage carries directly usable craft (CharAI patterns, OpenTV MCP studio, OpenHands M&A).',
    'items': [
        {'lane': slug, 'title': t, 'url': u, 'source_type': st}
        for slug, _ in lanes for u, t, st in sources_by_lane[slug]
    ],
}
runs.append(run)
d['recent_runs'] = runs
d['last_run'] = DATE
d['updated_at'] = now
d['last_successful_run'] = DATE
d['last_editorial_thesis'] = ('Agent infrastructure got its first leaderboard-scale supply-chain attack while the local-agent stack '
                              'finally got decision-grade data; operators who pin sources, measure per-quant quality, and own their traces capture the value.')

# prune item-level detail older than 60 days, folding into rolling summary only
cutoff = '2026-10-25'
if isinstance(runs, list):
    kept = []
    pruned = 0
    for r in runs:
        if isinstance(r, dict) and r.get('date', '') < cutoff and isinstance(r.get('items'), list):
            pruned += 1
            continue
        kept.append(r)
    d['recent_runs'] = kept

P.write_text(json.dumps(d, indent=2, ensure_ascii=False))
print('coverage updated:', DATE, '| lanes:', [slug for slug, _ in lanes], '| runs kept:', len(kept))
