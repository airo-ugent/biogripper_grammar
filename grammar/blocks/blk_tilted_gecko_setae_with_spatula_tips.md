---
id: blk_tilted_gecko_setae_with_spatula_tips
name: Tilted gecko setae with spatula tips
organism: Gekko gecko (tokay gecko), setal field of the toe pad
structure: Hairs 30-130 um long and 2-6 um thick rise in about twenty arrays per lamella,
  each splitting into 100-1000 flat spatulae roughly 150 nm wide and 5 nm thick.
function: Attaches the animal to wet or dry, smooth or rough surfaces with a force
  well above body weight, and releases in step times of tens of milliseconds without
  glue or suction.
mechanism: 'Contact splitting: adhesive stress scales inversely with terminal radius,
  so thousands of nanoscopic tips beat one large contact. The array''s effective modulus
  (1000-10000 kPa) is far below the 1.3-2.5 GPa beta-keratin, so tips conform to asperities
  while the tilt makes sliding along the curvature the high-friction grip direction.'
bio_scale_mm:
- 1.0
- 20.0
print_scale_mm:
- 25.0
- 45.0
fdm_evidence: []
other_print_evidence:
- Cone-shaped thermoplastic polyurethane structures tested by in-situ uniaxial loading
  plus nano-CT; the abstract does not state how they were made, so this is not print
  evidence (Lima et al. 2026)
actuation:
- passive
- host_jaw
parameters:
- name: fibre length
  min: 0.03
  max: 0.13
  unit: mm
  note: setae 30-130 um (Olender & Young 2023), about 110 um (Zhou 2013)
- name: fibre diameter
  min: 0.002
  max: 0.006
  unit: mm
  note: about 2 um (Olender) to 4-6 um (Zhou 2013)
- name: fibre aspect ratio
  min: 5
  max: 65
  unit: ratio
  note: derived from the two ranges above
- name: terminal contact width
  min: 0.00015
  max: 0.0002
  unit: mm
  note: spatula 150 nm wide (Olender); the Kendall tape model closes on 200 nm (Zhou
    2013)
- name: tilt angle
  min: 20
  max: 35
  unit: deg
  note: spontaneous detachment at 30 deg (Zhou 2013)
- name: array effective modulus
  min: 1000
  max: 10000
  unit: kPa
  note: Zhou 2013; this compliance is what conforms to roughness
references:
- doi: 10.1007/s40544-013-0011-5
  arxiv: null
  title: Recent advances in gecko adhesion and friction mechanisms and development
    of gecko-inspired dry adhesive surfaces
  year: 2013
  resolved: true
- doi: 10.1140/epjp/s13360-023-04187-8
  arxiv: null
  title: Examination of gecko-inspired dry adhesives for heritage conservation as
    an example of iterative design and testing process for new adhesives
  year: 2023
  resolved: true
tags:
- adhere
- conform
- clean
confidence: 0.15
status: verified
restricted: false
notes: 'Measured (Zhou 2013): single-seta adhesion 20-40 uN and maximum friction about
  200 uN; isolated setal array friction 0.37 N over about 1.0 mm2 apparent contact;
  single toe 4.3 N over about 200 mm2, which conflicts with the 1.0 mm2 figure as
  printed and is quoted as found; single spatula about 10 nN; adhesion minimum at
  about 200 nm substrate roughness; peel strength varies one order of magnitude with
  peel angle and adhesion two orders with tilt. Self-cleaning is also credited to
  this geometry (Zhou 2013, Li 2019): stiff shafts plus tip-only contact shed debris
  and stop neighbouring hairs matting, which matters for a pad that wipes dust - no
  quantitative removal fraction is given in the excerpts. Confidence 0.15: the geometry
  is two to three orders below FDM resolution and nothing was filament-printed. Overlap:
  pad_bristle already carries printed 0.6-1.2 mm bristles and pad_microspine the hinged
  protrusions, so this card''s value is the preload and tip-strain design rule, not
  a new brick.'
provenance:
  query: fused deposition gecko-inspired dry adhesive
  seed: g004
  source: s2
  worker: g004
  batch: 4
---

# Tilted gecko setae with spatula tips

Organism: Gekko gecko (tokay gecko), setal field of the toe pad.

Structure. Hairs 30-130 um long and 2-6 um thick rise in about twenty arrays per lamella, each splitting into 100-1000 flat spatulae roughly 150 nm wide and 5 nm thick.

Function. Attaches the animal to wet or dry, smooth or rough surfaces with a force well above body weight, and releases in step times of tens of milliseconds without glue or suction.

Mechanism. Contact splitting: adhesive stress scales inversely with terminal radius, so thousands of nanoscopic tips beat one large contact. The array's effective modulus (1000-10000 kPa) is far below the 1.3-2.5 GPa beta-keratin, so tips conform to asperities while the tilt makes sliding along the curvature the high-friction grip direction.

Scale: organism 1 to 20 mm; proposed brick 25 to 45 mm.

Other print evidence (not FDM):
- Cone-shaped thermoplastic polyurethane structures tested by in-situ uniaxial loading plus nano-CT; the abstract does not state how they were made, so this is not print evidence (Lima et al. 2026)

References:
- Recent advances in gecko adhesion and friction mechanisms and development of gecko-inspired dry adhesive surfaces (2013), doi:10.1007/s40544-013-0011-5
- Examination of gecko-inspired dry adhesives for heritage conservation as an example of iterative design and testing process for new adhesives (2023), doi:10.1140/epjp/s13360-023-04187-8

Notes. Measured (Zhou 2013): single-seta adhesion 20-40 uN and maximum friction about 200 uN; isolated setal array friction 0.37 N over about 1.0 mm2 apparent contact; single toe 4.3 N over about 200 mm2, which conflicts with the 1.0 mm2 figure as printed and is quoted as found; single spatula about 10 nN; adhesion minimum at about 200 nm substrate roughness; peel strength varies one order of magnitude with peel angle and adhesion two orders with tilt. Self-cleaning is also credited to this geometry (Zhou 2013, Li 2019): stiff shafts plus tip-only contact shed debris and stop neighbouring hairs matting, which matters for a pad that wipes dust - no quantitative removal fraction is given in the excerpts. Confidence 0.15: the geometry is two to three orders below FDM resolution and nothing was filament-printed. Overlap: pad_bristle already carries printed 0.6-1.2 mm bristles and pad_microspine the hinged protrusions, so this card's value is the preload and tip-strain design rule, not a new brick.
