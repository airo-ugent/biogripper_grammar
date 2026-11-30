# 2026-10-19: `taper` stays a rule in the compiler, not a part

Brick: `taper` (`grammar/bricks/taper.yaml`). Decided by the cad-engineer (Opus) on the
orchestrator's dispatch of 2026-10-19 22:25 (templates before the G1 freeze); open to change by
Francis. No geometry and no parameter range changed.

## Finding

`taper` had `cad: null` and status `available`, so `tests/cad/test_templates.py` excluded it by
name and the figure scripts (`scripts/taxonomy.py`, `scripts/infographic.py`,
`scripts/circular_viz.py`) drew it as "promoted, template pending". It never was a part: its
cards (`blk_log_spiral`, `blk_constant_absolute_width_distal_chain`) describe how a chain's
section shrinks along its length, and since 2026-10-14 that is one function the compiler, the
validator and the MJCF builder share, `biogripper.grammar.effective:segment_params` (segment j's
section keys are the YAML default times `ratio ** j` unless the segment sets them;
`docs/decisions/2026-10-14-task-12-templates.md` section 3 and its follow-up).

## Options weighed

- **A rule in the compiler (chosen).** The taper acts on every segment family through
  `SECTION_KEYS`; a part would duplicate what the segments already build. It also keeps the part
  budget (60) and the assembly free of a part that holds nothing.
- **A small part** (for example a tapered spacer between segments), rejected: no card describes
  one, it would change every chain's length and pin spacing, and the taper would still have to
  scale the segments themselves.

## What changed

- `BrickSpec` (`biogripper/grammar/bricks.py`) gets an optional `rule:` field (`module:function`)
  and `is_rule(spec)`: a brick with `rule:` and no `cad:` is a rule, never a missing template.
- `grammar/bricks/taper.yaml`: `rule: biogripper.grammar.effective:segment_params`, `cad: null`
  kept, status `available` kept, dated comment.
- `scripts/taxonomy.py` and `scripts/infographic.py` label it "compiler rule, no part" (blue);
  `scripts/circular_viz.py` counts a rule brick as built.
- Tests: `tests/grammar/test_bricks.py::test_taper_is_a_rule_not_a_missing_template` (only
  `taper` is a rule, the function exists, no brick has both); `tests/cad/test_templates.py::
  test_template_list_covers_the_library` separates rules from stubs instead of naming taper.

Nothing to compile, slice or run through DfM: the rule is exercised by every compile of a
tapered design (`tests/cad/test_assemble.py`) and by the MJCF tests.

## Open points

- `taper.kind` (`sequence`, `log_spiral`) is drawn by the samplers (`rules.py` sets
  `log_spiral` whenever `ratio < 1`) but `segment_params` reads only `ratio`: both kinds give
  the same geometric sequence `ratio ** j`. Either the `log_spiral` kind gets its own law (the
  section following the spiral's arc length rather than the segment index) or the enum goes; a
  parameter change with its own entry, before `prereg-v1`.
- The pitch is not tapered (each segment's own `pitch_mm`); the batch-2 card
  `blk_constant_absolute_width_distal_chain` argues for `ratio` near 1 on load-bearing tips,
  which the range already allows.
- Not counted by `rolling_contact`'s cam diameter (its height): see
  `docs/decisions/2026-10-19-rolling_contact-template.md`.
