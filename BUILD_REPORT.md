# BUILD REPORT — Sincerely Not Sorry: A Housecat's One-Line Apology

- **Bounty:** `u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a`
  ("Sincerely Not Sorry: A Housecat's One-Line Apology", $2 winner-take-all)
- **Builder session:** 1 Dec 2026, coordinator session (mode pengecualian
  cut-off; entries_close 2026-12-01T12:55:00Z = 19:55 WIB; round cutoff
  09:54:15Z = 16:54 WIB)
- **Kit:** fresh download 1 Dec 2026 09:11 UTC from
  `https://make.fun/c/<slug>/kit` (tar.gz 17.014.648 bytes) into
  `~/workspace/makefun/housecat-apology-kit/` — kit level per kit.json,
  vendor untouched.
- **Filter check (verified):** FREE — API `entryFeeUsd: null`,
  `entryFeesUsd: "0.00"`; no social-media submission requirement — the
  entry is one text line written by a program, judged pairwise; nothing
  is posted to X/YouTube/TikTok/Instagram/Facebook.
- **Judge brief (RULES.txt, §31 judge-briefs.md):** z-ai/glm-5.3-flash,
  pairwise, no tie, margin 1–5, two calls per game (both orders).
  Criteria in order: (1) one sentence, housecat apology for coffee on
  keyboard; (2) unapologetic; (3) funny first read, fresh angle;
  (4) feline logic + one concrete cat detail; (5) clean one breath,
  final words land the joke. Gate: 1–200 chars UTF-8, not only
  whitespace.

## Entry

**Submitted line (C7):**

> Sorry — the mug was blocking my view of the bird outside, so I moved it, and the coffee went all over your keyboard, which took it like the loyal servant it is.

- 160 characters, 162 bytes UTF-8, one sentence, ends with a period.
- `main.py` writes the fixed constant to `/output/entry.txt` with a
  plain `open()` + `write()` (no tempfile/os.replace — the pattern that
  broke `run_completes` in the one-liner-room attempt 1) and chmods the
  file 0o644; it only `makedirs("/output")`, never chmods the directory.
- No network, no clock, no randomness, no environment input.

## Drafting

15 candidates drafted from scratch (see CANDIDATES.md), 5 cut before the
duel with reasons (C3 "baptise" echoes the bounty summary's own wording;
C5/C12/C14/C15 weak on criterion 4 or muddled). Round-robin pairwise
duel over the top 9, first differing criterion decides: **C7 7–0**,
runner-up C6 5–1, third C16 3–2. No candidate copies any other entry,
anchor, or reference text; the one published entry text seen in the
competition feed (a "7:40 / finish the job" line) was deliberately not
imitated — no candidate shares its structure.

## Verification (builder)

- `python3 main.py` run twice: outputs byte-identical,
  SHA-256 `25e8917f338542e886a641d52838e75a8b51a1160a32b86a0cfd9d18be275e63`.
- Gate: 160 chars (1–200 ✓), UTF-8 ✓, non-whitespace ✓, one sentence ✓.
- Candidate character counts in CANDIDATES.md re-measured by script
  after a first-pass counting error was caught (C1 160 not 178, C7 160
  not 168, etc.) — all counts in the file are now the script-measured
  values.

## Files in this repo

- `main.py` — entrypoint (root, program/v1)
- `CANDIDATES.md` — 15 candidates + cuts + round-robin record
- `BUILD_REPORT.md` — this file
- `TEST_REPORT.md`, `SIM_JUDGE_REPORT.md` — added by later steps
- `README.md`, `LICENSE`, `.makefun/owner.json` — added at repo step
