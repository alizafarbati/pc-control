# SocialAI — Distraction-Free Social Media CLI

> A terminal-first reader for social media: strip engagement chrome, filter noise, and let AI summarise what's left.

<p align="center">
  <img src="https://img.shields.io/badge/python-3.9%2B-blue?style=flat&logo=python" alt="Python Version" />
  <img src="https://img.shields.io/badge/license-MIT-green?style=flat" alt="License" />
  <img src="https://img.shields.io/badge/version-1.0.0-orange?style=flat" alt="Version" />
  <img src="https://img.shields.io/badge/CLI-Typer-5e5ce6?style=flat" alt="Typer" />
</p>

---

## Overview

SocialAI turns feeds into something you can actually read: no like counts, no infinite
scroll, no autoplay. It fetches posts from four platforms through a common adapter
interface, applies keyword/topic/engagement filters, renders them as clean Rich output, and
optionally summarises long threads with an LLM.

```
socialai feed twitter --limit 20
   │
   ├── AdapterRegistry ──► Twitter / Reddit / LinkedIn / Hacker News adapters
   ├── ContentFilter   ──► keyword · topic · min-score · engagement rules
   ├── AIService       ──► OpenAI · Anthropic · local transformers (all optional)
   └── Output          ──► Rich table / JSON / plain / markdown
```

## Features

| Area | Capability |
|:-----|:-----------|
| **Read** | `feed` from Twitter/X, Reddit, LinkedIn or Hacker News |
| **Summarise** | `summarize <url>` — AI summary plus key topics |
| **Search** | `search "<query>" --platforms twitter reddit` |
| **Score** | `ai score` — engagement score on a 0–10 scale |
| **Insight** | `ai insights` — themes and quick takeaways |
| **Focus** | `focus` — hides likes/comments/reactions, optional timed sessions |
| **Sessions** | `session` — start/stop/status of focused reading sessions |
| **Config** | `config show` / `config set` against a YAML file |
| **Storage** | SQLite history and cache under `data/` |
| **Filters** | Keyword, topic, sentiment and minimum-engagement rules |

## Requirements

- Python 3.9+ (verified on CPython 3.12)
- Platform credentials for whichever networks you actually read (none required to run `--help`)
- Optional: an OpenAI/Anthropic key, or `transformers` + `torch` for local summarisation

## Installation

```bash
git clone https://github.com/alizafarbati/pc-control.git
cd pc-control
python -m venv .venv
# Windows
.venv\Scripts\activate
# Linux / macOS
source .venv/bin/activate

pip install -e .
```

Development setup:

```bash
pip install -r requirements-dev.txt
```

Optional extras (declare once, no source changes):

```bash
pip install -e ".[openai]"      # OpenAI provider
pip install -e ".[anthropic]"   # Anthropic provider
pip install -e ".[local]"       # transformers + torch (large download)
```

## Quick Start

```bash
# Discover the command surface
socialai --help

# Configure
cp config.example.yaml config.yaml
socialai config show

# Read a feed
socialai feed twitter --limit 20

# Summarise one link
socialai summarize https://twitter.com/user/status/123456789

# Search across platforms
socialai search "AI news" --platforms twitter reddit

# Focused session
socialai session start --platforms twitter reddit --duration 30
socialai session status
socialai focus
```

Both `socialai` and `social` are installed as console scripts; `python -m socialai.main`
works from a checkout with `src` importable.

## Configuration

Configuration is YAML, loaded from `--config <path>`, then `$SOCIALAI_CONFIG`, then
`./config.yaml`. Copy `config.example.yaml` to start.

| Key | Purpose |
|:----|:--------|
| `ai.provider` / `ai.model` / `ai.temperature` / `ai.max_tokens` | LLM selection and sampling |
| `platforms.<name>.enabled` | Turn a platform on/off |
| `platforms.<name>.hide_likes` / `hide_comments` / … | Strip engagement chrome |
| `focus.enabled` / `session_duration` / `break_interval` | Focus mode defaults |
| `focus.content_filter[]` | `{type, action, value}` rules (keyword/topic/sentiment → hide/flag) |
| `output.format` | `rich` \| `json` \| `plain` \| `markdown` |
| `storage.db_path` / `cache_ttl` / `max_history` | SQLite location and cache policy |

Environment variables:

| Variable | Purpose |
|:---------|:--------|
| `SOCIALAI_CONFIG` | Path to the YAML config |
| `SOCIALAI_DATA_DIR` | Data directory (default `./data`) |
| `OPENAI_API_KEY` | OpenAI provider credential |
| `ANTHROPIC_API_KEY` | Anthropic provider credential |
| `TWITTER_BEARER_TOKEN` | Twitter/X read access |
| `REDDIT_CLIENT_ID` / `REDDIT_CLIENT_SECRET` | Reddit OAuth |

Credentials may also be placed under `api_keys:` in the YAML. Environment variables win.

## Platform coverage

All four adapters live in `src/socialai/adapters/twitter.py` (the module also exports
`RedditAdapter`, `LinkedInAdapter`, `HackerNewsAdapter`) and share the `BaseAdapter`
contract: `fetch_feed`, `get_post`, `search`.

| Platform | Adapter | Auth |
|:---------|:--------|:-----|
| Twitter/X | `TwitterAdapter` | Bearer token |
| Reddit | `RedditAdapter` | OAuth client id/secret |
| LinkedIn | `LinkedInAdapter` | API key |
| Hacker News | `HackerNewsAdapter` | None (public API) |

## Project Structure

```
pc-control/
├── src/socialai/
│   ├── main.py            # Typer app + cli() entry point
│   ├── cli.py             # create_app(): every command
│   ├── config.py          # Config.load(), YAML + env resolution
│   ├── ai.py              # AIService: OpenAI / Anthropic / local (all optional)
│   ├── filters.py         # ContentFilter, focus-mode rules
│   ├── version.py
│   ├── adapters/          # base.py, registry.py, twitter.py (4 adapters)
│   ├── core/              # session.py, storage.py (SQLite)
│   └── utils/             # formatters.py, validators.py
├── tests/test_socialai.py # 14 tests
├── run_tests.py           # pytest wrapper
├── config.example.yaml
├── requirements.txt · requirements-dev.txt
├── setup.py · pytest.ini · SECURITY.md · LICENSE
└── .github/workflows/cross-platform-ci.yml
```

## Testing

```bash
python -m pytest tests/ -q     # 14 passed
python run_tests.py            # same, via the bundled wrapper
```

`pytest.ini` sets `pythonpath = src`, so the suite runs against a checkout **without**
`pip install -e .`. Coverage spans validators, formatters, content filters, the `Post`
model, engagement scoring (`BaseAdapter._calculate_engagement_score`) and sessions.

## Troubleshooting

| Symptom | Cause / Fix |
|:--------|:------------|
| `No module named socialai` | `pip install -e .`, or run pytest from the repo root so `pytest.ini` applies |
| `Adapter 'x' not found` | Platform name must be one of `twitter`, `reddit`, `linkedin`, `hackernews` |
| `Platform 'x' is disabled in configuration` | Set `platforms.x.enabled: true` |
| Auth/401 from a platform | Missing or wrong credential for that platform (see env table) |
| AI commands return a stub summary | No provider key and no `[local]` extra installed — `ai.py` degrades gracefully |
| `pip install -e .` is slow | Use `--no-deps` if runtime deps are already present; `torch` is **not** installed by default |

## Security

See [SECURITY.md](SECURITY.md). Credentials are read from the environment or the YAML
config — never commit `config.yaml` or `.env` (both are git-ignored). SQLite history stays
local under `data/`.

## License

MIT — see [LICENSE](LICENSE).

---

*Social media, purified.*
