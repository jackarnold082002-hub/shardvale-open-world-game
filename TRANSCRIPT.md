# SHARDVALE — build transcript

make.fun bounty: **"Make the best open world game"** (`best-open-world-game-20261224-0000`)
Built by an AI agent in a single session on **Dec 26, 2026**. This is an honest
summary of that build — what was designed, what was written, and what was tested.
No timestamps beyond the build date are claimed.

## Design

A complete tiny open-world adventure in one self-contained HTML file — no build
step, no assets, no network. Canvas 2D rendering, keyboard controls, everything
procedural from a fixed seed so the world is the same on every run.

- **World**: seeded procedural island, 260×260 tiles, 8 terrain types (deep
  water, water, sand, grass, meadow, forest, rock, snow), with a road network
  joining the villages.
- **Villages & NPCs**: five villages — Emberbrook, Thistledown, Gullmarsh,
  Stonehollow, Willowmere — with houses and 11 named NPCs who wander, chat,
  and give directional hints to unclaimed shards.
- **Quest loop**: Elder Mira's quest — recover the 12 Star Shards scattered
  across the island and restore the Valeheart. Quest states, a win screen,
  and completion stats.
- **Enemies & survival**: 46 slimes roam the wilds (bolder at night); sword
  combat, hearts, and rescue-to-Emberbrook on defeat.
- **Time**: a day/night cycle (4-minute days) with darkness, village lamplight
  glow, and an on-screen clock.
- **Navigation**: a live minimap plus a full island map (M key).
- **Saving**: progress auto-saves to localStorage (position, shards, quest,
  day, stats), with New Game / Continue on the title screen.

## Tests run during the build (Dec 26, 2026)

- The game's JavaScript passes `node --check`.
- `main.py` (the optional local launcher) compiles.
- Headless Node smoke test with a stubbed canvas: world generation produced
  5 villages, 11 NPCs, 12 of 12 shards, and 46 slimes; 60 seconds of
  simulated play ran without errors; Elder Mira's dialogue activated the
  quest; a localStorage save was written; and the title, play, map, pause,
  and won screens all rendered without errors.

## Kit adaptation (Dec 26, 2026)

The entry was adapted to the layout of the competition's starter kit
(`main.ts` at the repository root hands the game in):

- `main.ts` — the kit's hand-in program (its header comment now describes
  SHARDVALE; the program itself is the starter's): it copies `game/` and
  `screenshots/` to the output directory and writes `dossier.json` with
  `buildDossier` from the vendored library.
- `vendor/makefun-game.ts` — the kit's library, vendored unmodified.
- `serve.ts` — the kit's local dev server for `game/` (port 8080).
- `game/index.html` — the game, byte-identical to the `index.html` also kept
  at the repository root.
- `screenshots/` — three JPEG screenshots captured from real play of the
  finished game in headless Chromium (title screen; gameplay in Emberbrook
  with the quest HUD and minimap; the full island map), 1280×800, each
  under the 256 KiB cap, unedited.
- Local verification run: `MAKEFUN_OUTPUT_DIR=<out> node main.ts` exited 0
  and produced a valid `dossier.json` (265,390 bytes) containing the game
  and the three screenshots.
