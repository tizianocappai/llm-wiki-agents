# LLM Wiki per Claude Code

Prompt pronti da incollare in Claude Code per adottare il pattern [LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) di Andrej Karpathy: invece di fare RAG a ogni domanda, l'agente costruisce e mantiene nel tempo un wiki markdown di pagine collegate tra loro.

Il pattern ha tre livelli:

- **`raw/`**: le sorgenti che scegli tu. Sono immutabili.
- **`wiki/`**: le pagine scritte e mantenute dall'LLM, con `index.md` (catalogo) e `log.md` (cronologia append-only).
- **Schema** (`CLAUDE.md`): struttura, convenzioni e workflow.

Le operazioni sono tre: **ingest**, **query** e **lint**.

Il gist è volutamente astratto. Nomi delle cartelle, frontmatter, formato dei link e slash command sono scelte di questo repo.

## Prompt

| File | Quando |
|---|---|
| [prompts/01-setup.md](prompts/01-setup.md) | Una volta, per creare struttura, schema e slash command |
| [prompts/02-uso-quotidiano.md](prompts/02-uso-quotidiano.md) | Ogni giorno: `/wiki-ingest`, `/wiki-query`, `/wiki-lint` |
| [prompts/03-bootstrap-progetto-esistente.md](prompts/03-bootstrap-progetto-esistente.md) | Una volta, in un repo che ha già codice |

> Questi prompt sono pensati per un agente che ha accesso reale al sistema. Prima di incollarli, controlla i limiti sui file, le azioni vietate e le condizioni di stop, e verifica che percorsi e permessi corrispondano al tuo progetto.

## Struttura creata dal setup

```
knowledge/
  CLAUDE.md          schema
  raw/               sorgenti immutabili
  raw/assets/        immagini delle sorgenti
  wiki/
    index.md
    log.md
    overview.md
    sources/  entities/  concepts/  syntheses/
.claude/commands/
  wiki-ingest.md  wiki-query.md  wiki-lint.md
```

## Guida: usarlo in un progetto esistente

### 1. Decidi dove mettere il wiki

- **Dentro il repo** (`knowledge/`): è la scelta predefinita. Il wiki viene versionato insieme al codice e lo vedi nelle PR.
- **In un repo separato**: conviene quando la conoscenza riguarda più repo o quando le sorgenti contengono materiale riservato che non deve finire nel repo del codice.

### 2. Esegui il setup

Usa [prompts/01-setup.md](prompts/01-setup.md). Se il repo ha già un `CLAUDE.md`, l'agente si limita a proporti una sezione di 2 righe da aggiungere. Le regole del wiki restano in `knowledge/CLAUDE.md`, separate dalle regole del codice.

### 3. Proteggi `raw/` con i permessi (consigliato)

Dai commenti al gist emerge che il solo prompt non basta a impedire che l'agente modifichi le sorgenti. Aggiungi quindi in `.claude/settings.json`:

```json
{ "permissions": { "deny": ["Edit(knowledge/raw/**)", "Write(knowledge/raw/**)"] } }
```

### 4. Fai il bootstrap

Usa [prompts/03-bootstrap-progetto-esistente.md](prompts/03-bootstrap-progetto-esistente.md). Ottieni una prima mappa del codice di al massimo 15 pagine, legate allo SHA del commit su cui sono state verificate. Il codice non va copiato in `raw/`: si cita per percorso e commit, così il lint può accorgersi quando una pagina diventa obsoleta.

### 5. Popola `raw/` con quello che il codice non dice

ADR, spec, RFC, postmortem, note delle riunioni, export dei ticket, documentazione dei fornitori. Per gli articoli web puoi usare Obsidian Web Clipper. Fai un ingest alla volta e controlla le pagine che l'agente propone di toccare.

### 6. Routine

| Quando | Comando |
|---|---|
| Arriva un documento nuovo | `/wiki-ingest knowledge/raw/...` |
| Hai una domanda sul progetto | `/wiki-query ...` (archivia le risposte utili in `syntheses/`) |
| Dopo una release o una volta a settimana | `/wiki-lint` (segnala le pagine superate dai commit successivi) |
| Onboarding di un collega | apri `knowledge/wiki/index.md` o la cartella in Obsidian (graph view) |

### 7. Attenzioni

- Revisiona le modifiche al wiki come se fossero codice: un ingest può toccare 10–15 pagine.
- Con poco più di 100 sorgenti `index.md` basta. Oltre, valuta [qmd](https://github.com/tobi/qmd) per la ricerca.
- Non mettere in `raw/` credenziali né dati personali, perché tutto finisce nella cronologia git.
- Lo schema evolve: quando una convenzione non funziona, chiedi all'agente di aggiornare `knowledge/CLAUDE.md`.
