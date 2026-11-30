# 2026-10-23: registrar pass on the pre-registration draft after the silence decisions

Experiment-registrar (Opus), dispatched by the orchestrator on 2026-10-23 after
`docs/decisions/2026-10-23-prereg-decisions-by-silence.md` and the bench v6 pass
(`-b2-rebin.md`, `-b3-probe.md`, `-wrist-archive-drive.md`, `-bench-v6-tips.md`). One file
changed: `experiments/prereg/prereg-v1-draft.md`. No decided value changed; no Qwen, no Slack.

## What moved where

| Item | Where it now stands in the draft |
|---|---|
| 1 to 21, 26 | Section 16 marked "[decided 2026-10-23, silence rule]", original text kept |
| 27 (new) | Section 16: coupon material of pad_plain, pad_scales, pad_pocket; put to Francis 2026-10-23, silence on 2026-10-30 |
| 1 pad model | Sections 2, 13, 14 decided; section 7 item 7 carries the registrar proposal on selection and H3 |
| 2, 3, 12 to 16 real block | Sections 2, 8, 10, 13, 14 decided |
| 4 b3 probe | Section 4: decided defaults, sentinel form recorded (flag `b3_lost`, 0.05 N/mm in bin 0); section 14 sentinel row |
| 5 budgets | Sections 1, 6, 13, 14 decided; the agent-arm replacement found implemented (see below) |
| 6, 7, 8 hypotheses | Section 1 and 9 decided; the readings the decided texts leave open listed in section 15 |
| 9 denominator | Sections 1, 5, 9, 10, 14: 150 always, reachable count 125 beside it |
| 10 library seed | Sections 6, 13, 14: 7001 |
| 11 trial order | Sections 8, 14: interleaved, grouped by pair; generator owed |
| 17 to 20 | Sections 13, 14 (85A TPU and scraper-tip rows added; spool bay decided via 20) |
| 21 tips bench | Section 5: bench.yaml version 6 with the re-run numbers; sections 13, 14 |
| 26 b2 edges | Already carried by the sim-engineer in sections 5 and 14; checked |

## Registrar proposals for Francis's signature (not decisions)

- Section 7 item 7: the block ranking selects the shortlist and enters H3; the sheet run is
  reported beside it and used for the videos. Alternative stated: the sheet ranks and enters H3.
- Section 4: split `CALIB_PLACE` into a g* setting and a probe setting, both "deep_gap" as
  decided. Alternative stated: g* on the T20 placement, where the trials grasp.
- Section 5 finding 4: denominator 150 as decided, reachable count 125 (b1 class 3 is never
  valid) reported beside it; 75 if the wrist leaves.
- Section 15: the agent-arm replacement is implemented; owed is the signature on its order and
  on rounds that end short.

## Contradictions found in the record

- Item 5: the silence entry says the agent arm's replacement "is still to be implemented"; it
  was implemented on 2026-10-20 (commit e11a84a, `docs/decisions/2026-10-20-prereg-code-alignment.md`
  section 1). The draft's sections 1, 6, 13 and 15 carried the same stale finding, and section 13
  also called the probe wiring, `protocol_settings()` and `experiments/README.md` open when the
  same commit had resolved them.
- Library-run seed: decided 7001; `.claude/agents/experiment-registrar.md` line 24 and the
  registrar's dispatch text read 6001, the per-brick QD seed.
- Item 3: S2 lanes clipped inside the rim are decided, but `tasks.CLIP_LANES_TO_RIM` defaults to
  False.
- Item 20: the coupler is decided for G1, but `rules.derive` draws one spool per finger and no
  coupler; drawing it changes the blind stream and so the b2 edges.
- Item 4 and the trials: g* is now set with the cylinder in the fingertip gap, while the
  brush-pass and pick-and-place trials grasp under rule 5.
- Item 18: the draft's own reading ("silence leaves the profiles as they are") contradicts the
  decided "yes, after a coupon"; the silence entry rules for the brackets and the section 16
  header says so; the item text is kept as the record of the question.
