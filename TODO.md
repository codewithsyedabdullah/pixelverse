# PIXELVERSE — Development Roadmap

Nobody pushes to `main` directly — work on a `milestone/<name>` branch
and open a PR.  One milestone per PR.

## MILESTONE 1 — Project foundation  ✅ COMPLETE (`b0ee154`)
- [x] Repository initialised on GitHub (public, default branch `main`)
- [x] Directory structure created
- [x] `.gitignore`, `requirements.txt`, `README.md`, `TODO.md`
- [x] `config.py` — constants, terrain properties, palette
- [x] `ui/theme.py` — dark theme + stylesheet
- [x] `ui/main_window.py` — main window skeleton with nav bar
- [x] `app.py` — entry point
- [x] Smoke test: application launches a window (offscreen)

## MILESTONE 2 — World canvas  ✅ COMPLETE (PR #8, merged `67ed71b`)
- [x] `engine/world.py` — grid 2D array, terrain types, coordinate system
- [x] `ui/canvas.py` — QGraphicsView pixel-art renderer, zoom, pan, grid toggle
- [x] Terrain rendering with sharp pixels (nearest-neighbour scaling)
- [x] Zoom in/out with wheel or toolbar buttons (clamped 0.25x–4.0x)
- [x] Pan by dragging with middle mouse button
- [x] Grid toggle shows/hides cell borders
- [x] Cell hover updates status bar with (x, y) and terrain type
- [x] 33 pytest cases covering world model and canvas
- [x] Acceptance: terrain renders correctly at multiple zoom levels

## MILESTONE 3 — World editing  ✅ COMPLETE (PR #10, merged `fda2361`)
- [x] `ui/toolbar.py` — left vertical tool palette
- [x] Terrain painting on canvas + eraser + selection + fill
- [x] `engine/commands.py` — undo/redo command history (uses `dsa/stack`)
- [x] `storage/serializer.py` — JSON save/load (`.pvworld`)
- [x] Flood fill uses `dsa.queue.Queue`
- [x] New world / save / load wired in UI
- [x] Tests for commands, serializer, and editing integration
- [x] Acceptance: paint → undo → redo → save → load round-trip

## MILESTONE 4 — DSA foundation  ✅ COMPLETE (PR #6, merged `ea154bb`)
- [x] `dsa/stack.py` — LIFO stack, backed by `dsa/linked_list.LinkedList`
- [x] `dsa/queue.py` — FIFO queue, backed by `dsa/linked_list.LinkedList`
- [x] `dsa/linked_list.py` — singly linked list, O(1) append/prepend
- [x] `dsa/hash_table.py` — separate-chaining hash map with auto-resize
- [x] `dsa/heap.py` — binary min-heap with stable tie-breaking
- [x] 55 pytest cases covering every structure

## MILESTONE 5 — Graph and pathfinding  ✅ COMPLETE (PR #11, merged `804a828`)
- [x] `algorithms/sorting.py` — bubble/insertion/merge/quick/heap sort (from scratch)
- [x] `algorithms/flood_fill.py` — 4-connected flood fill (uses `dsa/queue`)
- [x] `algorithms/graph_search.py` — BFS, DFS, A* (A* uses `dsa/heap`)
- [x] Path visualisation drawn on canvas (Find Path / Clear Path)
- [x] Tests for sorting, BFS/DFS/A*, and flood fill
- [x] Acceptance: BFS/DFS/A* find correct paths around obstacles

## MILESTONE 6 — Simulation engine  (NOT STARTED)
- [ ] `engine/simulation.py` — tick loop, statistics
- [ ] `engine/event_manager.py` — simulation event queue on `dsa/queue`
- [ ] `engine/entities.py` — Entity base class + Plant
- [ ] Resource management
- [ ] Acceptance: tick advances plant state deterministically

## MILESTONE 7 — Living organisms  (NOT STARTED)
- [ ] `engine/organisms.py` — Herbivore + Predator
- [ ] Death and reproduction conditions
- [ ] `engine/entity_registry.py` — hash-table-backed lookup
- [ ] Acceptance: herbivores eat and lose energy; predators hunt

## MILESTONE 8 — AI behaviour  (NOT STARTED)
- [ ] `ai/state_machine.py` — FSM states and transitions
- [ ] `ai/utility_ai.py` — utility scoring for action selection
- [ ] Predator avoidance and intelligent food searching
- [ ] Inspector displays decision reasoning and per-action scores
- [ ] Acceptance: organism switches states and inspector shows computed scores

## MILESTONE 9 — Analytics and DSA laboratory  (NOT STARTED)
- [ ] `ui/analytics_panel.py` — population charts (matplotlib)
- [ ] `ui/dsa_lab.py` — live visualisation of queue/heap/stack/frontier/visited
- [ ] `ui/simulation_controls.py` — run/pause/step/reset/speed
- [ ] Acceptance: charts show live data; DSA lab updates during pathfinding

## MILESTONE 10 — Environmental simulation  ✅ COMPLETE (PR #7, merged `50d3e25`)
- [x] `engine/clock.py` — day/night, weather, seasons (tick-based, deterministic)
- [x] `algorithms/cellular_automata.py` — fire spread, plant growth (seeded RNG, pure)
- [x] 13 pytest cases covering clock and cellular automata
- [x] Environmental mechanics: 4 seasons (Spring/Summer/Autumn/Winter, 30 days each)
- [x] Weather system: Rain/Clear/Cloudy/Snow per season
- [x] Fire spreads to grass/forest neighbors with configurable probability
- [x] Plant growth on soil next to existing grass/forest
- [x] Acceptance: day/night cycle advances; fire spreads to combustible cells

## MILESTONE 11 — Persistence and Q-learning  ✅ COMPLETE (PR #9, merged `cbf775e`)
- [x] `storage/database.py` — SQLite snapshots (save/load/delete/list/clear)
- [x] `storage/__init__.py` — package export
- [x] 8 pytest cases covering snapshot persistence
- [ ] `ai/q_learning.py` — optional adaptive behaviour (deferred)
- [x] Acceptance: snapshots save/load round-trip

## MILESTONE 12 — Final polish  (NOT STARTED)
- [ ] Integration testing across all modules
- [ ] Bug fixes and performance profiling
- [ ] Demo scenarios
- [ ] Documentation: `docs/ARCHITECTURE.md`, `DSA_MAPPING.md`, `AI_EXPLANATION.md`, `USER_GUIDE.md`, `COMPLEXITY.md`
- [ ] README and TODO finalised
- [ ] Acceptance: MVP checklist complete, all tests pass, app runs clean

---

## Progress summary

| Milestone | Status | Owner | Tests |
|-----------|--------|-------|-------|
| M1 — Foundation | ✅ COMPLETE | — | — |
| M2 — World canvas | ✅ COMPLETE | A | 33 |
| M3 — World editing | ✅ COMPLETE | A | 8 |
| M4 — DSA foundation | ✅ COMPLETE | A/B | 55 |
| M5 — Pathfinding | ✅ COMPLETE | A | 7 |
| M6 — Simulation engine | ⬜ NOT STARTED | B | — |
| M7 — Living organisms | ⬜ NOT STARTED | B | — |
| M8 — AI behaviour | ⬜ NOT STARTED | B | — |
| M9 — Analytics + DSA lab | ⬜ NOT STARTED | B | — |
| M10 — Environment | ✅ COMPLETE | C | 13 |
| M11 — Persistence | ✅ COMPLETE | C | 8 |
| M12 — Final polish | ⬜ NOT STARTED | C | — |

**Total: 124 tests, all passing. 7 of 12 milestones complete.**

## Team split (3 people)

| Person | Milestones | Owns |
|--------|-----------|------|
| **A** | M2, M3, M4, M5 | Canvas, editing, all DSA structures, sorting, flood fill, BFS/DFS/A* |
| **B** | M6, M7, M8, M9 | Simulation engine, organisms, FSM + utility AI, analytics + DSA lab |
| **C** | M10, M11, M12 | Clock/weather/seasons, SQLite persistence, all docs, final polish |

## Commit convention

```
feat:  <new feature>
style: <UI / visual change>
fix:   <bug fix>
test:  <added or updated tests>
docs:  <documentation change>
chore: <maintenance>
```

Every commit must represent genuine progress. No backdating, no empty commits.
