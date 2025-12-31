# Repository Guidelines

## Project Overview
This repository hosts a privacy‑respecting experiment to understand what data a website can observe from a visiting browser. It uses **Python** for a local server and logging. The goal is educational and consent‑based: collect data only from explicit opt‑in sessions (e.g., a “consented” page), while the public page stays minimal.

## Project Structure & Module Organization
- `server/` (planned): Python server and request logging.
- `client/` (planned): HTML/JS pages (`public` and `consented`).
- `logs/` (planned): local JSON/CSV output for analysis.
- `docs/` (planned): experiment notes and data dictionary.

## Build, Test, and Development Commands
- `python -m venv .venv` — create a local virtual environment.
- `source .venv/bin/activate` — activate the environment.
- `pip install -r requirements.txt` — install dependencies.
- `python server/app.py` — run the local web server.
- `pytest` — run tests (when added).
Always run commands from the activated `.venv`; do not use system Python.

## Coding Style & Naming Conventions
- Python: 4‑space indentation, PEP 8 style.
- Use snake_case for files and functions (e.g., `request_logger.py`).
- Prefer small, testable modules (split server, logging, and probe logic).
- Formatting (planned): `black` + `ruff`.

## Testing Guidelines
- Framework: `pytest` (planned).
- Name tests `test_*.py` and keep them near the code they validate.
- Include tests for request parsing and consent gating.

## Data Collection Boundaries
- Only collect data from explicit consent flows.
- Public page should avoid invasive probes (no fingerprinting by default).
- Document each signal: source (server vs JS), purpose, and consent status.
- Add toggles for optional probes so effects are observable.

## Commit & Pull Request Guidelines
- Commit messages: imperative, concise (e.g., “Add consented probe page”).
- PRs: describe purpose, include screenshots for UI changes, and link related notes in `docs/`.

## Security & Configuration Tips
- Keep logging local during experiments.
- If moving to a VPS, add clear consent UI and rotate logs regularly.
- Never collect data from the public without explicit opt‑in.
