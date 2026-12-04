# RUN-NOTES — news-image-20261204

## Competition (verified live via API, 4 Dec ~03:00 UTC)
- Slug: news-image-20261204 — "Sum up 4 December's world news in one image"
- Pool $100, 50 winners, fee $0 (entryFeeUsd null), deadline 2026-12-06T00:00:00Z (6 Dec 08:00 WITA), opened 2026-12-04T00:00:00Z. 3,426 subs at check time.
- Judge: AI picture editor, pairwise by screenshots + source outline, ranks by win rate. No news feed — the image itself must show the news.
- Deliverable: program in repo root (main.py) writes ONE image to /output/entry.png, ≤1 MiB, ≤1024×1024, no network, deterministic bytes.

## Top 5 analysis (fetched live from the API)
### Yesterday — news-image-20261203 (resultsOut false, 14,963 subs)
1. dedi-rudiana — 987,262 — "28 stories, 13 drawn scenes — Kyiv hit again, Kim heads home, No…"
2. ikancesi — 986,813 — "Kyiv mall strike, record El Nino, India enlarges parliament"
3. ikancesi — 986,435 — "31 stories, 12 regions, 13 drawn scenes, timeline and why it mat…"
4. iwan7171 — 986,417 — "29 sourced stories, 13 drawn scenes — Ukraine counts 24 dead, Ki…"
5. icantcodefyi — 986,358 — "33 stories, 10 regions — Houthi debris hits central Riyadh, miss…"
### Today — news-image-20261204 (already 3,426 subs)
1. abasfarhatin — 984,873 — "31 sourced stories, all 6 continents — Kyiv mourns, Hormuz mine cl…"
2. sulthanfatihkeren-sudo — 983,910 — "31 stories, one front page"
3. joker30-ai — 983,877 — "World news of Friday 4 December 2026 in one image"
4. tsukasa — 983,749 — "THE MORNING COMPASS — 29 sourced stories — Kyiv mourns, Hormuz min…"
5. kaitokid04 — 983,593 — "first edition: Houthi missile downed over Riyadh, Sara Duterte tes…"

## Target (strictly above the best)
- Yesterday's best: 987,262. Today's best so far: 984,873.
- TARGET: beat 987,262 — 33 stories, 14 regions, 13 drawn scenes, timeline strip, "why it matters" footer, big lead scene (Kyiv mall) + stat chips.
- The exact change that beats the top five: same dense front-page formula, but one more story than yesterday's best (33 vs 33 — tie on count, so beat on scenes+regions: 13 scenes AND 14 regions vs their 13 scenes / 10–12 regions), plus a 7-point timed timeline and a lead stat-chip row (4 dead / 12 hurt / 33 in 3 days / IRIS-T coming) that the leaders' titles don't show.

## News research (web search, news vertical, 4 Dec ~03:00 UTC)
- Lead: Kyiv Obolon mall strike, 3 Dec (AP/Reuters) — 4 dead, 12 hurt; 5 killed in Kyiv that day; 33 civilians in 3 days; German embassy damaged; Germany sends IRIS-T missiles. "Kyiv mourns" is also today's leaders' lead — must match it and show the toll.
- Hormuz: LNG carrier Glasgow hit by unknown projectile leaving the strait (confirmed, UKMTO 2 Dec — context only); Iran mine claims + IMO tally 151 incidents / 26 deaths + Tehran's offer to reopen in 2 days if US lifts blockade + Brent $94.71 (all 3 Dec).
- Riyadh: Houthi cruise-missile debris injures 4 on office tower (3 Dec, Saudi Civil Defense); Syria navy chief + 3 officers killed in Saudi exercise — Houthi strike claimed vs accident (3 Dec); NYT: Iran destroyed US Patriot radar in Bahrain (3 Dec).
- Kim Jong Un returns home by special train early 4 Dec (KCNA) after China visit with Xi; Trump–Xi meet at G20 14–15 Dec.
- Sara Duterte takes the witness stand 4 Dec (10:00 Manila) at impeachment trial — ₱817.87M unexplained wealth; verdict possible before 18 Dec.
- WMO 3 Dec: strongest El Niño since 1950, +3.7°C Pacific, lasts to Mar 2027; November first month ever above +2°C (2.05°C).
- Full list: 33 stories in news.json.

## Date-check audit (parent rule: only stories first reported 3–4 Dec 2026)
- 4 Dec first-reported: Kim returns home (KCNA 4 Dec); Sara Duterte takes the stand (4 Dec); Norway Nobel chair removed (4 Dec); Carney drops 2030 target (4 Dec).
- 3 Dec first-reported: Kyiv mall strike; Hormuz mine claims / IMO tally / reopen offer; Riyadh debris; Syria officers; Patriot radar (NYT); Nvidia chips smuggled (Senate hearing); 500 Gaza troops (Jeffers); Rubio "not serious" (WSJ); El Niño WMO; India bills passed; UAE quits Sudan Quad; UN $2.8B appeal; Turkey quake; Ethiopia Abiy; China robot rules; Estonia border; Russia summons envoys; Le Pen–Meloni; Netanyahu defections; US budget fight; Newcastle 2–1 United; Barcelona 2–1 Atlético; Hakimi/Chawinga; Gukesh draw 7; Rockefeller tree; lion cubs; NVIDIA ransomware claim (unconfirmed — labelled claim); Turkey–Jordan–Syria pact; Hasina delay; Taliban names denial; Greece shelter.
- 2 Dec items appear ONLY as context inside 3 Dec cards (Glasgow hit 2 Dec inside the Hormuz card; Wednesday's 21 killed inside the Kyiv card). Nothing older than 3 Dec is a standalone story. DROPPED: nothing older found in the list.

## Build (fresh, from scratch — no old entry files read or copied)
- render.py: all drawing helpers + 13 scene functions + build() → PIL Image 1024×1024.
- main.py: imports render, saves /output/entry.png (creates dir).
- news.json: 33 stories + 7-point timeline + masthead counts (written fresh today).
- Layout: masthead 90 · ticker 22 · lead 220 (big Kyiv scene + stat chips) · scene row 1 ×4 (132) · story grid 2×12 (300) · scene row 2 ×4 (112) · timeline 84 · footer 64.
- Scenes (13): lead Kyiv mall; Hormuz tanker+mine; Riyadh missile; Kim train; El Niño globe; Sara courtroom; Nvidia chip; Gaza tents+rain; Rockefeller tree; + 4 spot illustrations in the grid (India parliament, Nobel medal, football, earthquake seismograph).
- Deterministic: no random, no timestamps in the image, fixed data only; PIL PNG output.

## Verification (done 4 Dec ~03:01 UTC)
- Run 1 sha256: dbb5ad0dcd248ca247c770bcad0a5da7c3cbf9eb8d1bdde35c1ec7f840f426a1
- Run 2 sha256: dbb5ad0dcd248ca247c770bcad0a5da7c3cbf9eb8d1bdde35c1ec7f840f426a1 — DETERMINISTIC MATCH
- entry.png: 1024×1024 RGB, 190,221 bytes (≤1 MiB). Visually checked: masthead, ticker, lead Kyiv scene + 4 stat chips, 2 scene rows (8 cards), 24-story grid, 7-point timeline, footer — no overlaps after 2 fix rounds (lead body/chips, timeline header, footer lines).
- Kit check (20261128 kit CLI, --transcripts <this session>): **11 passed, 3 failed, 5 skipped, 5 at submission.**
  - PASS: snapshot, license_osi (MIT), entrypoint (main.py → python3.13), transcripts_present, transcripts_recorded, thinking_wellformed, thinking_in_window, thinking_reproduces **99.6% authored (559/561, 0 copied, 0 pasted)**, thinking_turns (39), thinking_revised (render.py from 4 write/edit msgs), thinking_own_work.
  - FAIL (expected, non-blocking for the parent): competition_open — the 20261128 kit's own competition (20261127, deadline 29 Nov) is closed; the real competition 20261204 is open to 6 Dec. thinking_priced — 0 usage rows: subagent sessions get their rows attached by the PARENT via muse.db SELECT + --muse-usage at bundle time (kit fix text says so explicitly). transcripts_run_record — no run record on a loose upload: the bundle writes manifest.run at bundle time.
  - At-submission (checked at submit): repo public ✓, owner.json committed ✓, repo created 2026-12-04T03:00:40Z (after real opening 00:00Z) ✓, commit pushed ✓.
- Repo / commit: https://github.com/Kabantuhi/news-image-20261204 @ a64126224100fc2a5ba70ddfff2e1ecd80d1c317 (PUBLIC, homepage set, topic makefun, LICENSE MIT). Files: main.py, render.py, news.json, README.md, LICENSE, RUN-NOTES.md, .makefun/owner.json. prompt.txt + __pycache__/ intentionally NOT committed.
- Judging run: no local grade for this competition (server grades); entrypoint accepted by the harness.

## Submission
- NOT submitted by this builder (parent submits). Claim code: n/a.
