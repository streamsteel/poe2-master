# Contributing to poe2-master

Keep each skill focused on one job. Branch from `main`, make the change,
run the checks below, and describe what changed and what remains
unverified in your pull request.

## Local checks

Use Python 3.11 or later. Install the validation dependency in a
virtual environment:

```bash
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements-dev.txt
python3 tools/validate-skills.py
python3 -m unittest discover -s tools -v
for script in skills/*/scripts/*.py; do
  python3 "$script" --help >/dev/null || exit 1
done
```

The bundled skill scripts do not need the validation dependency.
The tests here are offline. Follow the authoring guide for suggested
checks in a live Claude Code session.

## Authoring and review

- Follow the [skill template and authoring guide](docs/contributing.md).
  Use English for skill metadata, agent instructions, and code comments.
  Preserve Chinese player-facing docs, in-game names, and search literals.
- Cite sources and verification dates. Do not treat 0.5 / 0.5.5 prices,
  routes, or builds as 1.0 facts. Mark pending items `PENDING_GGPK`.
  See the [verification policy](docs/verification.md).
- Do not copy GPL-3.0 code into this MIT project. Credit ideas in the
  README and the relevant skill reference.
- Do not submit private information, credentials, chat logs, or account
  data. See [SECURITY.md](SECURITY.md) and the
  [code of conduct](CODE_OF_CONDUCT.md).
