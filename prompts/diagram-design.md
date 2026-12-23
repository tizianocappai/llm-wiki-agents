# Diagram design

Visual and interaction rules for `diagram-template.html`, the page that `wiki diagram` writes. The template implements these rules. The DIAGRAM workflow never changes the template: it only replaces the data block. Change this file first, then the template, in the same commit.

## Scene and mode

A developer or a coding agent's user opens `[WIKI_DIR]/diagram.html` from disk, next to their editor, to see what the wiki knows and how its pages connect. They look for one page, read its summary, follow its neighbours, then open the file. It is a tool (Operate mode): familiar controls, dense when needed, no decoration.

The page inherits the visual world of the project page (`docs/index.html`): white ground, black ink, system sans, monospace only for paths and data, hairlines, 8px unit. The only colour on the page encodes a page `type`.

## Hard limits

- One self-contained HTML file. CSS and JS inline. No CDN, no remote font, no remote image, no request of any kind. It works offline with a double click.
- No dependencies. The layout is a simple force-directed simulation in vanilla JS.
- The data lives only in `<script type="application/json" id="wiki-data">`. The template ships with an empty graph: `{"generated":"","nodes":[],"edges":[]}`.
- No element without information or an action: no shadows, gradients, cards, icon tiles, badges, decorative borders or backgrounds. Containers use neutral tokens only.

## Tokens

| Token | Light | Dark | Use |
|---|---|---|---|
| `--paper` | `#ffffff` | `#141413` | page and graph ground |
| `--well` | `#f1f1ef` | `#1f1f1d` | input fill, pressed filter, detail panel ground on mobile |
| `--ink` | `#111111` | `#f1f1ef` | text, focus ring, selected ring, highlighted edges |
| `--ink-2` | `#5c5c58` | `#a3a39c` | secondary text, `source` and `other` nodes |
| `--hair` | `#dcdcd8` | `#33332f` | dividers that separate regions (toolbar, panel) |
| `--edge` | `#b9b9b3` | `#4a4a46` | default edges |

Theme follows `prefers-color-scheme`. There is no theme toggle. `color-scheme: light dark`.

### Node colour by type

| type | Light | Dark | Shape |
|---|---|---|---|
| `overview` | `#111111` | `#f1f1ef` | circle, largest |
| `entity` | `#1f5fc4` | `#6ea6ff` | circle |
| `concept` | `#13804a` | `#43c07f` | circle |
| `synthesis` | `#a0287a` | `#f07ab8` | circle |
| `decision` | `#9a5800` | `#e8a33a` | diamond |
| `source` | `--ink-2` | `--ink-2` | ring (2px stroke, no fill) |
| `other` | `--ink-2` | `--ink-2` | small circle |

Checked: every node colour has at least 4.7:1 contrast on its ground. The filled colours stay at least ΔE 15 apart under deuteranopia, protanopia and tritanopia. Colour is never the only cue: `source` and `decision` also differ by shape, and the type is written in words in the filters, the search results and the detail panel.

### Type

- One family: `system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif`.
- Mono for file paths and dates only: `ui-monospace, "SF Mono", SFMono-Regular, Menlo, Consolas, "Liberation Mono", monospace`.
- Fixed rem scale, ratio about 1.2: 12px (graph labels, counts), 14px (controls, lists), 16px (body, summary), 20px/700 (panel title), 16px/700 (page title).
- Counts and dates use `font-variant-numeric: tabular-nums`.

### Space, shape, motion

- Unit 8px. Toolbar padding 8px 16px. Panel padding 24px (16px under 600px wide).
- Radius 6px on inputs and buttons, nowhere else.
- Transitions 150ms, `cubic-bezier(0.23, 1, 0.32, 1)`, on opacity and colour only.

## Layout

- **Toolbar** (top, one row, `--hair` line below): page title "Wiki map", the search field, the type filters. A meta line states `<n> pages · <m> links · generated <date>` in `--ink-2`.
- **Graph**: fills the rest of the viewport. The zoom controls sit at its bottom right corner, at every width.
- **Detail panel**: only when a node is selected. At 900px wide and above, a 360px column on the right, `--hair` line on its left, graph resizes beside it. Below 900px, a bottom sheet, max 60vh, `--well` ground, scrolls inside.
- Below 600px the toolbar wraps: title and meta on line one, search full width on line two, filters on line three as one horizontally scrollable row. No horizontal page scroll at 375px.
- Touch targets at least 44px below 900px, at least 32px above.

## Graph

- **Node size**: radius 5px + 1.5 × √degree, capped at 14px. `overview` at 14px.
- **Edges**: one style for all kinds, 1px `--edge`, no arrowheads. The kind (`link`, `related`, `source`) appears only in the detail panel.
- **Labels**: the title, 12px, `--ink`, with a 3px `--paper` halo (`paint-order: stroke`) so it reads over edges. Shown for the hovered, focused and selected node and its neighbours; for every node when the graph has 40 nodes or fewer and zoom is 0.8 or more, or when zoom is 1.5 or more. Truncate at 28 characters with an ellipsis; the full title is in the panel.
- **Initial view**: the layout settles, then fits all nodes with 32px margin. One node sits in the centre. Zoom range 0.2 to 4.

## States

| State | Node | Edges | Label |
|---|---|---|---|
| default | type colour | `--edge` | per label rule |
| hover / focus | 2px `--ink` ring, 2px gap | its edges in `--ink` | shown |
| selected | 3px `--ink` ring, 2px gap | its edges 1.5px `--ink` | shown, 700 |
| neighbour of selected | full opacity | `--ink` | shown |
| dimmed (not selected, not a neighbour; or not matching the search) | opacity 0.15 | opacity 0.1 | hidden |
| filtered out by type | removed from the graph and the layout | removed | — |

Only one node is selected at a time. A search query dims non-matching nodes; clearing it restores the view.

## Controls

- **Search**: `<input type="search">`, visible label "Search pages" (visually hidden, placeholder "Search pages"). Matches titles, case and accent insensitive, as you type. Below it, a listbox of up to 8 results: title, then type in `--ink-2`. Up/Down move, Enter selects and centres the node, Esc clears. No result: "No page matches "<query>"."
- **Type filters**: one toggle button per type present in the data, in the order of the table above: node shape in its colour, type name, count. `aria-pressed`. Pressed is the default; an unpressed filter shows `--ink-2` text and a hollow shape. At least one stays pressed.
- **Zoom**: buttons "Zoom in", "Zoom out", "Fit" (text labels, `aria-label` with the same words). Wheel and pinch zoom around the pointer. Drag the ground to pan. Drag a node to move it; it stays where you drop it.
- **Click** on a node selects it. Click on the ground clears the selection.

## Detail panel

In this order:

1. Title, `<h2>`, 20px/700.
2. Type (with its node shape) and `updated` date, one line, `--ink-2`.
3. File path, mono, wraps anywhere, with two actions: "Open file" (link to the file, relative to `diagram.html`) and "Copy path" (writes the path to the clipboard, then reads "Copied" for 1.5s).
4. Summary, 16px, max 65ch.
5. Neighbours, grouped under small headings, each group only if it is not empty: "Links to", "Linked from", "Sources", "Cited by". `related` edges count as links. Each neighbour is a button with its type shape and title; it selects that node.
6. "Close" button, top right. Esc also closes.

## Empty and edge cases

- **0 nodes**: no graph, no filters. One centred message: "This wiki has no pages yet." and below it "Run `wiki ingest <path>`, then `wiki diagram` again."
- **1 node**: the node in the centre with its label; selecting it works as usual.
- **About 200 nodes**: labels follow the label rule; the simulation stops after it settles or after 300 ticks, whichever comes first.
- Missing `summary` or `updated`: the line is left out, never "undefined".

## Keyboard and screen readers

- Tab order: search, filters, zoom controls, graph, panel.
- The graph is one tab stop (`role="application"`, `aria-label="Wiki map, <n> pages. Arrow keys move between pages."`). Arrow keys move focus to the nearest visible node in that direction; Enter or Space selects it; Esc clears the selection; `+`, `-` and `0` zoom in, zoom out and fit. The focused node is announced in a polite live region: "<title>, <type>, <k> links".
- Focus ring on every control: 2px `--ink`, 2px offset.
- Every node is also reachable without the graph: search results and neighbour lists.

## Reduced motion

With `prefers-reduced-motion: reduce`, the layout is computed before the first paint and shown settled. No animated zoom or centring: the view jumps. Opacity transitions are off.
