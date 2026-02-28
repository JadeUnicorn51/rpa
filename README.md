# RPA Product Hunt

Python project scaffold for compliant Product Hunt browser automation.

## Scope

This repository provides:
- browser session and auth-state management
- scheduled-style workflow entry points
- data collection pipeline (discovery feed)
- retry and alerting hooks (WeCom/Feishu)
- production-oriented structure, logging, tests, and linting

This repository does **not** include account farming, policy evasion, or abusive automation.

## Project layout

```text
.
├── src/rpa_ph/
│   ├── browser.py
│   ├── cli.py
│   ├── config.py
│   ├── logging.py
│   ├── models.py
│   └── workflows/discovery.py
├── tests/
├── .env.example
└── pyproject.toml
```

## Quick start

1. Create venv and install:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -e .[dev]
playwright install chromium
```

2. Configure environment:

```bash
copy .env.example .env
```

3. Manual login and save auth state:

```bash
rpa-ph auth login
```

4. Run discovery collection:

```bash
rpa-ph run discover --limit 30
```

Output file example:
- `data/raw/discovery-20260228T120000Z.json`

5. Scheduled discovery:

```bash
rpa-ph schedule discover --cron "0 * * * *"
```

or

```bash
rpa-ph schedule discover --interval-minutes 60
```

## Notifications

Set webhooks in `.env`:

```bash
RPA_PH_NOTIFY_WECOM_WEBHOOK=...
RPA_PH_NOTIFY_FEISHU_WEBHOOK=...
RPA_PH_NOTIFY_ON_FAILURE_ONLY=true
```

## Common commands

```bash
pytest
ruff check .
mypy src
```
