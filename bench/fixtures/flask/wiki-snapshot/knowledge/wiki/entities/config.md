---
type: entity
sources: [codebase-22d9247]
updated: 2026-12-22
code_paths:
  - src/flask/config.py
verified_at: 22d924701a6ae2e4cd01e9a15bbaf3946094af65
---

# Config

`src/flask/config.py` defines `Config(dict)` and `ConfigAttribute` ([source](../sources/codebase-22d9247.md)). `Config` loads values through `from_envvar`, `from_prefixed_env`, `from_pyfile`, `from_object`, `from_file`, `from_mapping`, and reads groups with `get_namespace` (all verified by grep). [inferred: `ConfigAttribute` proxies selected app attributes to config keys.]

Related: [Flask application](flask-app.md). Example config files used by tests: `tests/static/config.json`, `config.toml`.
