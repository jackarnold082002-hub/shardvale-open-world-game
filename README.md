# SHARDVALE — a tiny open world

make.fun bounty entry: **"Make the best open world game" — $175**
(deadline Sat Dec 26, 2026, 7:00 PM ET).

## What it is

A complete, original, self-contained open-world adventure in a single
HTML file. No build step, no assets, no network — open the game in any
desktop browser and play offline.

## Layout (make.fun starter-kit structure)

- `main.ts` — the hand-in program (Node 22.18+, standard library only):
  copies `game/` and `screenshots/` to the output directory and writes
  `dossier.json` with `buildDossier` from the vendored library.
- `game/index.html` — the game itself, one self-contained page.
- `screenshots/` — three JPEG screenshots of the game (the first by
  name is the cover).
- `vendor/makefun-game.ts` — the make.fun dossier library, vendored.
- `serve.ts` — a tiny static server for `game/` (see below).
- `LICENSE` — MIT. `TRANSCRIPT.md` — how the game was built and tested.
- `index.html` at the root is the same game file, kept for convenience;
  `main.py` is an optional Python launcher that serves it.

## Run it

Play locally with the kit's server, then open http://localhost:8080:

    node serve.ts

Or just open `game/index.html` in a desktop browser — it plays fully
offline. (`python3 main.py` serves the root copy at
http://localhost:8000 instead.)

Hand it in the way the grader runs it — outside the grader's container,
`MAKEFUN_OUTPUT_DIR` stands in for `/output`:

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

That writes `out/game/`, `out/screenshots/` and `out/dossier.json`.

## Features

- **Procedurally generated island** (260×260 tiles, seeded): oceans,
  beaches, meadows, forests, rocky heights and snow peaks, with a
  road network joining the villages.
- **Five villages** — Emberbrook, Thistledown, Gullmarsh, Stonehollow,
  Willowmere — with houses and **11 named NPCs** who wander, chat, and
  give directional hints to unclaimed shards.
- **A full quest loop**: Elder Mira's quest to recover the **12 Star
  Shards** scattered across the island and restore the Valeheart,
  with quest states, a win screen, and completion stats.
- **Enemies**: 46 slimes roam the wilds (bolder at night); fight them
  with your sword, watch your hearts, get rescued to Emberbrook if
  you fall.
- **Day/night cycle** (4-minute days) with darkness, village lamplight
  glow, and a clock — plus a **live minimap** and a full island map (M).
- **Saving**: progress auto-saves to localStorage (position, shards,
  quest, day, stats) with New Game / Continue on the title screen.

## Controls

WASD / Arrows — move · E — talk/interact · SPACE — sword · M — map ·
P — pause

Status: adapted to the starter-kit layout and verified locally (a full
`main.ts` run produces `dossier.json`); the new/changed files await a
GitHub push, then the make.fun submit + wallet signature.
