---
id: blk_octopus_sucker_wet_adhesion_dome_array
name: Octopus sucker wet-adhesion dome array
organism: Octopoda (octopus arm suckers)
structure: A dome-shaped adhesive unit whose contacting skirt carries soft concentric
  wrinkles and vertices, formed on a deformable wall so the skirt conforms to a curved
  substrate; the reviewed synthetic versions pair a PEGDA hydrogel outer wall with
  an aligned pNIPAM interior.
function: Holds strongly on wet, sweaty or curved skin-like surfaces where dry adhesion
  and plain suction fail, and peels off reversibly, which is the property the reviewed
  wound-care and wearable-patch work is after.
mechanism: The wrinkles act as drainage channels that push the liquid film out from
  under the skirt so the elastomer reaches intimate contact; once the film is thinned,
  capillary interaction plus the pressure difference under the dome carries the load.
  The soft wall supplies the conformity that makes the seal on a doubly curved body,
  so adhesion scales with preload and with how well the skirt drains, not with vacuum.
  Release is a peel, which breaks the seal locally rather than pulling against full
  negative pressure.
bio_scale_mm:
- 3.0
- 25.0
print_scale_mm:
- 8.0
- 30.0
fdm_evidence: []
other_print_evidence:
- Octopus-sucker-mimic hydrogel actuator robots (OHA) made by direct 3D microprinting,
  PEGDA hydrogel outer wall with aligned pNIPAM hydrogel interior, process stated
  only as 'direct 3D microprinting', reference 23 as cited in Hossain 2026
- Carbon-based flexible dome suction-cup wearable sensor on skin, process not stated
  in the text I read, reference 21 as cited in Hossain 2026
- Soft-wrinkled high-drainage adhesive patch (wet adhesion), fabrication process not
  stated in the text I read, Baik et al. as cited in Hossain 2026
actuation:
- passive
- host_jaw
parameters:
- name: dome_diameter
  min: 8
  max: 30
  unit: mm
  note: proposed for a printed fingertip array; no printed dome size is reported in
    the text I read
- name: wrinkle_amplitude
  min: 0.3
  max: 1.5
  unit: mm
  note: macro surrogate for the biological microwrinkles that drain the liquid film;
    floor set by FDM feature size
- name: wrinkle_pitch
  min: 1.0
  max: 4.0
  unit: mm
  note: proposed; governs how fast the film is squeezed out under the skirt
- name: skirt_wall_thickness
  min: 0.4
  max: 1.2
  unit: mm
  note: proposed compliant wall; must be thin enough to conform on a curved surface
- name: dome_height_to_diameter_ratio
  min: null
  max: null
  unit: ratio
  note: not reported; sets the stroke available to seat the seal
- name: preload_force
  min: null
  max: null
  unit: N
  note: not reported; the review only gives the wet-friction and drainage mechanism
    qualitatively
references:
- doi: 10.24874/ti.2109.01.26.03
  arxiv: null
  title: 3D Printed Biomimetic Interfaces with Anisotropic Friction and Functional
    Surface Design
  year: 2026
  resolved: true
tags:
- adhere
- conform
- clean
confidence: 0.6
status: verified
restricted: false
notes: 'Drawn from the adhesion section of the same seed''s review, not from the anisotropic-friction
  query, so it is off-axis for seed s126''s mechanism class but squarely on-target
  for ''adhesion without vacuum'' and for a gripper that presses against wet curved
  surfaces while wiping. All evidence here is second-hand: the review names Baik et
  al. and refs 21/23/24 without DOIs, so I cite only the review and flag that a curator
  should pull the primaries. No FDM build is reported, hence the empty fdm_evidence
  list. bio_scale_mm is my estimate for a single sucker with its muscle column on
  a mid-sized octopus - the review reports no sizes - and print_scale_mm is a proposed
  array of domes on one fingertip tile. OVERLAP: partly overlaps pad_plain and the
  conforming-pads family, and it competes with pad_scales for the same job by a different
  route (drainage and capillary seal rather than directional anchors); the two could
  be printed on opposite faces of one tip. Confidence is limited by the fact that
  biological wrinkle drainage is a micro-scale effect, and a coarse FDM skirt will
  hold much less on smooth wet surfaces; rough or curved cleaning targets are the
  realistic use case.'
provenance:
  query: anisotropic friction pad printed scales
  seed: s126
  source: s2
  worker: s126
  batch: 1
---

# Octopus sucker wet-adhesion dome array

Organism: Octopoda (octopus arm suckers).

Structure. A dome-shaped adhesive unit whose contacting skirt carries soft concentric wrinkles and vertices, formed on a deformable wall so the skirt conforms to a curved substrate; the reviewed synthetic versions pair a PEGDA hydrogel outer wall with an aligned pNIPAM interior.

Function. Holds strongly on wet, sweaty or curved skin-like surfaces where dry adhesion and plain suction fail, and peels off reversibly, which is the property the reviewed wound-care and wearable-patch work is after.

Mechanism. The wrinkles act as drainage channels that push the liquid film out from under the skirt so the elastomer reaches intimate contact; once the film is thinned, capillary interaction plus the pressure difference under the dome carries the load. The soft wall supplies the conformity that makes the seal on a doubly curved body, so adhesion scales with preload and with how well the skirt drains, not with vacuum. Release is a peel, which breaks the seal locally rather than pulling against full negative pressure.

Scale: organism 3 to 25 mm; proposed brick 8 to 30 mm.

Other print evidence (not FDM):
- Octopus-sucker-mimic hydrogel actuator robots (OHA) made by direct 3D microprinting, PEGDA hydrogel outer wall with aligned pNIPAM hydrogel interior, process stated only as 'direct 3D microprinting', reference 23 as cited in Hossain 2026
- Carbon-based flexible dome suction-cup wearable sensor on skin, process not stated in the text I read, reference 21 as cited in Hossain 2026
- Soft-wrinkled high-drainage adhesive patch (wet adhesion), fabrication process not stated in the text I read, Baik et al. as cited in Hossain 2026

References:
- 3D Printed Biomimetic Interfaces with Anisotropic Friction and Functional Surface Design (2026), doi:10.24874/ti.2109.01.26.03

Notes. Drawn from the adhesion section of the same seed's review, not from the anisotropic-friction query, so it is off-axis for seed s126's mechanism class but squarely on-target for 'adhesion without vacuum' and for a gripper that presses against wet curved surfaces while wiping. All evidence here is second-hand: the review names Baik et al. and refs 21/23/24 without DOIs, so I cite only the review and flag that a curator should pull the primaries. No FDM build is reported, hence the empty fdm_evidence list. bio_scale_mm is my estimate for a single sucker with its muscle column on a mid-sized octopus - the review reports no sizes - and print_scale_mm is a proposed array of domes on one fingertip tile. OVERLAP: partly overlaps pad_plain and the conforming-pads family, and it competes with pad_scales for the same job by a different route (drainage and capillary seal rather than directional anchors); the two could be printed on opposite faces of one tip. Confidence is limited by the fact that biological wrinkle drainage is a micro-scale effect, and a coarse FDM skirt will hold much less on smooth wet surfaces; rough or curved cleaning targets are the realistic use case.
