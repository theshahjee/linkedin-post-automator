# Contributing

Thanks for your interest in improving LinkedIn Post Automator! Contributions of all
sizes are welcome — bug fixes, features, docs, and ideas.

## Getting set up

1. Fork and clone the repository.
2. Create a virtual environment and install dependencies:
   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```
3. Copy `config.example.json` to `config.json` and add your own credentials for local testing.

## Making changes

1. Create a branch for your work:
   ```bash
   git checkout -b feature/short-description
   ```
2. Keep changes focused and the coding style consistent with the surrounding code.
3. Make sure the project still runs / imports cleanly before opening a PR:
   ```bash
   python -m py_compile main.py utils.py core/*.py
   ```
4. Commit with a clear, descriptive message.

## Opening a pull request

- Push your branch and open a PR against `main`.
- Describe **what** changed and **why**, and link any related issues.
- Never commit secrets — `config.json`, API keys, or LinkedIn cookies.

## Reporting issues

Found a bug or have a feature idea? Please open an issue with steps to reproduce or a
clear description of the proposed change.
