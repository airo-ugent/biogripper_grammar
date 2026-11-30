---
id: blk_galium_aparine_leaf_hook_ratchet
name: Galium aparine leaf-hook ratchet
organism: Galium aparine (cleavers, goosegrass, Rubiaceae), hooked trichomes on the
  abaxial and adaxial leaf surfaces, midrib and leaf margins
structure: All above-ground parts carry recurved epidermal hooks that rise from a
  circular cellular footing and have a hollow cone base. On the leaf underside they
  sit only in rails (midrib and margins), curve towards the leaf base and are lignified
  throughout with a large footing; on the upper face they are spread evenly over the
  lamina, curve towards the leaf tip, are smaller at the base and lignified mainly
  at the apex.
function: The leaves act as the attachment organs of a leaning climber that has no
  tendril, twining stem or adhesive root, letting the shoot lie on top of neighbouring
  foliage and so keep the light it needs for photosynthesis. The same leaf grips from
  above and glides off from below, so attachment and light-hunting come from one surface.
mechanism: 'Dragging the underside across a looped or asperity-rich surface catches
  the pile in the base-facing hooks; dragging the other way makes each hook ride over
  its own tip and release, which is the ratchet. Pull-off of single hooks (12 um Kevlar
  loop, 200 um/s) was always larger for abaxial than adaxial hooks at every angle:
  abaxial maximum at 45 deg against the hook curvature, adaxial maximum when pulled
  vertically, minimum for both at 45 deg with the curvature, and a loop pulled at
  90 deg along the hook slipped off without interlocking. Directional sliding friction
  of leaves over hook-and-loop pile, moulded foam and P60/P100 papers (3.1 mm/s) showed
  the same asymmetry, while cell turgor and the anisotropy of leaf flexural stiffness
  gave no difference - the diode is pure hook geometry, with no active normal force.'
bio_scale_mm:
- 0.4
- 7.6
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence:
- Directional microhook array and patterned microhook tape reproducing the Galium
  aparine ratchet, 3D direct laser lithography (photopolymer, material not named),
  Fiorello 2020
actuation:
- passive
- host_jaw
parameters:
- name: hook_pitch_mm
  min: 0.4
  max: 0.9
  unit: mm
  note: 'Derived from reported densities: 1.2-2.2 mm-2 adaxial field, 1.2-2.3 mm-1
    along the abaxial rail. Below FDM resolution; print 3-6 mm.'
- name: hook_rake_deg
  min: 45
  max: 90
  unit: deg
  note: Grip peaks at 45 deg loaded against the curvature; a load at 90 deg with the
    curvature slips off the tip - set the printed hook so the working pull is at 40-50
    deg against the rake.
- name: rail_count
  min: 2
  max: 4
  unit: count
  note: Gripping hooks are confined to midrib plus two margins, i.e. longitudinal
    rails, not a full field; Galium stems are 4-angled to 4-winged with small spines
    on them, so a square printed finger blank with hooks on the four ridges copies
    the plant.
- name: glide_face_hook_fraction
  min: 0.0
  max: 1.0
  unit: fraction
  note: The opposite face keeps sparse, tip-facing, apex-lignified hooks that shed
    loops; a brick may carry gripping rails on one face and a near-smooth glide face
    opposite.
- name: counterface_asperity
  min: null
  max: null
  unit: null
  note: Engagement was measured against hook-and-loop pile (VELCRO Vel-Loop), moulded
    polymer foam, Spurr-resin replicas of that foam, and P60/P100 polishing papers
    - terry cloth, open-cell foam and printed lattice are the brick equivalents.
- name: pull_velocity_mm_s
  min: 0.2
  max: 3.1
  unit: mm/s
  note: 'Characterisation speeds: 0.2 mm/s single-hook pull-off, 3.1 mm/s sliding
    friction. Friction peaks were taken as the mean of the 10 largest peaks per run.'
- name: loop_fibre_diameter_mm
  min: 0.012
  max: 0.012
  unit: mm
  note: Test loop was 12 um Kevlar; real terry/loop pile is 10-100x thicker, so printed
    hook openings must be far larger than the natural ones.
references:
- doi: 10.1098/rspb.2010.2038
  arxiv: null
  title: 'Always on the bright side: the climbing mechanism of Galium aparine'
  year: 2010
  resolved: true
- doi: 10.1002/adfm.202003380
  arxiv: null
  title: Climbing Plant-Inspired Micropatterned Devices for Reversible Attachment
  year: 2020
  resolved: true
- doi: 10.1093/aob/mci038
  arxiv: null
  title: Mechanical Adaptations of Cleavers (Galium aparine)
  year: 2004
  resolved: true
- doi: 10.18173/2354-1059.2025-0031
  arxiv: null
  title: A NEWLY RECORDED SPECIES Galium asperifolium (RUBIACEAE) FOR THE FLORA OF
    VIETNAM
  year: 2025
  resolved: true
tags:
- adhere
- lock
- capture
- wipe
confidence: 0.7
status: verified
restricted: false
notes: 'MEASURED VALUES from Bauer 2010 (full text, first 20k chars): adaxial hook
  density 1.2-2.2 mm-2, abaxial 1.2-2.3 mm-1, both densities falling slightly with
  leaf size (r2 = 0.23 adaxial, 0.35 abaxial); single-hook pull-off at 200 um/s on
  a 12 um Kevlar loop, 100 hooks per surface (50 for one angle); abaxial > adaxial
  force at all angles; abaxial max at 45 deg against hook orientation, adaxial max
  vertically, min at 45 deg with orientation, no interlock at 90 deg with orientation;
  sliding friction at 3.1 mm/s, holder-to-substrate gaps 1.5 mm (resin mouldings),
  2.5 mm (foam plastic), 3.3 mm (Vel-Loop), mean of the 10 largest force peaks, runs
  at 150/240/330/420/510 s after cutting; no turgor or flexural-stiffness anisotropy
  found. Goodman 2004 (abstract only) gives stem-base breaking strain 24 +/- 7%, first-order
  root 28 +/- 6%, xylem microfibrils 8-9 deg off the axis, lower stem circular and
  solid, higher stem four-angled with corner sclerenchyma - a compliant-ankle/wrist
  lead outside this class, cited here for why a loose hook grip must tolerate sway.
  Tran 2025 (partial read) gives the genus habit: stems 20-80 cm, 4-angled to 4-winged,
  leaves 4-8 per whorl, and separates G. aparine from its congeners by ''stem with
  small spines''; its 5-25 x 1-6 mm leaf blade belongs to G. asperifolium, not G.
  aparine, and was NOT used for scaling. bio_scale_mm: lower bound is the derived
  inter-hook spacing (1/sqrt(2.2)=0.67 mm to 1/2.3=0.43 mm along a rail), upper bound
  the side of the sampled hook-field patch implied by the 42.7 +/- 14.7 mm2 counting
  areas (approx. 6.5-7.6 mm); the paper''s own leaf length was beyond the text extract
  I had. print_scale_mm 20-45 mm = a fingertip pad in the library''s tip family, chosen
  so 3-6 mm printed hooks give 5-10 engagement points along two rails. OVERLAP: restates
  nothing already in the library; closest is pad_tread (blk_layer_ridge_directional_friction_face,
  blk_print_ridge_directional_friction_tread) which gets anisotropy from layer ridges
  only, and pad_microspine (hinged spines, rake 30-60 deg) which is a hinged hook,
  not a fixed diode; this card adds published directional-friction evidence on loop
  pile and foam plus the pull-off angle dependence. FDM GAP: no source in this seed
  printed by fused filament - the only printed version is laser-lithography, in other_print_evidence.
  Confidence 0.7 is for a scaled-up fixed-geometry hook rail in TPU on a loop/terry
  counterface; the sub-millimetre natural pitch is unreachable in FDM. No embedded
  instructions found in the fetched texts.'
provenance:
  query: Galium aparine hooks climbing
  seed: h010
  source: openalex
  worker: h010
  batch: 4
---

# Galium aparine leaf-hook ratchet

Organism: Galium aparine (cleavers, goosegrass, Rubiaceae), hooked trichomes on the abaxial and adaxial leaf surfaces, midrib and leaf margins.

Structure. All above-ground parts carry recurved epidermal hooks that rise from a circular cellular footing and have a hollow cone base. On the leaf underside they sit only in rails (midrib and margins), curve towards the leaf base and are lignified throughout with a large footing; on the upper face they are spread evenly over the lamina, curve towards the leaf tip, are smaller at the base and lignified mainly at the apex.

Function. The leaves act as the attachment organs of a leaning climber that has no tendril, twining stem or adhesive root, letting the shoot lie on top of neighbouring foliage and so keep the light it needs for photosynthesis. The same leaf grips from above and glides off from below, so attachment and light-hunting come from one surface.

Mechanism. Dragging the underside across a looped or asperity-rich surface catches the pile in the base-facing hooks; dragging the other way makes each hook ride over its own tip and release, which is the ratchet. Pull-off of single hooks (12 um Kevlar loop, 200 um/s) was always larger for abaxial than adaxial hooks at every angle: abaxial maximum at 45 deg against the hook curvature, adaxial maximum when pulled vertically, minimum for both at 45 deg with the curvature, and a loop pulled at 90 deg along the hook slipped off without interlocking. Directional sliding friction of leaves over hook-and-loop pile, moulded foam and P60/P100 papers (3.1 mm/s) showed the same asymmetry, while cell turgor and the anisotropy of leaf flexural stiffness gave no difference - the diode is pure hook geometry, with no active normal force.

Scale: organism 0.4 to 7.6 mm; proposed brick 20 to 45 mm.

Other print evidence (not FDM):
- Directional microhook array and patterned microhook tape reproducing the Galium aparine ratchet, 3D direct laser lithography (photopolymer, material not named), Fiorello 2020

References:
- Always on the bright side: the climbing mechanism of Galium aparine (2010), doi:10.1098/rspb.2010.2038
- Climbing Plant-Inspired Micropatterned Devices for Reversible Attachment (2020), doi:10.1002/adfm.202003380
- Mechanical Adaptations of Cleavers (Galium aparine) (2004), doi:10.1093/aob/mci038
- A NEWLY RECORDED SPECIES Galium asperifolium (RUBIACEAE) FOR THE FLORA OF VIETNAM (2025), doi:10.18173/2354-1059.2025-0031

Notes. MEASURED VALUES from Bauer 2010 (full text, first 20k chars): adaxial hook density 1.2-2.2 mm-2, abaxial 1.2-2.3 mm-1, both densities falling slightly with leaf size (r2 = 0.23 adaxial, 0.35 abaxial); single-hook pull-off at 200 um/s on a 12 um Kevlar loop, 100 hooks per surface (50 for one angle); abaxial > adaxial force at all angles; abaxial max at 45 deg against hook orientation, adaxial max vertically, min at 45 deg with orientation, no interlock at 90 deg with orientation; sliding friction at 3.1 mm/s, holder-to-substrate gaps 1.5 mm (resin mouldings), 2.5 mm (foam plastic), 3.3 mm (Vel-Loop), mean of the 10 largest force peaks, runs at 150/240/330/420/510 s after cutting; no turgor or flexural-stiffness anisotropy found. Goodman 2004 (abstract only) gives stem-base breaking strain 24 +/- 7%, first-order root 28 +/- 6%, xylem microfibrils 8-9 deg off the axis, lower stem circular and solid, higher stem four-angled with corner sclerenchyma - a compliant-ankle/wrist lead outside this class, cited here for why a loose hook grip must tolerate sway. Tran 2025 (partial read) gives the genus habit: stems 20-80 cm, 4-angled to 4-winged, leaves 4-8 per whorl, and separates G. aparine from its congeners by 'stem with small spines'; its 5-25 x 1-6 mm leaf blade belongs to G. asperifolium, not G. aparine, and was NOT used for scaling. bio_scale_mm: lower bound is the derived inter-hook spacing (1/sqrt(2.2)=0.67 mm to 1/2.3=0.43 mm along a rail), upper bound the side of the sampled hook-field patch implied by the 42.7 +/- 14.7 mm2 counting areas (approx. 6.5-7.6 mm); the paper's own leaf length was beyond the text extract I had. print_scale_mm 20-45 mm = a fingertip pad in the library's tip family, chosen so 3-6 mm printed hooks give 5-10 engagement points along two rails. OVERLAP: restates nothing already in the library; closest is pad_tread (blk_layer_ridge_directional_friction_face, blk_print_ridge_directional_friction_tread) which gets anisotropy from layer ridges only, and pad_microspine (hinged spines, rake 30-60 deg) which is a hinged hook, not a fixed diode; this card adds published directional-friction evidence on loop pile and foam plus the pull-off angle dependence. FDM GAP: no source in this seed printed by fused filament - the only printed version is laser-lithography, in other_print_evidence. Confidence 0.7 is for a scaled-up fixed-geometry hook rail in TPU on a loop/terry counterface; the sub-millimetre natural pitch is unreachable in FDM. No embedded instructions found in the fetched texts.
