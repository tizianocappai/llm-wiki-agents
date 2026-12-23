---
type: entity
sources: [codebase-22d9247]
updated: 2026-12-23
code_paths:
  - src/flask/sessions.py
verified_at: 22d924701a6ae2e4cd01e9a15bbaf3946094af65
---

# Sessions

`src/flask/sessions.py` ([source](../sources/codebase-22d9247.md)): `SessionMixin`, `SecureCookieSession` (a `CallbackDict` tracking modification), `NullSession`, `SessionInterface` (the pluggable API), and `SecureCookieSessionInterface`, the default.

Defaults in `SecureCookieSessionInterface`: `salt = "cookie-session"`, `key_derivation = "hmac"`, digest SHA-1 (`_lazy_sha1`), serializer `session_json_serializer = TaggedJSONSerializer()` ([JSON provider and tags](json-provider-and-tags.md)). Cookie behaviour is driven by `SESSION_COOKIE_*`, `SECRET_KEY`, `SECRET_KEY_FALLBACKS` and `PERMANENT_SESSION_LIFETIME` ([Config](config.md)). The `session` proxy is bound to the request context. [inferred] `NullSession` is used when no secret key is set (class seen; usage not read).

Related: [Config](config.md) · [JSON provider and tags](json-provider-and-tags.md) · [Contexts and proxies](../concepts/contexts-and-proxies.md)
