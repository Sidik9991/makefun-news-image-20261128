# BUILD-STATUS — news-image-20261128 (Saturday 28 November 2026)

## BUILT — 2026-11-29 ~02:5x WIB (this session)

**Status: entry BUILT, render audit CLEAN. NOT bundled/checked/submitted
yet — UJI below must be verified first (hard gate), then bundle → check
→ submit.**

- **Repo:** Sidik9991/makefun-news-image-20261128 (to be created + pushed
  by this session; see "Remaining steps").
- **Title (exact, 166 chars):** "The World in One Day — Saturday 28
  November 2026: 37 stories, 10 regions, 15 pictured, date-checked —
  Victoria landslide; Taiwan votes nuclear yes; Kunar school blast"
- **entry.png:** 1024×1024, **249,391 bytes**, sha256
  **cf867159b2f84a20040e93d54c8783463aa30cb6e2cbbd3d21d64974bd4b1b0a**.
  Drawn fresh this session with a new Pillow atlas renderer written
  in-session (NOT a copy of the 20261127b or 20261126b draw code —
  transcript gate). Final render: **AUDIT CLEAN, zero defects**.
  Viewed at full size and at a 300 px downscale: the date, all three
  lead headlines and all three key-number banners stay legible at
  300 px.
- **main.ts:** Node stdlib only — validates the shipped PNG (signature,
  ≤1 MiB, ≤1024×1024, IEND tail, sha256) and copies it byte-for-byte
  to the output dir. Tested three times (two output dirs + once from
  a different working directory): all three outputs byte-identical to
  the committed entry.png (sha256 above).

## Content — 37 dated stories, 10 regions, 15 pictured

- **Lead 1 — Labor out after 12 years in Victoria landslide**
  (Oceania). Coalition 49+ of 88 seats; Labor 54 → ~5; Jess Wilson,
  36, first woman to win the premiership at the polls; Premier Ben
  Carroll concedes and loses his own seat, Niddrie. Sources: Reuters ·
  ABC. Banner: "COALITION 49+ OF 88 · LABOR 54 → 5".
- **Lead 2 — Taiwan votes: KMT holds the cities, nuclear wins**
  (East Asia). KMT 11, DPP 10, independent 1 of 22 mayoral races;
  nuclear referendum PASSES, 7,434,677 yes (62.0%); China sent 33
  warplanes + 8 warships around the island. Sources: Central Election
  Commission · Guardian. Banner: "KMT 11 · DPP 10 · NUCLEAR YES 62%".
- **Lead 3 — Blast beside Afghan school kills 10 children**
  (South Asia). Mining explosives depot beside a school in Asadabad,
  Kunar; 10 killed (mostly children), 110 hurt; officials blame
  negligence. Sources: AP (updated 10/110) · Reuters (early 7/99).
  Banner: "10 KILLED · 110 HURT — MOSTLY CHILDREN".
- **12 small panels, every one pictured:** Russia claims record drone
  night — 1,246 downed (CLAIM; Ukraine: 162 fired, 141 downed);
  Myanmar wedding strike ~20 dead; Houthi–Saudi attacks on rival
  capitals; ITLOS 18–3 rejects Argentina's Falklands bid; Netanyahu
  offers Eisenkot rotating premiership; Italy: Iranian-made drone
  killed 2 in Kuwait; Zelenskyy calls Trump–Putin friendship
  "strange"; El Niño floods in Peru/Ecuador (34 dead); IDF confirms
  Gaza clinic strike, 2 MSF guards dead; Estonia to close Russia
  border 1 Dec; North Korea hackers launder $6.3bn crypto haul; US
  women reach 2027 World Cup, 8–0.
- **Plus:** KPI strip (6 checkable numbers), UTC timeline (7 items),
  counted region bar (Europe 8 · East Asia 6 · Middle East 5 · Latin
  America 5 · Oceania 3 · N America 3 · S Asia 2 · Africa 2 ·
  SE Asia 2 · Global 1), numbered pin map (15 pins, min-distance
  audited 22.0 px), 22 one-line digest stories each printing its
  source, DATE CHECK strip (12 items), certainty key in the footer
  only.

## UJI — mock-judge vs public top entries (RULES.txt criteria 1–5, #1 as gate)

**Comparators.** The live 20261128 board is blind (24 entries, rates
withheld, no scored top to judge against — verified via API
02:1x WIB 29 Nov). So the head-to-head uses the public winners/top
of previous editions, whose images and verdicts are on the record:
@jolly-stork-27 atlas22b (dev #1 on 20261122, 0.992370, 12W/0D/0L);
@regian (winner 20261123, 0.840730); @superskie (winner 19–21 Nov,
frozen template); @kiencx (news-image-20261122 dev 0.990075); and
our own baselines — 20261126 edition (dev #196/7,124, 0.9807) and
the 20261127 refresh (submitted 28 Nov 19:29 WIB, id 01a22220).
Live-board note: dev #7 lightveila-lv1 already advertises "45 dated
stories, 7 regions" — volume is the field's table stakes, not our
edge.

1. **One day's news, names the day — WIN.** "SATURDAY 28 NOVEMBER
   2026" is the largest type on the page; the sub-headline names the
   three leads; DATE CHECK fences out 12 other-day stories by name
   and date (incl. Spain's vote, Sun 29 Nov — not yet). The
   winners' pattern is identical (giant dated masthead + date check);
   ours additionally names the two biggest Saturday elections in the
   masthead itself. No comparator fails the gate; ours matches the
   winners' discipline and exceeds our 20261126 edition, whose DATE
   CHECK was thinner.
2. **Selection and breadth — WIN (narrow).** Lead trio = the three
   biggest Saturday wires by every roundup (Victoria landslide,
   Taiwan vote + nuclear referendum, Kunar blast) — two elections
   that decided governments plus the day's deadliest single event.
   Breadth 37 stories / 10 regions vs the winners' 29–51 stories /
   7–9 regions and our 20261126 edition's 37/9. The known gap vs
   @regian's winner: his edition carried a stronger Middle East lead
   (blockade runner); ours puts the blockade's Saturday follow-up
   (CENTCOM toll denial) in DATE CHECK because it was posted Friday
   night US time — the date-correct call, kept deliberately.
3. **It reads — WIN (narrow).** Lead banners carry the key numbers;
   every card and digest line prints its source; decks are one line
   ≤90 chars; date + 3 headlines + 3 banners verified legible at
   300 px (preview-300.png). The winners' pages are denser at full
   size; ours stays legible where the judge's 300 px view counts.
   Improvement over our 20261126 edition: panel text area widened
   (scene 76→64 px) after the audit caught two fit failures, and
   scene art zoomed 1.6× so pictograms fill their tiles.
4. **Faithful — WIN.** Every printed number is wire-verified from
   two sources for the leads; the two biggest unverified numbers
   (Russia's 1,246 drones; the Hormuz mine claims) are labelled
   CLAIM / kept out of the leads. The 24 Nov failure mode (Hormuz
   claim as lead, our worst day, 0.5212) is avoided: the Saturday
   Hormuz development is not a lead at all. The Kunar toll uses
   AP's updated 10/110, not Reuters' early 7/99.
5. **Craft — LEVEL.** One clear composition, clean flat-vector
   render, legible at 300 px, no smears or garbled text. The
   winners' scene art is richer at full size; ours is plainer but
   less cluttered at thumbnail size, and the zoom pass closed the
   worst of the gap (sparse tiles in pass 1 → filled tiles in
   pass 2).
- **Verdict: SHIP.** The entry matches or beats the public winners'
  format on every criterion and improves on our own 20261126
  baseline (dev #196) on date discipline (12-item DATE CHECK vs a
  thinner one), lead strength (two government-deciding elections +
  the day's deadliest event), and 300 px legibility (verified).
  Known gaps vs the winners (plainer scene art; no South-Asia lead
  beyond Kunar) are not gate-criterion losses.
- **What changed because of UJI:** (a) the 1,246-drone figure stays
  a CLAIM-tagged panel, never a lead, after re-checking the 24 Nov
  failure mode; (b) the CENTCOM toll denial was demoted from a
  panel to DATE CHECK once its Friday-night posting time was
  verified — a Saturday page must not lead with Friday news;
  (c) S&P's France outlook cut was likewise demoted to DATE CHECK
  (Reuters dateline Paris, Nov 27); (d) panel text area widened and
  scenes zoomed after the audit caught fit failures in pass 1;
  (e) digest held at 22 lines (not 24+) to protect 300 px legibility.

## DATE CHECK discards (named on the page)

Spain votes in snap election (Sun 29 Nov — not yet); S&P cuts France
outlook (Fri 27 Nov); CENTCOM denies $2.5m Hormuz toll (Fri 27 Nov,
late); Germany €556bn budget (Fri 27 Nov); Chinese shares +4.2% ·
Wall St +1.6% (Fri 27 Nov closes); EU budget summit fails
(Fri 27 Nov); Mackenzie guilty, 123 deaths (Fri 27 Nov); Canada
upholds Bill 21 (Fri 27 Nov); Uganda Ebola trial begins (Fri 27 Nov);
Peru helicopter crash, 8 dead (Fri 27 Nov); OpenAI countersues Apple
(Fri 27 Nov); Mexico DEA complaint (Fri 27 Nov).

## Mandate A — hard audit gate: CLEAN

- The draw script raises (build FAILS) on any text that cannot fit
  its box even after shrinking to the floor, any map-pin pair closer
  than 18 px, or a PNG over 1 MiB. No truncation exists anywhere in
  the code path.
- Audit caught and forced fixes during this build (all fixed, then
  re-rendered): (1) panel headline "Russia claims record drone night:
  1,246 downed" did not fit 2 lines — shortened, 1,246 moved to the
  deck line; (2) the same panel's deck line did not fit — panel text
  area widened (scene 76→64 px); (3) a timeline item did not fit its
  slot — all timeline items shortened; (4) region bar did not fit one
  line — split into two lines; (5) DATE CHECK did not fit two lines
  — items compressed, header carries the shared "Fri 27 Nov" date.
  Final render: **AUDIT CLEAN, zero defects**.
- Map pins: repulsion pass + audit assert min pairwise distance
  ≥18 px — passed at **22.0 px**.
- 300 px legibility: preview-300.png viewed — date, all three lead
  headlines and all three key-number banners read clearly at 300 px.

## Entrypoint + runtime

- `main.ts` (Node 24, stdlib only): validates shipped PNG, copies
  byte-for-byte to MAKEFUN_OUTPUT_DIR. Tested three times (two
  output dirs + once from a different working directory); all three
  outputs byte-identical to the repo PNG (sha256 cf867159…).
- `draw.py` needs Pillow (10.2.0 available); deterministic, no
  network at grade time (main.ts is a pure copy). No `main.py` exists
  at the repo root; the drawing program is `draw.py`.

## Remaining steps (this session)

1. `makefun init` in the new repo (root beacon BEFORE any commit),
   then commit (LICENSE via init, entry files, README, prompt.txt,
   .makefun/owner.json), push to Sidik9991/makefun-news-image-20261128,
   verify ls-remote == HEAD + GitHub About.
2. Bundle this session's transcripts (handed-off pattern, parent =
   main session e11e88c9, prompt-via = instruksi james 2026-11-27
   12:38 WIB strategi konsentrasi), run `makefun check` (must pass
   all), check quota (verified can_submit=true at 02:1x WIB),
   submit ONCE with the exact title above, verify server status.
3. Record submission id + claim code + stage here, ledger "entered",
   note in ~/memory/2026-11-29.md.
