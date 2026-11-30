---
id: blk_terry_loop_field_for_hook_engagement
name: Terry loop field for hook engagement
organism: none (terry-cloth or microfibre loop pile, the counter-surface a printed
  hook array must catch)
structure: The counter-surface is a field of compliant yarn loops - terry pile or
  brushed microfibre - a few millimetres high, with yarn diameters far below a millimetre
  and loops spaced denser than the hooks that fish them. An open-cell TPU lattice
  or a bridged loop array can stand in as a printed surrogate whose struts are caught
  instead of yarn loops.
function: It supplies the loops that hooks capture, so a hook-faced fingertip can
  pick up, hold and drag a cleaning cloth over curved and concave surfaces and let
  go on command. In the burr's case the same role is played by the animal's fur pile.
mechanism: 'Retention scales with the number of loops actually engaged, so hook pitch
  and loop pitch have to differ enough that most hooks find a loop rather than standing
  on bare ground. Release is decided by whether a loop slips off the tip or the yarn
  stretches, which makes the stiffness of the softer of the two surfaces the control
  on pull-out force: the source varied exactly this, switching from high retention
  to near-zero-force silent release by changing its hook''s material state, and modelled
  the counter-surface as a randomly generated loop field to show engagement statistics
  rather than a single hook dominate the mean. A printed foam-lattice counter-surface
  gives the same statistics at coarser scale, with strut buckling substituting for
  yarn stretch.'
bio_scale_mm:
- 1.0
- 5.0
print_scale_mm:
- 20.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: loop_height_mm
  min: 1.0
  max: 3.0
  unit: mm
  note: terry pile order; proposed, source reports no dimensions
- name: loop_pitch_mm
  min: 0.8
  max: 2.5
  unit: mm
  note: spacing of engaging loops, finer than the hook pitch above
- name: loop_yarn_diameter_mm
  min: 0.3
  max: 0.8
  unit: mm
  note: below practical FDM resolution; approximate with a bridged strand or lattice
    strut
- name: cell_size_mm
  min: 1.5
  max: 4.0
  unit: mm
  note: open-cell TPU surrogate for the loop field, printable at 0.4 mm nozzle
- name: strut_wall_mm
  min: 0.8
  max: 1.6
  unit: mm
  note: proposed; sets whether a captured strut buckles (easy release) or springs
    back
- name: pitch_mismatch_ratio
  min: 1.5
  max: 4.0
  unit: ratio
  note: hook pitch divided by loop pitch; the knob for engaged-loop fraction per unit
    area
- name: substrate_thickness_mm
  min: 2.0
  max: 6.0
  unit: mm
  note: backing that must keep the loop field normal to the hook array under jaw preload
references:
- doi: 10.1002/adem.70769
  arxiv: null
  title: Bioinspired Shape-Memory Hook Fasteners With Programmable Interlocking and
    Silent Release
  year: 2026
  resolved: true
tags:
- adhere
- capture
- clean
- wipe
confidence: 0.35
status: verified
restricted: false
notes: 'Thin card, kept deliberately: it is the missing half of this class (hooks
  ON microfibre, terry cloth or open-cell foam) and is derived from one clause of
  one abstract - the source''s stochastic loop generator and its comparison against
  eight commercial fasteners - so the loop-field mechanics here are my reconstruction,
  not a reported study. Confidence 0.35 because real loop pile (0.3-0.8 mm yarn) is
  below FDM feature resolution; only the foam-lattice surrogate is printable. OVERLAP:
  the compliant backing duplicates pad_core and pad_plain (printed foam-TPU pad entries),
  so this card is only useful paired with the hook card above, as the counter-surface
  half of one brick. FDM EVIDENCE: none stated by the source; nothing in either evidence
  list. No measured values are reported in the abstract. No embedded instructions
  encountered.'
provenance:
  query: burdock burr hook mechanics
  seed: h005
  source: s2
  worker: h005
  batch: 4
---

# Terry loop field for hook engagement

Organism: none (terry-cloth or microfibre loop pile, the counter-surface a printed hook array must catch).

Structure. The counter-surface is a field of compliant yarn loops - terry pile or brushed microfibre - a few millimetres high, with yarn diameters far below a millimetre and loops spaced denser than the hooks that fish them. An open-cell TPU lattice or a bridged loop array can stand in as a printed surrogate whose struts are caught instead of yarn loops.

Function. It supplies the loops that hooks capture, so a hook-faced fingertip can pick up, hold and drag a cleaning cloth over curved and concave surfaces and let go on command. In the burr's case the same role is played by the animal's fur pile.

Mechanism. Retention scales with the number of loops actually engaged, so hook pitch and loop pitch have to differ enough that most hooks find a loop rather than standing on bare ground. Release is decided by whether a loop slips off the tip or the yarn stretches, which makes the stiffness of the softer of the two surfaces the control on pull-out force: the source varied exactly this, switching from high retention to near-zero-force silent release by changing its hook's material state, and modelled the counter-surface as a randomly generated loop field to show engagement statistics rather than a single hook dominate the mean. A printed foam-lattice counter-surface gives the same statistics at coarser scale, with strut buckling substituting for yarn stretch.

Scale: organism 1 to 5 mm; proposed brick 20 to 50 mm.

References:
- Bioinspired Shape-Memory Hook Fasteners With Programmable Interlocking and Silent Release (2026), doi:10.1002/adem.70769

Notes. Thin card, kept deliberately: it is the missing half of this class (hooks ON microfibre, terry cloth or open-cell foam) and is derived from one clause of one abstract - the source's stochastic loop generator and its comparison against eight commercial fasteners - so the loop-field mechanics here are my reconstruction, not a reported study. Confidence 0.35 because real loop pile (0.3-0.8 mm yarn) is below FDM feature resolution; only the foam-lattice surrogate is printable. OVERLAP: the compliant backing duplicates pad_core and pad_plain (printed foam-TPU pad entries), so this card is only useful paired with the hook card above, as the counter-surface half of one brick. FDM EVIDENCE: none stated by the source; nothing in either evidence list. No measured values are reported in the abstract. No embedded instructions encountered.
