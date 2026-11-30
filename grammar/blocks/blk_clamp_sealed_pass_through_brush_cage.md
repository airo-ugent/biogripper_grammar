---
id: blk_clamp_sealed_pass_through_brush_cage
name: Clamp-sealed pass-through brush cage
organism: None reported (a PETG bicycle-chain cleaner and an egg-washing chamber);
  arthropod pull-through groomers are my analogy, not claimed by these sources
structure: A two-part shell that clamps shut around a workpiece and carries brush
  faces on its inner walls, so the object is wiped on every side as it is driven through
  the enclosure. In one source a motor-driven cog pulls a bicycle chain backwards
  through such a cage; in the other a cylindrical brush rotates inside a closed cylinder
  whose internal spiral rail rolls eggs past it.
function: 'Strips grease, grit and attached soil off an object that a gripper cannot
  drag a brush across, while the shell contains the degreaser, rinse water and dislodged
  debris. For a cleaning gripper it converts wiping into an in-place operation: the
  tool is fixed to or around the work and the work moves through it.'
mechanism: 'Because the bristles are anchored in a rigid cage and only the interference
  between bristle tip and workpiece changes, the bristle deflection force is set once
  by the fit and stays repeatable - the stability the chain-cleaner report says hand-held
  brush versions lack. The wash chamber fixes that same interference geometrically:
  rail pitch equals nominal object length times a safety factor, 1.5 turns give one
  full pass, and clearance above and below the rail keeps the bristles off the wall.
  Load on the work is then limited only by bristle compliance, so the field must be
  soft enough to stay under the object''s failure load.'
bio_scale_mm:
- 45.0
- 127.0
print_scale_mm:
- 60.0
- 160.0
fdm_evidence:
- enclosing cage, frame clamps and every structural part except the motor and the
  11-tooth driving cog, printed in PETG (source states only '3D printed PETG', never
  names the process), Cherenson 2020
other_print_evidence: []
actuation:
- passive
- servo
- host_jaw
parameters:
- name: cage internal working dimension (object length or width x safety factor)
  min: 45.0
  max: 63.5
  unit: mm
  note: 'source''s ''safe'' dimensions: W_nom 45 mm across, L_nom 63.5 mm long; spiral
    pitch P = L_nom x S.f'
- name: rail turns inside the chamber
  min: 1.5
  max: 1.5
  unit: turns
  note: assumed 1.5 turns 'to give sufficient distance for the egg to be washed properly'
- name: chamber minimum internal diameter
  min: null
  max: null
  unit: mm
  note: D_smin = D_brush + (W_nom x S.f) and D_smax = T_s + D_smin; the source never
    fixes D_brush, so a template carries this as the free variable
- name: chamber wall / sheet thickness
  min: 0.5
  max: 0.5
  unit: mm
  note: plastic cylinder and spiral thickness as built; below FDM wall capability,
    a printed version needs >= 2 perimeters (about 1.6 mm) or a formed liner
- name: clearance above and below the rail
  min: null
  max: null
  unit: mm
  note: added so the brush cannot rub the cylinder wall; no number is given, yet it
    is the parameter that keeps the interference fit defined
- name: brush face length along the axis
  min: 100.0
  max: 127.0
  unit: mm
  note: 'conflict in the source: ''soft nylon brush of 10cm'' (abstract) vs L_brush
    = 2 x P (section 2.1.4, 127 mm at S.f = 1)'
- name: driving cog teeth on the pass-through haul
  min: 11.0
  max: 11.0
  unit: teeth
  note: 11-tooth bicycle cassette cog, the one non-printed drive part in the 2020
    tool; the cage itself was printed
- name: cycle time per object on the demonstrated geometry
  min: 2.99
  max: 2.99
  unit: s
  note: combined wash-and-grade time, 1200 objects/h, 93.3% combined accuracy and
    94% efficiency
references:
- doi: 10.7936/wm62-cw28
  arxiv: null
  title: Automatic Chain Cleaner
  year: 2020
  resolved: true
- doi: 10.67607/afc6sg26
  arxiv: null
  title: Development of an Egg-washing and Grading Machine
  year: 2026
  resolved: true
tags:
- clean
- brush
- wipe
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'No organism: entered in the library''s existing ''None reported'' style (cf.
  blk_counter_rotating_disc_and_annulus_brush, blk_compliant_cleaning_head_for_confined).
  Overlap: the closest bricks are blk_antennal_cleaner_pass_through_comb (:601), blk_antenna_cleaner_notch_spur_clamp
  (:596) and blk_self_cleaning_insect_tibial_comb_notch (:3734) - the same pull-a-compliant-member-through-a-closed-cutter
  idea, but every one of those is a biological comb and none carries printed evidence;
  blk_compliant_cleaning_head_for_confined (:5150) is the closest robot tool and is
  a bowl-cleaning head, not an enclosure that clamps around the work. What is new
  here is a gripper-carriable brush cage whose wipe force is set by the clamp-to-work
  interference rather than by the arm''s normal load, plus one real FDM datum (a whole
  cleaning-tool body printed in PETG). Scale choice: print_scale_mm 60-160 mm brackets
  a gripper-mounted half-cage while staying near the as-built tool scale (a chain
  enclosure and the 127 mm brush face); bio_scale_mm 45-127 mm is the source''s object-and-brush
  scale, not an organism size. Doubt 1: the source says only ''3D printed PETG'';
  I filed it under fdm_evidence because the batch class lists PETG as a filament material,
  but the process is not spelled out, so treat it as strong-but-inferred. Doubt 2:
  the fetched chain-cleaner text is the repository landing page (abstract plus citation
  block), so its clamp, brush and enclosure dimensions are unavailable - all geometry
  numbers on this card come from the egg machine. Date discrepancy: the hit record
  gives year 2022, the document''s own recommended citation and submission date give
  2020; I used 2020. A printed version should split the cage into two halves joined
  by a hook or snap seam (see pad_microspine and blk_hook_and_loop_cinch_strap_joint)
  and use replaceable bristle inserts, since overhanging TPU bristles are not what
  the source printed.'
provenance:
  query: dish brush bristle deflection force
  seed: p030
  source: openalex
  worker: p030
  batch: 3
---

# Clamp-sealed pass-through brush cage

Organism: None reported (a PETG bicycle-chain cleaner and an egg-washing chamber); arthropod pull-through groomers are my analogy, not claimed by these sources.

Structure. A two-part shell that clamps shut around a workpiece and carries brush faces on its inner walls, so the object is wiped on every side as it is driven through the enclosure. In one source a motor-driven cog pulls a bicycle chain backwards through such a cage; in the other a cylindrical brush rotates inside a closed cylinder whose internal spiral rail rolls eggs past it.

Function. Strips grease, grit and attached soil off an object that a gripper cannot drag a brush across, while the shell contains the degreaser, rinse water and dislodged debris. For a cleaning gripper it converts wiping into an in-place operation: the tool is fixed to or around the work and the work moves through it.

Mechanism. Because the bristles are anchored in a rigid cage and only the interference between bristle tip and workpiece changes, the bristle deflection force is set once by the fit and stays repeatable - the stability the chain-cleaner report says hand-held brush versions lack. The wash chamber fixes that same interference geometrically: rail pitch equals nominal object length times a safety factor, 1.5 turns give one full pass, and clearance above and below the rail keeps the bristles off the wall. Load on the work is then limited only by bristle compliance, so the field must be soft enough to stay under the object's failure load.

Scale: organism 45 to 127 mm; proposed brick 60 to 160 mm.

FDM evidence:
- enclosing cage, frame clamps and every structural part except the motor and the 11-tooth driving cog, printed in PETG (source states only '3D printed PETG', never names the process), Cherenson 2020

References:
- Automatic Chain Cleaner (2020), doi:10.7936/wm62-cw28
- Development of an Egg-washing and Grading Machine (2026), doi:10.67607/afc6sg26

Notes. No organism: entered in the library's existing 'None reported' style (cf. blk_counter_rotating_disc_and_annulus_brush, blk_compliant_cleaning_head_for_confined). Overlap: the closest bricks are blk_antennal_cleaner_pass_through_comb (:601), blk_antenna_cleaner_notch_spur_clamp (:596) and blk_self_cleaning_insect_tibial_comb_notch (:3734) - the same pull-a-compliant-member-through-a-closed-cutter idea, but every one of those is a biological comb and none carries printed evidence; blk_compliant_cleaning_head_for_confined (:5150) is the closest robot tool and is a bowl-cleaning head, not an enclosure that clamps around the work. What is new here is a gripper-carriable brush cage whose wipe force is set by the clamp-to-work interference rather than by the arm's normal load, plus one real FDM datum (a whole cleaning-tool body printed in PETG). Scale choice: print_scale_mm 60-160 mm brackets a gripper-mounted half-cage while staying near the as-built tool scale (a chain enclosure and the 127 mm brush face); bio_scale_mm 45-127 mm is the source's object-and-brush scale, not an organism size. Doubt 1: the source says only '3D printed PETG'; I filed it under fdm_evidence because the batch class lists PETG as a filament material, but the process is not spelled out, so treat it as strong-but-inferred. Doubt 2: the fetched chain-cleaner text is the repository landing page (abstract plus citation block), so its clamp, brush and enclosure dimensions are unavailable - all geometry numbers on this card come from the egg machine. Date discrepancy: the hit record gives year 2022, the document's own recommended citation and submission date give 2020; I used 2020. A printed version should split the cage into two halves joined by a hook or snap seam (see pad_microspine and blk_hook_and_loop_cinch_strap_joint) and use replaceable bristle inserts, since overhanging TPU bristles are not what the source printed.
