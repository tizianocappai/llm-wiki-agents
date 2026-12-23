# Index

## Overview

- [Overview](overview.md) — architecture map of Flask 3.1.3 · Flask, Scaffold, WSGI, Werkzeug, Jinja2

## Sources

- [Codebase snapshot 22d9247](sources/codebase-22d9247.md) — repo layout and entry points at commit 22d9247 · src/flask, docs/, tests/, examples/, flask.cli:main

## Entities

- [Flask application](entities/flask-app.md) — the Flask class and WSGI entry · Flask, wsgi_app, default_config, request_class, ensure_sync
- [Scaffold and sansio layer](entities/scaffold-sansio.md) — I/O-free base classes and decorator API · Scaffold, App, setupmethod, route, errorhandler
- [Blueprints](entities/blueprints.md) — deferred route groups · Blueprint, register_blueprint, url_prefix, BlueprintSetupState
- [CLI](entities/cli.md) — Click-based flask command · flask run, shell, routes, FlaskGroup, .flaskenv, FLASK_APP
- [Config](entities/config.md) — Config class, loaders and all default keys · from_prefixed_env, from_pyfile, SECRET_KEY, MAX_CONTENT_LENGTH, SESSION_COOKIE_NAME
- [Sessions](entities/sessions.md) — signed-cookie sessions · SecureCookieSessionInterface, cookie-session salt, NullSession, SECRET_KEY_FALLBACKS
- [JSON provider and tags](entities/json-provider-and-tags.md) — JSON API and tagged serializer · jsonify, DefaultJSONProvider, sort_keys, TaggedJSONSerializer
- [Templating](entities/templating.md) — Jinja integration · render_template, DispatchingJinjaLoader, stream_template, TEMPLATES_AUTO_RELOAD

## Concepts

- [Request lifecycle](concepts/request-lifecycle.md) — flow from wsgi_app to teardown · full_dispatch_request, preprocess_request, finalize_request, handle_exception
- [Contexts and proxies](concepts/contexts-and-proxies.md) — app/request contexts via ContextVar · current_app, g, request, session, LocalProxy
- [Signals](concepts/signals.md) — blinker signals emitted by Flask · request_started, template_rendered, message_flashed, got_request_exception
- [Packaging and dependencies](concepts/packaging-and-dependencies.md) — pyproject, deps and extras · blinker, werkzeug, asgiref, python-dotenv, uv.lock

## Syntheses
