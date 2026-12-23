---
type: entity
sources: [codebase-22d9247]
updated: 2026-12-23
code_paths:
  - src/flask/cli.py
  - src/flask/__main__.py
verified_at: 22d924701a6ae2e4cd01e9a15bbaf3946094af65
---

# CLI

Built on Click; the console script is `flask = "flask.cli:main"` ([source](../sources/codebase-22d9247.md)).

- Built-in commands in `cli.py`: `run_command` (`flask run`), `shell_command` (`flask shell`), `routes_command` (`flask routes`, with `--sort` and `--all-methods`).
- App discovery: `locate_app`, `find_best_app`, `find_app_by_string`, `prepare_import`; `ScriptInfo` lazily loads the app; `NoAppException` when none is found. Chosen via the `--app` option or `FLASK_APP`.
- `AppGroup` / `FlaskGroup` are Click groups; `with_appcontext` wraps a command in an app context.
- `load_dotenv` reads `.env` and `.flaskenv` (needs python-dotenv, an optional extra); precedence: real env vars > `.env` > `.flaskenv`; `-e/--env-file` takes precedence over the default files. The debug option sets `FLASK_DEBUG`; `FLASK_RUN_FROM_CLI` is set to "true" when running via the CLI.
- Custom param types for `run`: `CertParamType`, `SeparatedPathType`.

Related: [Flask application](flask-app.md) · [Config](config.md) · [Packaging and dependencies](../concepts/packaging-and-dependencies.md)
