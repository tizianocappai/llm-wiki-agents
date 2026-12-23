# Index

## Overview

- [Overview](overview.md) — Flask 3.1.3 package map, entry points and dependencies.

## Sources

- [Codebase at 22d9247](sources/codebase-22d9247.md) — reference source for the code map: layout, entry points, dependencies.

## Entities

- [Flask application](entities/flask-app.md) — the `Flask` class, the WSGI application.
- [Scaffold](entities/scaffold.md) — sansio base class of app and blueprint.
- [Blueprint](entities/blueprint.md) — modular grouping of routes and handlers.
- [CLI](entities/flask-cli.md) — the `flask` command built on Click.
- [Config](entities/config.md) — `Config` dict and its loaders.
- [Sessions](entities/sessions.md) — session classes and the signed-cookie interface.
- [JSON provider](entities/json-provider.md) — JSON provider and tagged serializer.
- [Request and Response](entities/request-response.md) — wrappers over the Werkzeug classes.
- [Templating](entities/templating.md) — Jinja environment, loader and render functions.
- [Views](entities/views.md) — `View` and `MethodView`.
- [Testing utilities](entities/testing-utilities.md) — test client, CLI runner, environ builder.

## Concepts

- [Request lifecycle](concepts/request-lifecycle.md) — what `wsgi_app` does for each request.
- [Contexts and proxies](concepts/contexts-and-proxies.md) — app/request contexts and `current_app`, `g`, `request`, `session`.
- [Sansio split](concepts/sansio-split.md) — IO-free base code in `sansio/`.

## Syntheses
