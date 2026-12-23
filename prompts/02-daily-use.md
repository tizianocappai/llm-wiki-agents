# Prompt 2 — Daily use

After setup, the workflows live in the schema (`knowledge/AGENTS.md`), so one line is enough in any agent.

```
wiki ingest knowledge/raw/<source-file>.md
```

```
wiki query <your question>
```

```
wiki lint
```

```
wiki doctor
```

```
wiki diagram
```

```
wiki help
```

If the setup created command wrappers for your tool, you can use them instead, e.g. `/wiki-ingest knowledge/raw/<source-file>.md`.

If your agent ignores the trigger, start the message with: `Read knowledge/AGENTS.md, then`.
