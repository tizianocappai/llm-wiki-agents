---
type: entity
sources: [codebase-22d9247]
updated: 2026-12-22
code_paths:
  - src/flask/sessions.py
verified_at: 22d924701a6ae2e4cd01e9a15bbaf3946094af65
---

# Sessions

`src/flask/sessions.py` ([source](../sources/codebase-22d9247.md)) defines `SessionMixin`, `SecureCookieSession` (a `CallbackDict`), `NullSession(SecureCookieSession)`, the `SessionInterface` base, and `SecureCookieSessionInterface`, whose `salt` is `"cookie-session"`. The `itsdangerous` dependency is declared in `pyproject.toml`; [inferred: it signs the cookie, and `NullSession` is used when no secret key is configured].

The session is exposed as the proxy `flask.session` ([Contexts and proxies](../concepts/contexts-and-proxies.md)), bound to the request context.
