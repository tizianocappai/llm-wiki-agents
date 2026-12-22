# Prompt 1 — Setup

Vale per progetti nuovi ed esistenti. Avvia Claude Code dalla root del repo, sostituisci `[WIKI_DIR]` (o lascialo vuoto per usare `knowledge/`) e incolla il blocco seguente.

```
<context>
Voglio adottare in questo repository il pattern "LLM Wiki" di Karpathy
(https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f).
Il pattern, in sintesi:
- Sorgenti raw: documenti che scelgo io. IMMUTABILI: li leggi, non li modifichi mai.
- Wiki: pagine markdown collegate tra loro, scritte e mantenute interamente da te (riassunti delle sorgenti, entità, concetti, confronti, overview). Il wiki si arricchisce a ogni sorgente.
- Schema: un file di istruzioni con struttura, convenzioni e workflow. Lo facciamo evolvere insieme.
- index.md: catalogo per categoria, con link e riassunto di una riga per ogni pagina. Si aggiorna a ogni ingest e si legge per primo in ogni query.
- log.md: append-only. Ogni voce inizia con `## [YYYY-MM-DD] <ingest|query|lint> | <titolo>`.
- Operazioni: ingest, query, lint.
Cartella del wiki: [WIKI_DIR] (se lasciato vuoto usa `knowledge/`).
</context>

<task>
1. Ispeziona il repo: elenca i file in root, verifica se esistono già CLAUDE.md, .claude/commands/ e [WIKI_DIR]. Riportami cosa hai trovato prima di creare qualsiasi file.
2. Crea questa struttura:
   [WIKI_DIR]/
     CLAUDE.md            ← schema (contenuto sotto)
     raw/                 ← sorgenti immutabili (+ .gitkeep)
     raw/assets/          ← immagini delle sorgenti (+ .gitkeep)
     wiki/index.md        ← intestazioni: Overview, Sources, Entities, Concepts, Syntheses
     wiki/log.md          ← prima voce: `## [OGGI] setup | Inizializzazione wiki`
     wiki/overview.md     ← sintesi globale, inizialmente vuota con frontmatter
     wiki/sources/  wiki/entities/  wiki/concepts/  wiki/syntheses/   (+ .gitkeep)
   .claude/commands/wiki-ingest.md, wiki-query.md, wiki-lint.md
3. Scrivi [WIKI_DIR]/CLAUDE.md con queste sezioni:
   - Scopo e ruoli: io scelgo le sorgenti e faccio domande; tu scrivi tutto il wiki.
   - Regole fisse: MAI modificare raw/. Ogni affermazione fattuale cita la propria fonte con un link relativo a wiki/sources/<slug>.md. Le contraddizioni non si risolvono in silenzio: finiscono nella sezione "## Contraddizioni aperte" della pagina, con entrambe le fonti.
   - Convenzioni: file in kebab-case; link markdown relativi standard (non [[wikilink]]), così funzionano sia su GitHub sia in Obsidian; frontmatter YAML su ogni pagina con `type` (source|entity|concept|synthesis|overview), `sources` (lista di slug), `updated` (YYYY-MM-DD). Campi opzionali per pagine che descrivono codice: `code_paths` (lista) e `verified_at` (SHA del commit su cui hai verificato).
   - Workflow INGEST:
     a) leggi questo schema, wiki/index.md e le ultime 5 voci del log (`grep "^## \[" wiki/log.md | tail -5`);
     b) leggi la sorgente per intero (se ha immagini, prima il testo e poi le immagini referenziate);
     c) riportami 3–7 takeaway e l'elenco delle pagine che creerai o modificherai, poi ATTENDI la mia conferma;
     d) crea wiki/sources/<slug>.md; crea o aggiorna le pagine entità e concetto; segnala le contraddizioni;
     e) aggiorna index.md, e overview.md se la sintesi globale cambia; aggiungi una voce al log.
     Una sorgente alla volta, salvo che io chieda un batch.
   - Workflow QUERY: leggi prima index.md, poi le pagine pertinenti; rispondi citando le pagine wiki; marca esplicitamente come "[non nel wiki]" qualsiasi cosa non coperta. Se la risposta ha valore duraturo, proponi di archiviarla in wiki/syntheses/ e archiviala solo se confermo. Aggiungi una voce al log.
   - Workflow LINT: cerca contraddizioni tra pagine, affermazioni superate da sorgenti più recenti, pagine orfane senza link in entrata, concetti citati ma senza pagina, link rotti, discrepanze tra index.md e i file presenti, lacune colmabili con nuove sorgenti; per le pagine con `code_paths` controlla `git log <verified_at>..HEAD -- <code_paths>`. Per ogni finding indica se l'hai verificato sulla sorgente o solo sul wiki. Produci un report numerato e correggi SOLO i punti che approvo. Aggiungi una voce al log.
4. Ogni file in .claude/commands/ fa leggere a Claude [WIKI_DIR]/CLAUDE.md e poi eseguire il workflow corrispondente usando $ARGUMENTS (ingest: path della sorgente; query: la domanda; lint: ambito opzionale).
</task>

<constraints>
- Crea solo i file elencati sopra. Nessuna dipendenza, script, plugin o CI.
- Se esiste già un CLAUDE.md in root: NON riscriverlo. Proponi di aggiungere in fondo solo questa sezione e attendi il mio ok prima di modificarlo:
  "## Knowledge wiki — Vedi [WIKI_DIR]/CLAUDE.md. Usa /wiki-ingest, /wiki-query, /wiki-lint."
- Se [WIKI_DIR] o uno dei comandi esiste già: fermati e chiedimi come procedere. MAI sovrascrivere.
- Fuori da [WIKI_DIR] e .claude/commands/ non toccare nulla.
</constraints>

<done_when>
- `find [WIKI_DIR] .claude/commands -type f | sort` mostra esattamente i file previsti.
- `grep "^## \[" [WIKI_DIR]/wiki/log.md` restituisce la voce di setup.
- Mi mostri l'output di questi due comandi e il contenuto di [WIKI_DIR]/CLAUDE.md, poi ti fermi.
</done_when>
```
