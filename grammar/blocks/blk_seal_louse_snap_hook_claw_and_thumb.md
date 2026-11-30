---
id: blk_seal_louse_snap_hook_claw_and_thumb
name: Seal louse snap-hook claw and thumb
organism: 'Echinophthirius horridus (seal louse, Anoplura: Echinophthiriidae), tibiotarsus
  claw with its thumb-like counterpart'
structure: The tibia and tarsus are fused into one tibiotarsus complex ending in a
  single strongly curved claw whose inner face carries blade-like ridges over the
  distal half; a soft euplantula covers the proximal half of the claw. Opposite the
  claw is a thumb-like elongation of the tibiotarsus bearing four stiff blade-like
  sculptured setae, plus a tibial pad with sensory sensilla and elongated spiny setae.
function: Keeps an obligate blood-feeding parasite on seal fur through dives lasting
  20-35 min at 450-631 m depth with the host swimming at about 18 km/h, in salt water,
  at 0 to 28.6 C and around 5883.96 kPa (stated as 60 kg*cm-2) at 600 m; loss of contact
  in open water means death.
mechanism: 'Under pull the claw tip deflects away from the thumb and the hair snaps
  through into the closed ring, after which the four sclerotised setae act as a keeper
  that the tip must bend back over to let the hair out - a snap hook or carabiner,
  not a hook-and-loop catch. The blade-like inner ridges add one-way grip along the
  fibre, while the compliant euplantula and tibial pad press onto the thicker hairs
  to add friction, so a hard hook and a soft pad share one unit: very high pull-off
  with a defined release. Lice orient head-first toward the hair root so the water
  current runs head-to-abdomen and loads the hooks in the strong direction.'
bio_scale_mm:
- 0.3
- 0.8
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: throat_opening_mm
  min: 1.5
  max: 5
  unit: mm
  note: gap the fibre must pass to enter the hook; sized to terry loops and open-cell
    foam struts; proposed
- name: hook_inner_radius_mm
  min: 1.0
  max: 3.0
  unit: mm
  note: radius of the closed ring around one captured fibre bundle; proposed
- name: keeper_gap_mm
  min: 0.4
  max: 1.2
  unit: mm
  note: residual clearance between claw tip and thumb-like keeper when shut; source
    shows the claw closing fully with no hair inside
- name: keeper_setae_count
  min: 2
  max: 4
  unit: count
  note: 'source: four blade-like sculptured setae on the thumb-like counterpart'
- name: inner_ridge_pitch_mm
  min: 0.6
  max: 1.5
  unit: mm
  note: 'source: blade-like ridges on the inner side of the distal half; spacing not
    reported, proposed'
- name: claw_depth_mm
  min: 2
  max: 6
  unit: mm
  note: protrusion of the hook beyond the pad face; proposed
- name: pad_width_mm
  min: 1.5
  max: 4
  unit: mm
  note: 'euplantula / tibial pad analogue: soft strip behind the hook; proposed'
- name: pad_length_mm
  min: 20
  max: 45
  unit: mm
  note: proposed fingertip-pad brick; keeps the throat above the FDM feature floor
references:
- doi: 10.1038/s42003-023-05722-0
  arxiv: null
  title: Attachment performance of the ectoparasitic seal louse Echinophthirius horridus
  year: 2024
  resolved: true
- doi: 10.1002/jmor.21523
  arxiv: null
  title: 'Louse flies holding on mammals'' hair: Comparative functional morphology
    of specialized attachment devices of ectoparasites (Diptera: Hippoboscoidea)'
  year: 2022
  resolved: true
tags:
- capture
- lock
- adhere
- reach
confidence: 0.6
status: verified
restricted: false
notes: 'OVERLAP: pad_microspine again (hooks in a soft pad), and pad_plain/pad_core
  for the soft friction backing; this card''s distinct content is the snap-hook-plus-keeper
  topology (fibre is trapped in a closed ring and needs a deflectable keeper to escape)
  and the wet/high-drag duty case, which is the closest analogue to a cobot scrubbing
  a soapy surface. FDM EVIDENCE: none in any source; the paper states only that it
  ''offers inspirations for technical development of biologically-inspired underwater
  grippers'' - no printed or robotic build, so no material can be named. MEASURED
  VALUES reported: attachment safety factors (force / body weight) averaging 4500
  with peaks up to 18000 on seal fur, measured underwater by pulling lice off with
  a human hair tied to the abdomen against a Fort100 100 g force transducer on a stepper-driven
  linear stage; 21 individuals, three measurements daily over at least three consecutive
  days, mass on an ultramicrobalance readable to 0.00025 mg. Absolute forces in newtons
  are NOT in the fetched excerpt (it stops mid-results at 20k characters), and no
  peel/shear force on fabric exists in this hit set. Environmental numbers also from
  the source: hydrostatic pressure 5883.96 kPa at 600 m, host swimming speed 18 km/h,
  dive depth 450-631 m, dive duration 20-35 min, temperature range 0 to 28.6 C. Histology
  was embedded in epoxy resin with 1 um sections - a microscopy preparation, not a
  printed part, so it is not listed as print evidence. Material grading is by analogy:
  highly sclerotised (hard) hook vs blue-autofluorescent soft euplantula/pad (putative
  resilin), which maps to a hard PETG/PLA hook overmoulded or inserted in TPU, or
  a single-material TPU print with a thin throat. CLSM/SEM autofluorescence is only
  a qualitative stiffness proxy, as the authors state. Bio scale 0.3-0.8 mm is inferred
  for the claw (no dimension is given in the fetched text). No embedded instructions
  beyond the fetch header.'
provenance:
  query: louse fly claws hair attachment
  seed: h013
  source: openalex
  worker: h013
  batch: 4
---

# Seal louse snap-hook claw and thumb

Organism: Echinophthirius horridus (seal louse, Anoplura: Echinophthiriidae), tibiotarsus claw with its thumb-like counterpart.

Structure. The tibia and tarsus are fused into one tibiotarsus complex ending in a single strongly curved claw whose inner face carries blade-like ridges over the distal half; a soft euplantula covers the proximal half of the claw. Opposite the claw is a thumb-like elongation of the tibiotarsus bearing four stiff blade-like sculptured setae, plus a tibial pad with sensory sensilla and elongated spiny setae.

Function. Keeps an obligate blood-feeding parasite on seal fur through dives lasting 20-35 min at 450-631 m depth with the host swimming at about 18 km/h, in salt water, at 0 to 28.6 C and around 5883.96 kPa (stated as 60 kg*cm-2) at 600 m; loss of contact in open water means death.

Mechanism. Under pull the claw tip deflects away from the thumb and the hair snaps through into the closed ring, after which the four sclerotised setae act as a keeper that the tip must bend back over to let the hair out - a snap hook or carabiner, not a hook-and-loop catch. The blade-like inner ridges add one-way grip along the fibre, while the compliant euplantula and tibial pad press onto the thicker hairs to add friction, so a hard hook and a soft pad share one unit: very high pull-off with a defined release. Lice orient head-first toward the hair root so the water current runs head-to-abdomen and loads the hooks in the strong direction.

Scale: organism 0.3 to 0.8 mm; proposed brick 20 to 45 mm.

References:
- Attachment performance of the ectoparasitic seal louse Echinophthirius horridus (2024), doi:10.1038/s42003-023-05722-0
- Louse flies holding on mammals' hair: Comparative functional morphology of specialized attachment devices of ectoparasites (Diptera: Hippoboscoidea) (2022), doi:10.1002/jmor.21523

Notes. OVERLAP: pad_microspine again (hooks in a soft pad), and pad_plain/pad_core for the soft friction backing; this card's distinct content is the snap-hook-plus-keeper topology (fibre is trapped in a closed ring and needs a deflectable keeper to escape) and the wet/high-drag duty case, which is the closest analogue to a cobot scrubbing a soapy surface. FDM EVIDENCE: none in any source; the paper states only that it 'offers inspirations for technical development of biologically-inspired underwater grippers' - no printed or robotic build, so no material can be named. MEASURED VALUES reported: attachment safety factors (force / body weight) averaging 4500 with peaks up to 18000 on seal fur, measured underwater by pulling lice off with a human hair tied to the abdomen against a Fort100 100 g force transducer on a stepper-driven linear stage; 21 individuals, three measurements daily over at least three consecutive days, mass on an ultramicrobalance readable to 0.00025 mg. Absolute forces in newtons are NOT in the fetched excerpt (it stops mid-results at 20k characters), and no peel/shear force on fabric exists in this hit set. Environmental numbers also from the source: hydrostatic pressure 5883.96 kPa at 600 m, host swimming speed 18 km/h, dive depth 450-631 m, dive duration 20-35 min, temperature range 0 to 28.6 C. Histology was embedded in epoxy resin with 1 um sections - a microscopy preparation, not a printed part, so it is not listed as print evidence. Material grading is by analogy: highly sclerotised (hard) hook vs blue-autofluorescent soft euplantula/pad (putative resilin), which maps to a hard PETG/PLA hook overmoulded or inserted in TPU, or a single-material TPU print with a thin throat. CLSM/SEM autofluorescence is only a qualitative stiffness proxy, as the authors state. Bio scale 0.3-0.8 mm is inferred for the claw (no dimension is given in the fetched text). No embedded instructions beyond the fetch header.
