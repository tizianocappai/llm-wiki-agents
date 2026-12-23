---
type: entity
sources: [codebase-22d9247]
updated: 2026-12-22
code_paths:
  - src/flask/cli.py
  - src/flask/__main__.py
verified_at: 22d924701a6ae2e4cd01e9a15bbaf3946094af65
---

# CLI

`src/flask/cli.py` (about 1,100 lines) builds the `flask` command on Click. `pyproject.toml` maps the console script `flask` to `flask.cli:main` ([source](../sources/codebase-22d9247.md)).

Verified definitions: `NoAppException`, `ScriptInfo`, `AppGroup(click.Group)`, `FlaskGroup(AppGroup)`, `CertParamType`, `SeparatedPathType`, `load_dotenv`, and the commands `run_command`, `shell_command`, `routes_command`, plus `main`. [inferred: `ScriptInfo` locates and loads the application for the commands; `load_dotenv` needs the optional `dotenv` extra.]

Related: [Flask application](flask-app.md) (`test_cli_runner`), [Testing utilities](testing-utilities.md).
