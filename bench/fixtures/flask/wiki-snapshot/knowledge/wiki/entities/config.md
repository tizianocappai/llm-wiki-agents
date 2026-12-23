---
type: entity
sources: [codebase-22d9247]
updated: 2026-12-23
code_paths:
  - src/flask/config.py
  - src/flask/app.py
verified_at: 22d924701a6ae2e4cd01e9a15bbaf3946094af65
---

# Config

`Config(dict)` (`src/flask/config.py`) holds app configuration; `ConfigAttribute` proxies attributes of the app to config keys ([source](../sources/codebase-22d9247.md)). Loaders: `from_envvar`, `from_prefixed_env` (default prefix `FLASK`, values parsed with `json.loads`), `from_pyfile`, `from_object`, `from_file`, `from_mapping`, plus `get_namespace`.

Defaults (`Flask.default_config`, `app.py:178`): `DEBUG` None, `TESTING` False, `PROPAGATE_EXCEPTIONS` None, `SECRET_KEY` None, `SECRET_KEY_FALLBACKS` None, `PERMANENT_SESSION_LIFETIME` 31 days, `USE_X_SENDFILE` False, `TRUSTED_HOSTS` None, `SERVER_NAME` None, `APPLICATION_ROOT` "/", `SESSION_COOKIE_NAME` "session", `SESSION_COOKIE_DOMAIN`/`PATH`/`SAMESITE` None, `SESSION_COOKIE_HTTPONLY` True, `SESSION_COOKIE_SECURE` False, `SESSION_COOKIE_PARTITIONED` False, `SESSION_REFRESH_EACH_REQUEST` True, `MAX_CONTENT_LENGTH` None, `MAX_FORM_MEMORY_SIZE` 500000, `MAX_FORM_PARTS` 1000, `SEND_FILE_MAX_AGE_DEFAULT` None, `TRAP_BAD_REQUEST_ERRORS` None, `TRAP_HTTP_EXCEPTIONS` False, `EXPLAIN_TEMPLATE_LOADING` False, `PREFERRED_URL_SCHEME` "http", `TEMPLATES_AUTO_RELOAD` None, `MAX_COOKIE_SIZE` 4093, `PROVIDE_AUTOMATIC_OPTIONS` True.

Related: [Flask application](flask-app.md) · [Sessions](sessions.md) · [CLI](cli.md)
