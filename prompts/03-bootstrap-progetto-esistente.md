# Prompt 3 — Bootstrap su un progetto esistente

Da eseguire dopo il [setup](01-setup.md). Crea una prima mappa del codice nel wiki, legata allo SHA del commit su cui è stata verificata.

```
<context>
Il wiki in [WIKI_DIR] è appena stato creato e lo schema è in [WIKI_DIR]/CLAUDE.md: leggilo per primo e seguine le convenzioni.
Questo repository contiene già codice e documentazione. Voglio una prima mappa del progetto dentro il wiki.
</context>

<task>
1. Esegui `git rev-parse HEAD` e usa lo SHA ottenuto come `verified_at`.
2. In SOLA LETTURA esplora la struttura del repo (cartelle top-level, entry point, manifest delle dipendenze, README, docs/ e ADR esistenti).
3. Proponimi al massimo 15 pagine da creare: 1 overview.md, pagine entity per i moduli o servizi principali, pagine concept per i concetti di dominio e i pattern architetturali. Per ognuna indica titolo, tipo e code_paths. Poi ATTENDI la mia conferma.
4. Dopo la conferma, crea le pagine con `code_paths` e `verified_at` nel frontmatter. Crea anche wiki/sources/codebase-<primi-7-caratteri-sha>.md come sorgente di riferimento: il codice non va copiato in raw/.
5. Elenca i documenti esistenti (README, docs/, ADR, spec) che conviene copiare in raw/ per gli ingest successivi. Non copiarli tu.
6. Aggiorna index.md e log.md.
</task>

<constraints>
- MAI modificare file fuori da [WIKI_DIR]. Il codice si legge e basta.
- Descrivi solo ciò che hai letto nel codice. Ciò che deduci va marcato con "[inferito]".
- Fermati dopo il punto 6 con un riepilogo: pagine create, punti incerti, prossimi ingest consigliati.
</constraints>
```
