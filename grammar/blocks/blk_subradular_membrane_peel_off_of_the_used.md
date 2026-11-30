---
id: blk_subradular_membrane_peel_off_of_the_used
name: Subradular membrane peel-off of the used band
organism: Pulmonata (air-breathing snails and slugs; same Runham 1963 material as
  the secretion card)
structure: A subradular membrane lies between the tooth band and the epithelial carpet
  and bonds the two together, and the carpet's basement membrane is where the supralateral
  radular tensor muscles take purchase, so the backing carries the pull while the
  membrane carries the bond. At the front of the organ the carpet secretes a fresh
  cuticle that runs continuously into the buccal cuticle of the foregut.
function: It keeps a working skin stuck to its compliant backing while the animal
  rasps, and then gets the spent skin away cleanly, without tearing the backing and
  without leaving adhesive residue on it. The same step releases the used skin so
  that it can soften and fall apart instead of staying a hard body in the foregut.
mechanism: 'Attachment is a secreted tie layer rather than a fixed joint: the flattened
  pavement epithelium secretes the membrane onto the underside of the band and stays
  bonded to it while both travel. Release is also secreted, not forced - the new cuticle
  grown at the front lifts membrane and band off the epithelium as one sheet, the
  epithelial cells then die and disintegrate, so the bond fails by being outgrown
  rather than by shear load. Once detached, band and membrane lose their hardening
  and break up, which makes the release one-way without any pull-off force being needed.'
bio_scale_mm:
- 2.0
- 10.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- other
parameters:
- name: tie_layer_thickness_mm
  min: 0.2
  max: 0.8
  unit: mm
  note: proposed; printable as one or two thin skins joined only at lands. The source
    names the membrane but gives no thickness
- name: bond_land_coverage_fraction
  min: 0.15
  max: 0.6
  unit: fraction of pad face
  note: proposed; fraction of the face that carries the tie, the rest released so
    a peel front can start
- name: peel_tab_length_mm
  min: 8.0
  max: 20.0
  unit: mm
  note: proposed grippable tongue standing in for the cuticle that outgrows the bond
- name: peel_angle_deg
  min: 30.0
  max: 90.0
  unit: deg
  note: proposed; low angle for a thin TPU skin so it stretches rather than tears
    at the tab root
- name: skins_per_cartridge
  min: 3.0
  max: 20.0
  unit: count
  note: proposed stack of sacrificial faces on one pad
- name: used_skin_softening_ratio
  min: 0.2
  max: 1.0
  unit: fraction of working stiffness
  note: analogue of the reversal of tanning after detachment; print the beyond-release
    strip with thinner walls or sparser infill so it goes slack and does not spring
    back into contact
- name: pad_face_width_mm
  min: 12.0
  max: 35.0
  unit: mm
  note: proposed; sized to sit on the existing fingertip pad family
references:
- doi: 10.1242/jcs.s3-104.66.271
  arxiv: null
  title: A study of the replacement mechanism of the pulmonate radula
  year: 1963
  resolved: true
tags:
- wipe
- conform
- clean
confidence: 0.6
status: parked
restricted: false
notes: 'Same organ and the same single reference as the trailing-end secretion card:
  this is the front half of that process split out because it answers a different
  gripper question, namely how a fouled or worn wiping face is bonded firmly during
  work and removed without force afterwards. If the curator prefers one radula-renewal
  brick, merge this card into it; the two share one source and nothing here is supported
  by any second paper. OVERLAP: nearest registry homes are pad_plain and pad_pocket
  (a replaceable face on a pad) rather than any rasp brick, and the peel tab geometry
  overlaps tip_nail_scoop (one-way compliant fingertip edge) and blk_radular_one_way_cloth_feed_slot
  (cloth held on the incoming side, released on the exit side); no overlap with the
  existing jamming or lock family. Design point worth keeping: the bond is broken
  by a layer growing underneath it, not by pull-off shear, so a printed version should
  fail at a designed weak line and stay failed. Confidence is higher than the secretion
  card because a sacrificial TPU face peelable off a PETG core is a print in one material
  set with no mechanism, and lower than it would be because the biology is asserted
  from one 1963 histology abstract with no measurement, no force and no print. criterion
  1 rests on the plain mechanical argument that a 0.2 to 0.8 mm TPU skin bonded over
  15 to 60 percent of a 25 to 60 mm face by printed lands, with a release line at
  the tab, peels by hand without tearing. No printed or robotic version of this structure
  appears in any hit of this seed.'
provenance:
  query: radula tooth replacement ribbon
  seed: z013
  source: crossref
  worker: z013
  batch: 2
---

# Subradular membrane peel-off of the used band

Organism: Pulmonata (air-breathing snails and slugs; same Runham 1963 material as the secretion card).

Structure. A subradular membrane lies between the tooth band and the epithelial carpet and bonds the two together, and the carpet's basement membrane is where the supralateral radular tensor muscles take purchase, so the backing carries the pull while the membrane carries the bond. At the front of the organ the carpet secretes a fresh cuticle that runs continuously into the buccal cuticle of the foregut.

Function. It keeps a working skin stuck to its compliant backing while the animal rasps, and then gets the spent skin away cleanly, without tearing the backing and without leaving adhesive residue on it. The same step releases the used skin so that it can soften and fall apart instead of staying a hard body in the foregut.

Mechanism. Attachment is a secreted tie layer rather than a fixed joint: the flattened pavement epithelium secretes the membrane onto the underside of the band and stays bonded to it while both travel. Release is also secreted, not forced - the new cuticle grown at the front lifts membrane and band off the epithelium as one sheet, the epithelial cells then die and disintegrate, so the bond fails by being outgrown rather than by shear load. Once detached, band and membrane lose their hardening and break up, which makes the release one-way without any pull-off force being needed.

Scale: organism 2 to 10 mm; proposed brick 25 to 60 mm.

References:
- A study of the replacement mechanism of the pulmonate radula (1963), doi:10.1242/jcs.s3-104.66.271

Notes. Same organ and the same single reference as the trailing-end secretion card: this is the front half of that process split out because it answers a different gripper question, namely how a fouled or worn wiping face is bonded firmly during work and removed without force afterwards. If the curator prefers one radula-renewal brick, merge this card into it; the two share one source and nothing here is supported by any second paper. OVERLAP: nearest registry homes are pad_plain and pad_pocket (a replaceable face on a pad) rather than any rasp brick, and the peel tab geometry overlaps tip_nail_scoop (one-way compliant fingertip edge) and blk_radular_one_way_cloth_feed_slot (cloth held on the incoming side, released on the exit side); no overlap with the existing jamming or lock family. Design point worth keeping: the bond is broken by a layer growing underneath it, not by pull-off shear, so a printed version should fail at a designed weak line and stay failed. Confidence is higher than the secretion card because a sacrificial TPU face peelable off a PETG core is a print in one material set with no mechanism, and lower than it would be because the biology is asserted from one 1963 histology abstract with no measurement, no force and no print. criterion 1 rests on the plain mechanical argument that a 0.2 to 0.8 mm TPU skin bonded over 15 to 60 percent of a 25 to 60 mm face by printed lands, with a release line at the tab, peels by hand without tearing. No printed or robotic version of this structure appears in any hit of this seed.
