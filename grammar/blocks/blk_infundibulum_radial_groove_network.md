---
id: blk_infundibulum_radial_groove_network
name: Infundibulum radial groove network
organism: Octopus vulgaris (common octopus), sucker infundibulum face
structure: The attachment face of the sucker is sculpted with radial grooves running
  out from the orifice to the rim, deeper than the circumferential grooves, crossed
  by randomly distributed interconnected ridges. The same pattern of radial grooves
  and ridges sits on the chitinous lining of the exposed disk.
function: It carries the pressure change generated in the acetabulum out to almost
  the whole sucker-substrate interface, which is how an octopus reaches working adhesion
  on rough surfaces where a flat technical cup leaks, and it gives a fast, low-force
  release path when pressure is restored.
mechanism: Each groove is an open channel from the chamber to the contact line, so
  the tensile water column is not confined to the centre of the pad and the whole
  interface unloads at once. Because the channels stay open only while the face conforms,
  the same texture lengthens and tortuises the leak path when the pad is pressed,
  and the interconnected ridges raise the area actually exposed to suction.
bio_scale_mm:
- 2.0
- 40.0
print_scale_mm:
- 20.0
- 40.0
fdm_evidence: []
other_print_evidence:
- Artificial sucker face with 12 triangular radial grooves 500 um wide and 500 um
  deep, silicone cast from a powder-printed (Projet HD 3000) mould, Sareh 2017
actuation:
- passive
- vacuum
parameters:
- name: radial groove width
  min: 0.5
  max: 0.5
  unit: mm
  note: 500 um in the replicated artificial sucker (Sareh 2017)
- name: radial groove depth
  min: 0.5
  max: 0.5
  unit: mm
  note: 500 um (Sareh 2017)
- name: groove count
  min: 12
  max: 12
  unit: count
  note: equally distributed (Sareh 2017)
- name: groove angular pitch
  min: 30
  max: 30
  unit: deg
  note: every 30 degrees in Sareh 2017
- name: groove cross-section
  min: null
  max: null
  unit: shape
  note: triangular, diverging from the orifice aperture to the infundibulum edge (Sareh
    2017); radial grooves deeper than circumferential in O. vulgaris (Tramacere 2014)
- name: contact-face diameter
  min: 2
  max: 40
  unit: mm
  note: infundibulum of distal to proximal suckers (Tramacere 2014)
- name: FDM-printable groove span
  min: 0.3
  max: 1.2
  unit: mm
  note: proposed template range for a 0.4 mm nozzle at 0.1-0.2 mm layer height
references:
- doi: 10.3762/bjnano.5.66
  arxiv: null
  title: 'Hairy suckers: the surface microstructure and its possible functional significance
    in the Octopus vulgaris sucker'
  year: 2014
  resolved: true
- doi: 10.1098/rsif.2017.0395
  arxiv: null
  title: 'Anchoring like octopus: biologically inspired soft artificial sucker'
  year: 2017
  resolved: true
- doi: 10.1371/journal.pone.0065074
  arxiv: null
  title: The Morphology and Adhesion Mechanism of Octopus vulgaris Suckers
  year: 2013
  resolved: true
tags:
- adhere
- conform
- capture
- clean
confidence: 0.62
status: verified
restricted: false
notes: 'Overlaps blk_octopus_sucker_soft_wrinkle_wet_pad (wrinkles rather than directed
  channels) and blk_cephalopod_sucker_rim_seal; its new content is a transferable
  geometry with real numbers copied by an engineered device, which is rare in this
  seed. A brick form is a TPU fingertip pad whose face carries V-grooves from a central
  port to the rim: grooves at 0.5 mm are within FDM reach and double as debris and
  water escape channels during wiping, hence the clean tag. Doubt: the biological
  groove dimensions are not reported (only ''deeper radial than circumferential''),
  so the only numbers are the replication''s, and no source here tested grooved versus
  smooth pads on a wet gripper.'
provenance:
  query: octopus sucker infundibulum structure
  seed: b033
  source: openalex
  worker: b033
  batch: 3
---

# Infundibulum radial groove network

Organism: Octopus vulgaris (common octopus), sucker infundibulum face.

Structure. The attachment face of the sucker is sculpted with radial grooves running out from the orifice to the rim, deeper than the circumferential grooves, crossed by randomly distributed interconnected ridges. The same pattern of radial grooves and ridges sits on the chitinous lining of the exposed disk.

Function. It carries the pressure change generated in the acetabulum out to almost the whole sucker-substrate interface, which is how an octopus reaches working adhesion on rough surfaces where a flat technical cup leaks, and it gives a fast, low-force release path when pressure is restored.

Mechanism. Each groove is an open channel from the chamber to the contact line, so the tensile water column is not confined to the centre of the pad and the whole interface unloads at once. Because the channels stay open only while the face conforms, the same texture lengthens and tortuises the leak path when the pad is pressed, and the interconnected ridges raise the area actually exposed to suction.

Scale: organism 2 to 40 mm; proposed brick 20 to 40 mm.

Other print evidence (not FDM):
- Artificial sucker face with 12 triangular radial grooves 500 um wide and 500 um deep, silicone cast from a powder-printed (Projet HD 3000) mould, Sareh 2017

References:
- Hairy suckers: the surface microstructure and its possible functional significance in the Octopus vulgaris sucker (2014), doi:10.3762/bjnano.5.66
- Anchoring like octopus: biologically inspired soft artificial sucker (2017), doi:10.1098/rsif.2017.0395
- The Morphology and Adhesion Mechanism of Octopus vulgaris Suckers (2013), doi:10.1371/journal.pone.0065074

Notes. Overlaps blk_octopus_sucker_soft_wrinkle_wet_pad (wrinkles rather than directed channels) and blk_cephalopod_sucker_rim_seal; its new content is a transferable geometry with real numbers copied by an engineered device, which is rare in this seed. A brick form is a TPU fingertip pad whose face carries V-grooves from a central port to the rim: grooves at 0.5 mm are within FDM reach and double as debris and water escape channels during wiping, hence the clean tag. Doubt: the biological groove dimensions are not reported (only 'deeper radial than circumferential'), so the only numbers are the replication's, and no source here tested grooved versus smooth pads on a wet gripper.
