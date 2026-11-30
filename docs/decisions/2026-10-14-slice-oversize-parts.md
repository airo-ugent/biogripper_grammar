# 2026-10-14: Parts the slicer cannot place (Task 20 blind smoke)

Written by an Opus dispatch of the orchestrator. Status: implemented on its branch; no brick
template changed.

## Cause

The blind sample `biogripper.grammar.sampler.sample_blind(10, 1001, reg)` gave 4 of 10 designs
whose `biogripper slice` failed with Bambu Studio code -50 ("One of the plate is empty or has no
object fully inside it"). The parts were the return strips, but not because they were thin
(2.0 mm minimum, 3.4 mm at the lugs, lying flat). They were too long. `ReturnStripCAD` takes the
finger's chain length as `length_mm`, and a chain of eleven 90.7 mm fin rays gives a 997.6 mm
strip (design `2ea185969dba`, PLA). Strips of 803.6 mm (`029d8e5813e6`) and 480.5 mm
(`22f24504abfb`) were also refused. Strips of 334.7 and 354.9 mm sliced alone: the slicer lays
them on the diagonal of the 325 x 320 mm right-nozzle area. In the combined plate STL the same
strip sat in a row with other parts, so the whole object fitted nowhere and the plate failed too
(`05dc1210b01e`, TPU plate).

The design validator checks each segment against the build volume (validator 4), but not the
return strip, whose length is the sum of the chain.

## Changes

- `critics/dfm.py`: `print_fit_problem`. A part as oriented for printing must fit its
  nozzle's area at some turn about Z (the diagonal counts), be no taller than the nozzle's
  z_max, and be at least two layers high. Area and layer height come from
  `hardware/print-profiles/materials.yaml` (`machine.nozzle_area_mm`, the process override or
  the process name). The DfM critic fails a part that breaks this rule and gives the reason.
- `compiler/slice/slice_sh.py`: such parts are not sent to the slicer. Every part now has a
  `per_part` row with `status`, and a failed row carries `reason` (the slicer's `slice:` line or
  the fit reason). A failed part does not stop the others and stays off the plates. A part
  wider or deeper than the 300 x 300 mm row area gets a plate of its own.
- Regression: `tests/fixtures/blind_long_return_strip.json` (design `2ea185969dba`,
  unrestricted) and `tests/slice/test_print_fit.py`.

## Open

Should the validator (in `biogripper/grammar/`, outside this dispatch) bound the return strip by
the build volume, so the samplers stop drawing these designs? Or should the template split a
long strip? Either is a decision for the orchestrator and the cad-engineer.
