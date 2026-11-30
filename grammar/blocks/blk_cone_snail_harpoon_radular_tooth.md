---
id: blk_cone_snail_harpoon_radular_tooth
name: Cone snail harpoon radular tooth
organism: Conus (cone snails)
structure: A muscular proboscis ends in a radular bulb holding a magazine of hollow
  needle-like teeth, each a fraction of a millimetre long with a thin wall and a barbed
  or serrated point. One tooth at a time is presented at the proboscis tip.
function: The snail thrusts the proboscis into soft prey and drives a single tooth
  in, using it as a piercing needle and as a duct, then the barbed point anchors the
  tooth in the tissue while it feeds. Spent or damaged teeth are shed and replaced
  from the magazine.
mechanism: 'The tooth is stiff and slender while its mount is soft and strong, so
  the mount supplies the force and the needle only supplies penetration; the tooth
  is held against buckling along its length by the proboscis wall right up to the
  point. The barbed point engages tissue on withdrawal, and the thin wall fails at
  a designed plane so the animal never has to pull a lodged needle free. Both printed
  needle grippers in this seed reproduce the layout - rigid needle-shaped fingers
  on a soft membrane, six of them, driven by pressure in the membrane - and inherit
  the snail''s problem in reverse: Wang 2021 reports piercing works on many materials
  but releasing the material is difficult, which is exactly what a shed-at-a-weak-plane
  needle or a replaceable needle insert is for.'
bio_scale_mm:
- 15.0
- 50.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence:
- Soft needle gripper, a soft membrane with multiple rigid needle-like fingers, fabricated
  on a multi-material 3D printer (filament/process not stated), Wang Makiyama Hirai
  2021
- Pneumatic needle gripper, six needle-shaped fingers on a soft membrane, 3D printed
  on a multi-material printer (filament/process not stated), Makiyama Wang Hirai 2020
actuation:
- pneumatic
- tendon
- host_jaw
- passive
parameters:
- name: needle_count
  min: 4
  max: 8
  unit: '-'
  note: Makiyama 2020 used six needle-shaped fingers
- name: needle_length_mm
  min: 20
  max: 45
  unit: mm
  note: proposed; the sources' dimensions are not in the text available to me
- name: needle_diameter_mm
  min: 1.5
  max: 4
  unit: mm
  note: proposed; governs buckling on plunge, which is why the bio mounts the needle
    over almost its whole length
- name: point_taper_half_angle_deg
  min: 3
  max: 12
  unit: deg
  note: sharpness of the point; sets piercing force on a sponge, cloth bundle or food-like
    gel
- name: membrane_thickness_mm
  min: 1
  max: 3
  unit: mm
  note: the compliant mount between needles and jaw
- name: needle_spacing_mm
  min: 8
  max: 20
  unit: mm
  note: spacing that lets the field converge to scoop in one mode and plunge in the
    other
- name: grasp_weight_rsd_pct
  min: 0
  max: 20
  unit: '%'
  note: 'reported outcome, not a print parameter: relative standard deviation of grasped
    shredded food weight within 20% (Wang 2021)'
- name: release_force_ratio
  min: null
  max: null
  unit: '-'
  note: not reported by either source - the open problem. Test a printed needle with
    a scored weak plane or a swap-out needle cartridge against a plain one
references:
- doi: 10.20965/jrm.2021.p0935
  arxiv: null
  title: A Soft Needle Gripper Capable of Grasping and Piercing for Handling Food
    Materials
  year: 2021
  resolved: true
- doi: 10.1109/rcar49640.2020.9303279
  arxiv: null
  title: A Pneumatic Needle Gripper for Handling Shredded Food Products
  year: 2020
  resolved: true
tags:
- grasp
- capture
- conform
confidence: 0.5
status: verified
restricted: false
notes: 'Class fit is strong (media handling M2-M4: a crumpled cloth, a sponge, a brush
  body - materials with no gap to pinch). PROMOTION RISK: both sources drive the needles
  with positive and negative pressure on a membrane, which fails criterion 2 (no pneumatics);
  a brick would have to plunge the needle plate with the host jaw and let the needles
  stay passive, or convert the membrane to a tendon-swept hinge. The two printed versions
  are multi-material with an unstated process, so they go to other_print_evidence
  and NOT to fdm_evidence - do not read them as TPU/PETG/PLA. The two JRM files I
  had were landing pages only (abstract plus reference list), so no needle diameter,
  length or force is quoted; everything geometric in the table above is proposed by
  me and labelled as such. The cone-snail tooth morphology is general knowledge -
  no hit in this seed is about Conus, so the biology reference must be resolved by
  the curator. Overlaps to check before promoting: s113 microspine gripper (adhesion
  without vacuum) and s183 crumpled-cloth grasping.'
provenance:
  query: needle gripper textile
  seed: s191
  source: s2
  worker: s191
  batch: 1
---

# Cone snail harpoon radular tooth

Organism: Conus (cone snails).

Structure. A muscular proboscis ends in a radular bulb holding a magazine of hollow needle-like teeth, each a fraction of a millimetre long with a thin wall and a barbed or serrated point. One tooth at a time is presented at the proboscis tip.

Function. The snail thrusts the proboscis into soft prey and drives a single tooth in, using it as a piercing needle and as a duct, then the barbed point anchors the tooth in the tissue while it feeds. Spent or damaged teeth are shed and replaced from the magazine.

Mechanism. The tooth is stiff and slender while its mount is soft and strong, so the mount supplies the force and the needle only supplies penetration; the tooth is held against buckling along its length by the proboscis wall right up to the point. The barbed point engages tissue on withdrawal, and the thin wall fails at a designed plane so the animal never has to pull a lodged needle free. Both printed needle grippers in this seed reproduce the layout - rigid needle-shaped fingers on a soft membrane, six of them, driven by pressure in the membrane - and inherit the snail's problem in reverse: Wang 2021 reports piercing works on many materials but releasing the material is difficult, which is exactly what a shed-at-a-weak-plane needle or a replaceable needle insert is for.

Scale: organism 15 to 50 mm; proposed brick 40 to 90 mm.

Other print evidence (not FDM):
- Soft needle gripper, a soft membrane with multiple rigid needle-like fingers, fabricated on a multi-material 3D printer (filament/process not stated), Wang Makiyama Hirai 2021
- Pneumatic needle gripper, six needle-shaped fingers on a soft membrane, 3D printed on a multi-material printer (filament/process not stated), Makiyama Wang Hirai 2020

References:
- A Soft Needle Gripper Capable of Grasping and Piercing for Handling Food Materials (2021), doi:10.20965/jrm.2021.p0935
- A Pneumatic Needle Gripper for Handling Shredded Food Products (2020), doi:10.1109/rcar49640.2020.9303279

Notes. Class fit is strong (media handling M2-M4: a crumpled cloth, a sponge, a brush body - materials with no gap to pinch). PROMOTION RISK: both sources drive the needles with positive and negative pressure on a membrane, which fails criterion 2 (no pneumatics); a brick would have to plunge the needle plate with the host jaw and let the needles stay passive, or convert the membrane to a tendon-swept hinge. The two printed versions are multi-material with an unstated process, so they go to other_print_evidence and NOT to fdm_evidence - do not read them as TPU/PETG/PLA. The two JRM files I had were landing pages only (abstract plus reference list), so no needle diameter, length or force is quoted; everything geometric in the table above is proposed by me and labelled as such. The cone-snail tooth morphology is general knowledge - no hit in this seed is about Conus, so the biology reference must be resolved by the curator. Overlaps to check before promoting: s113 microspine gripper (adhesion without vacuum) and s183 crumpled-cloth grasping.
