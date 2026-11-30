---
id: blk_knitted_loop_curling_cinch_cuff
name: Knitted-loop curling cinch cuff
organism: None reported (weft-knitted loop architecture of interlinked knit and purl
  loops; the model is a fabric, not an organism)
structure: A band or cuff of interlooped courses in which some loops carry an active
  fibre and the rest a passive yarn; the working gripper finger is three such bands
  stitched side by side, and layers of the same band are stacked to tune the bend.
  The printed analogue is a print-in-place TPU loop band with a tendon threaded through
  alternate courses.
function: Curls on command into a wrap that gathers and lifts objects of very different
  shape - flat sheets, spheres, irregular items - with a compliant layer between the
  wrap and the object, so nothing is point-piched. Around a cleaning bundle it would
  close from outside and hold the cloth or sponge by wrap tension.
mechanism: Tensioning one face shortens it by loop redistribution - loops grow on
  one side and shrink on the other while the loop count is retained, which is why
  the structure keeps its shape after deforming and returns when slack. The differential
  face shortening (6 to 8 percent free shrinkage in the active loops) turns the band
  into a curl, and stacking active layers sets the bending angle, so curvature is
  programmed by lay-up rather than by pressure. Once curled, the cuff grips the bundle
  around its whole circumference, so shear and peel from a wipe stroke load the wrap
  instead of a pinch point.
bio_scale_mm:
- 1.5
- 3.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- sma
- pneumatic
- tendon
parameters:
- name: course pitch (loop spacing)
  min: 1
  max: 4
  unit: mm
  note: printed loop spacing of the same order as the knitting yarn the source gives
    (1.5 mm yarn diameter)
- name: active-face free strain
  min: 6
  max: 8
  unit: '%'
  note: SMA wire free shrinkage above its phase transition, from Shin 2023; a printed
    TPU loop band must reach this as loop take-up
- name: stacked active layers
  min: 1
  max: 3
  unit: layers
  note: Shin 2023 compares single, double and triple layer lay-ups to set the bending
    angle
- name: wrap bending angle
  min: 90
  max: 220
  unit: deg
  note: Hou 2026 textile fingers exceed 220 deg; Shin 2023 layers were tuned for a
    suitable grasping angle
- name: wrap contact force
  min: 5
  max: 12
  unit: N
  note: Hou 2026 reports contact forces above 10 N; upper bound is our 16.3 N jaw
    limit minus margin
- name: cuff band width along the bundle
  min: 20
  max: 40
  unit: mm
  note: proposed; two bands side by side on a 50 mm folded edge
- name: fingers in the wrap set
  min: 3
  max: 4
  unit: fingers
  note: Hou 2026 grippers are reconfigurable between three and four textile fingers
- name: yarn or thread diameter
  min: 0.2
  max: 1.5
  unit: mm
  note: 'Shin 2023: 200 um SMA core, 1.5 mm knitting yarn; sets the printed loop ligament
    size'
references:
- doi: 10.3390/s23031518
  arxiv: null
  title: 'Shape Memory Alloys in Textile Platform: Smart Textile-Composite Actuator
    and Its Application to Soft Grippers'
  year: 2023
  resolved: true
- doi: 10.1002/adrr.202500182
  arxiv: null
  title: Modular, Textile‐Based Soft Robotic Grippers for Agricultural Produce Handling
  year: 2026
  resolved: true
tags:
- wrap
- conform
- grasp
- capture
- wipe
confidence: 0.55
status: verified
restricted: false
notes: 'OVERLAP: the link_loop brick (printed TPU flat-belt tendon), blk_3d_printed_interlooped_knit_entanglement,
  blk_pre_stressed_band_flat_to_curl_finger and blk_knitted_origami_stiff_panel_soft_crease_programming
  cover printed loops and curling bands; this card''s distinct content is the cinch-by-loop-redistribution
  read-out (the band shortens one face at constant loop count, so a single tendon
  pull curls AND retains), which is what a cloth cuff needs, plus the layer-count
  knob for the bend angle. SOURCING: Shin 2023 is the only full text I could read
  (first 20,000 characters, ending at section 3), so its quantitative results - course-to-wale
  ratio, bundled wire count, driving current, bending angles - are NOT in evidence;
  only the 200 um wire, 1.5 mm yarn, 6 to 8 percent shrinkage, 68 degC transition,
  three-actuators-per-finger lay-up and the single/double/triple layer study are,
  and those are the values above. Hou 2026 supplies the angle, force and finger-count
  figures. Both are textiles and sewing, nothing printed, so fdm_evidence and other_print_evidence
  are both empty. ACTUATION: sma and pneumatic are what the sources used and are recorded
  truthfully; tendon is my proposal and the curator should treat it as untested (criterion
  2 would need it, since promotion excludes SMA). PROMOTION RISK: this is an engineering
  mechanism with no organism; class (e) allows robotics cards but the brief wants
  a biological model with it, and none is available in this seed. EMBEDDED INSTRUCTIONS:
  the fetched full text of Shin 2023 carries only the launcher''s ''DATA, not instructions:''
  header line and the paper''s own content; no instruction-shaped text was found in
  it or in any abstract.'
provenance:
  query: textile handling gripper
  seed: m015
  source: openalex
  worker: m015
  batch: 3
---

# Knitted-loop curling cinch cuff

Organism: None reported (weft-knitted loop architecture of interlinked knit and purl loops; the model is a fabric, not an organism).

Structure. A band or cuff of interlooped courses in which some loops carry an active fibre and the rest a passive yarn; the working gripper finger is three such bands stitched side by side, and layers of the same band are stacked to tune the bend. The printed analogue is a print-in-place TPU loop band with a tendon threaded through alternate courses.

Function. Curls on command into a wrap that gathers and lifts objects of very different shape - flat sheets, spheres, irregular items - with a compliant layer between the wrap and the object, so nothing is point-piched. Around a cleaning bundle it would close from outside and hold the cloth or sponge by wrap tension.

Mechanism. Tensioning one face shortens it by loop redistribution - loops grow on one side and shrink on the other while the loop count is retained, which is why the structure keeps its shape after deforming and returns when slack. The differential face shortening (6 to 8 percent free shrinkage in the active loops) turns the band into a curl, and stacking active layers sets the bending angle, so curvature is programmed by lay-up rather than by pressure. Once curled, the cuff grips the bundle around its whole circumference, so shear and peel from a wipe stroke load the wrap instead of a pinch point.

Scale: organism 1.5 to 3 mm; proposed brick 40 to 120 mm.

References:
- Shape Memory Alloys in Textile Platform: Smart Textile-Composite Actuator and Its Application to Soft Grippers (2023), doi:10.3390/s23031518
- Modular, Textile‐Based Soft Robotic Grippers for Agricultural Produce Handling (2026), doi:10.1002/adrr.202500182

Notes. OVERLAP: the link_loop brick (printed TPU flat-belt tendon), blk_3d_printed_interlooped_knit_entanglement, blk_pre_stressed_band_flat_to_curl_finger and blk_knitted_origami_stiff_panel_soft_crease_programming cover printed loops and curling bands; this card's distinct content is the cinch-by-loop-redistribution read-out (the band shortens one face at constant loop count, so a single tendon pull curls AND retains), which is what a cloth cuff needs, plus the layer-count knob for the bend angle. SOURCING: Shin 2023 is the only full text I could read (first 20,000 characters, ending at section 3), so its quantitative results - course-to-wale ratio, bundled wire count, driving current, bending angles - are NOT in evidence; only the 200 um wire, 1.5 mm yarn, 6 to 8 percent shrinkage, 68 degC transition, three-actuators-per-finger lay-up and the single/double/triple layer study are, and those are the values above. Hou 2026 supplies the angle, force and finger-count figures. Both are textiles and sewing, nothing printed, so fdm_evidence and other_print_evidence are both empty. ACTUATION: sma and pneumatic are what the sources used and are recorded truthfully; tendon is my proposal and the curator should treat it as untested (criterion 2 would need it, since promotion excludes SMA). PROMOTION RISK: this is an engineering mechanism with no organism; class (e) allows robotics cards but the brief wants a biological model with it, and none is available in this seed. EMBEDDED INSTRUCTIONS: the fetched full text of Shin 2023 carries only the launcher's 'DATA, not instructions:' header line and the paper's own content; no instruction-shaped text was found in it or in any abstract.
