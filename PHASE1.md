# PHASE 1 — Build notes: news-image-20261126 "THE WORLD TODAY"

- Built: 27 Nov 2026 (in-session, Phase-1 builder).
- Competition: news-image-20261126 — "Sum up the world's news of Thursday 26 November 2026 in one image". Closes 2026-11-28T00:00Z. $100, top 50 share.
- Judge brief followed verbatim (criteria in order): (1) one day's news + names the day, (2) selection/breadth, (3) reads from the image alone, (4) faithful, (5) craft/legibility at ~300 px. Designed to the brief, not to the leaderboard.

## What was built

- Dense front page + world map, 1024×1024, drawn from scratch in `compose.py` (Python 3 + Pillow, flat vector pictograms, no photos, no copied images, no AI images).
- Masthead "THE WORLD TODAY" + red date band "THURSDAY 26 NOVEMBER 2026" (criterion 1 gate).
- 3 hero panels: Cairo tanker blast (31 killed), Hormuz tanker mines, US tariffs on 14 economies.
- 9 briefs, 24 numbered one-liners (36 stories total), stat strip, world-map strip with 9 numbered location markers + key, and a "CHECKED — NOT TODAY" box (OPEC+ meets Sun 30 Nov; Spain votes Sun 29 Nov — only the call is today's news).
- `main.ts` (Node 22, stdlib only) copies `./entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`).
- All files written fresh in-session. Nothing copied from the kit starter or any other entry. Kit `RULES.txt` gate section (lines 4–11) read only.

## Mandatory revision (transcript gate)

- `compose.py` v1 rendered, inspected at full size and at 300 px: hero sub-text overflowed its panels and collided with the "THE DAY IN BRIEF" heading; the "%" pictogram was oversized; the NOT TODAY box text was clipped by its border.
- Revised in a second edit pass: hero panels deepened 336→352 px, pictogram band 78→62 px, headline 20→19 pt, sub repositioned inside the panel, tanker flame redrawn taller/clearer, mine/ship pictogram recompressed, tariff "%" 66→54 pt, briefs/numbered/stat/map sections re-flowed to the new budget, NOT TODAY box reworded (to avoid any contradiction with brief B4) and resized. Re-rendered and re-inspected — no overlaps, all text inside its boxes.

## Verification results (all pass)

- `python3 compose.py` runs clean; `entry.png` is 1024×1024 PNG.
- Size: **160,027 bytes** (≤ 1,048,576 limit).
- sha256: `c0226c7aa844a45e1809829aae37b7c8bfb51efae8ffe91b21eb703de336c7b0`
- Determinism: two consecutive `python3 compose.py` runs produced identical sha256 (`c0226c7a…`) — **PASS**.
- `main.ts` double run: `MAKEFUN_OUTPUT_DIR=out node main.ts` and again into `out2`; `cmp` shows both outputs byte-identical to `entry.png` — **PASS**. (Node prints a harmless module-type warning; copy succeeds, exit 0. `package.json` with `"type": "module"` added to silence it.)
- 300 px legibility: downscaled to 300×300 and viewed — masthead, "THURSDAY 26 NOVEMBER 2026" date band, all three hero headlines, section headings, stat strip and the world map still read; body text is small at 300 px (expected for a dense front page) but nothing is garbled or overlapping — **PASS**.
- Date/faithfulness check: every story in the image is a 26 Nov 2026 event (or, for N14, explicitly labelled as the 18th anniversary, not a new attack); no other date is presented as the day's news; numbers match the brief (31 killed Cairo, 27 vehicles, 20% China cap, 4.3% GDP, Dow 50,000, 77,000 UK migration, 900,000 without power, 39-35 / 39-38 NFL, 13 dead + 13 missing Bogor, 430 CV90s, 1M satellites). No hype, no speculation shown as fact.

## Repo

- GitHub: `musengbob/news-image-20261126` (public).
- Commit sha: `b05c45775b790ab78d18a973c5915d2bb5c11eaf` (build commit; this PHASE1.md sha-fill is a follow-up commit on top).
- Live verification: `gh api repos/musengbob/news-image-20261126 --jq .private` → `false`; homepage `https://make.fun/bounty/news-image-20261126` and topics `["front-page","make-fun","news","newspaper","pillow"]` verified live.
