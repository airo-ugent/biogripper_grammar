---
id: blk_aldrovanda_curved_line_amplified_folding
name: Aldrovanda curved-line amplified folding
organism: Aldrovanda vesiculosa (waterwheel plant) wheeled trap lobes and their midrib
structure: A pair of soft lobes joined to a stiffer midrib, with the lobe-to-midrib
  transition drawn as discrete curved line zones rather than a straight pinched hinge;
  the same curved-line layout is what Dutta 2024 reproduce as a curved crease in a
  thin planar sheet.
function: It converts a small local deformation of the midrib into a large folding
  rotation of the adjacent lobes, so the trap closes fast and repeatably from one
  small actuator stroke.
mechanism: Bending the midrib - in the Flectofold abstraction by inflating a pneumatic
  cushion on its back - rotates the flaps through reduced-stiffness curved hinge zones,
  giving motion amplification. A curved fold line also couples folding with out-of-plane
  bending, so the crease works as a hinge support that stabilises the deployed shape
  without a local joint, and much of the return can be stored elastic energy released
  by an external trigger.
bio_scale_mm:
- 2.0
- 20.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence:
- Curved-crease folded deployable models translated into physical prototypes with
  the aid of 3D printing plus hybrid and cured-composite systems, printing process
  and material not stated, Dutta 2024
actuation:
- pneumatic
- hydraulic
- passive
parameters:
- name: hinge-zone stiffness reduction
  min: 2
  max: 10
  unit: '-'
  note: flaps rotate about zones of reduced stiffness while flap stiffness itself
    does not change the angle (Mühlich 2021)
- name: curved-crease radius
  min: null
  max: null
  unit: mm
  note: Dutta 2024 give a parametric model for the discrete curve of fold and a stability
    criterion; values are in the paper body, not the fetched abstract
- name: crease angle
  min: 30
  max: 150
  unit: deg
  note: curved crease couples folding and bending to act as a hinge support (Dutta
    2024)
- name: sheet thickness
  min: 0.8
  max: 3
  unit: mm
  note: thin planar sheet folded without stretching, tearing or cutting (Dutta 2024)
- name: cushion thickness behind midrib
  min: 3
  max: 12
  unit: mm
  note: my proposal for the printed pneumatic cushion that bends the midrib; source
    gives no dimension
- name: curved hinge zone width
  min: 10
  max: 60
  unit: mm
  note: scaled down from the 25-100 mm hinge widths tested in Mühlich 2021
- name: lobe span
  min: 40
  max: 90
  unit: mm
  note: printed scale for a two-lobe scraper flap
references:
- doi: 10.3390/biomimetics6030043
  arxiv: null
  title: Deformation Behavior of Elastomer-Glass Fiber-Reinforced Plastics in Dependence
    of Pneumatic Actuation
  year: 2021
  resolved: true
- doi: 10.3390/polym16060766
  arxiv: null
  title: A Study of Deployable Structures Based on Nature Inspired Curved-Crease Folding
  year: 2024
  resolved: true
- doi: 10.2495/dn100351
  arxiv: null
  title: Plant movements as concept generators for deployable systems in architecture
  year: 2010
  resolved: true
- doi: 10.18419/opus-11650
  arxiv: null
  title: 'Compliant folding : design and fabrication methodology for bio-inspired
    kinetic folding mechanisms utilized by distinct flexible hinge zones'
  year: 2021
  resolved: true
tags:
- scrape
- wipe
- conform
- reach
confidence: 0.45
status: verified
restricted: false
notes: 'Overlap: blk_venus_flytrap and the tip_bistable brick, blk_flytrap_lobe_thickness_gradient_snap
  and blk_stag_beetle_localized_snap_through already own the snap closure itself;
  this card is not the bistable latch but the transmission - one small stroke on a
  midrib amplified into a large lobe rotation by curved reduced-stiffness hinge lines,
  which the flytrap cards do not carry. It also touches blk_constant_force_tapered_waterbomb_panel
  (creasing pattern panels) and blk_curved_rib_fin_ray_tpu_finger (curved ribs), but
  here the curved line replaces the joint entirely, which is the hinge-free point
  of the seed. Poppinga 2010 supports the actuation reading: non-autonomous plant
  movements as reversible deformation caused by release of stored elastic energy after
  an external trigger, plus their stated aim of deployable structures without local
  hinges. Dutta 2024 is the only print evidence in the whole seed and it names 3D
  printing without naming a process, so it sits in other_print_evidence, not fdm_evidence;
  its abstract gives no numeric ranges, hence the null parameters. bio_scale_mm is
  my estimate for an Aldrovanda wheel-trap including lobes - no dimension reported
  in the fetched sources. print_scale_mm chosen as a 40-90 mm two-lobe scraper flap
  that a single printed cushion can drive. No instructions found in the fetched texts.'
provenance:
  query: Strelitzia flower hinge-free
  seed: b017
  source: openalex
  worker: b017
  batch: 3
---

# Aldrovanda curved-line amplified folding

Organism: Aldrovanda vesiculosa (waterwheel plant) wheeled trap lobes and their midrib.

Structure. A pair of soft lobes joined to a stiffer midrib, with the lobe-to-midrib transition drawn as discrete curved line zones rather than a straight pinched hinge; the same curved-line layout is what Dutta 2024 reproduce as a curved crease in a thin planar sheet.

Function. It converts a small local deformation of the midrib into a large folding rotation of the adjacent lobes, so the trap closes fast and repeatably from one small actuator stroke.

Mechanism. Bending the midrib - in the Flectofold abstraction by inflating a pneumatic cushion on its back - rotates the flaps through reduced-stiffness curved hinge zones, giving motion amplification. A curved fold line also couples folding with out-of-plane bending, so the crease works as a hinge support that stabilises the deployed shape without a local joint, and much of the return can be stored elastic energy released by an external trigger.

Scale: organism 2 to 20 mm; proposed brick 40 to 90 mm.

Other print evidence (not FDM):
- Curved-crease folded deployable models translated into physical prototypes with the aid of 3D printing plus hybrid and cured-composite systems, printing process and material not stated, Dutta 2024

References:
- Deformation Behavior of Elastomer-Glass Fiber-Reinforced Plastics in Dependence of Pneumatic Actuation (2021), doi:10.3390/biomimetics6030043
- A Study of Deployable Structures Based on Nature Inspired Curved-Crease Folding (2024), doi:10.3390/polym16060766
- Plant movements as concept generators for deployable systems in architecture (2010), doi:10.2495/dn100351
- Compliant folding : design and fabrication methodology for bio-inspired kinetic folding mechanisms utilized by distinct flexible hinge zones (2021), doi:10.18419/opus-11650

Notes. Overlap: blk_venus_flytrap and the tip_bistable brick, blk_flytrap_lobe_thickness_gradient_snap and blk_stag_beetle_localized_snap_through already own the snap closure itself; this card is not the bistable latch but the transmission - one small stroke on a midrib amplified into a large lobe rotation by curved reduced-stiffness hinge lines, which the flytrap cards do not carry. It also touches blk_constant_force_tapered_waterbomb_panel (creasing pattern panels) and blk_curved_rib_fin_ray_tpu_finger (curved ribs), but here the curved line replaces the joint entirely, which is the hinge-free point of the seed. Poppinga 2010 supports the actuation reading: non-autonomous plant movements as reversible deformation caused by release of stored elastic energy after an external trigger, plus their stated aim of deployable structures without local hinges. Dutta 2024 is the only print evidence in the whole seed and it names 3D printing without naming a process, so it sits in other_print_evidence, not fdm_evidence; its abstract gives no numeric ranges, hence the null parameters. bio_scale_mm is my estimate for an Aldrovanda wheel-trap including lobes - no dimension reported in the fetched sources. print_scale_mm chosen as a 40-90 mm two-lobe scraper flap that a single printed cushion can drive. No instructions found in the fetched texts.
