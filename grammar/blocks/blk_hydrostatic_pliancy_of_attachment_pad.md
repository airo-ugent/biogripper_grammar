---
id: blk_hydrostatic_pliancy_of_attachment_pad
name: Hydrostatic pliancy of attachment pad
organism: Phasmatodea stick insects (Sungaya aeta; Carausius morosus as the pad-mechanics
  case) - the fluid-filled soft pads of the tarsus and pretarsus
structure: Every attachment pad is a thin, foldable, pliant envelope that holds its
  convex, contact-ready shape only while it carries internal fluid pressure; in the
  ageing stick insect the envelope visibly deflates, the cuticle scars and stiffens,
  and the pad stops conforming.
function: 'Pliance is the precondition for both jobs: the pad must be pushed into
  contact to make the real area that friction and adhesion come from, so losing internal
  pressure or cuticle compliance costs attachment even though the surface texture
  is unchanged.'
mechanism: 'Grote et al. followed adults after the imaginal moult (no further moult,
  so the cuticle ages in place) and found adhesion and friction both decline with
  age, with pad deflation, scarring and cuticle autofluorescence changes consistent
  with stiffening accumulating over the same period - a pressure-and-materials failure
  mode, not a wear of the texture. Combined with the load-dependent contact area of
  the same organ, that means the contact footprint is set by inflation state and load,
  not only by surface pattern. A printed version: close the pad shell over a small
  air/water chamber behind the nubbed face, so pressurising the chamber pushes fresh
  nub tips into the counter (grip on demand, even with the jaw nearly open), and venting
  collapses the face so the finger slides, releases a cloth, or slips out from under
  a wrapped object. It also makes the pad serviceable - pressure is the observable
  proxy for ''is my grip gone because the skin is scarred''.'
bio_scale_mm:
- 0.15
- 0.6
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- hydraulic
- passive
parameters:
- name: pad chamber height
  min: 1
  max: 4
  unit: mm
  note: design proposal; must stroke enough to bring a 10-30 mm face into full contact
- name: shell wall thickness
  min: 0.8
  max: 2.4
  unit: mm
  note: 2-6 perimeters of TPU - thin enough to stay pliant, i.e. the failure mode
    to avoid is the insect's own stiffening
- name: chamber compartment cell size
  min: 2
  max: 8
  unit: mm
  note: keeps local dishing under load, cf. the compartmented pad lattices already
    in pad_plain
- name: supply pressure
  min: null
  max: null
  unit: kPa
  note: NO SOURCE VALUE - internal insect pad pressure was never measured in this
    set; measure what preload a printed face needs and quote it
- name: pad face diameter
  min: 15
  max: 40
  unit: mm
  note: fingertip insert
- name: contact area gain with load
  min: null
  max: null
  unit: '-'
  note: 'the quantity to instrument: bio shows footprint, hair-contact density and
    hair contact SHAPE all grow with load (three levels, 10.1098/rsif.2014.0034)'
- name: pressure cycles to stiffness drift
  min: null
  max: null
  unit: cycles
  note: 'durability test lifted from the ageing protocol (10.3762/bjnano.15.72): track
    friction and adhesion against cycle count, not just at the end'
references:
- doi: 10.3762/bjnano.15.72
  arxiv: null
  title: The effect of age on the attachment ability of stick insects (Phasmatodea)
  year: 2024
  resolved: true
- doi: 10.1098/rsif.2014.0034
  arxiv: null
  title: 'Surface contact and design of fibrillar ''friction pads'' in stick insects
    (Carausius morosus): mechanisms for large friction coefficients and negligible
    adhesion'
  year: 2014
  resolved: true
- doi: 10.1371/journal.pone.0081943
  arxiv: null
  title: 'Functionally Different Pads on the Same Foot Allow Control of Attachment:
    Stick Insects Have Load-Sensitive ''Heel'' Pads for Friction and Shear-Sensitive
    ''Toe'' Pads for Adhesion'
  year: 2013
  resolved: true
tags:
- conform
- wipe
- adhere
- clean
confidence: 0.6
status: verified
restricted: false
notes: 'WEAKEST EVIDENCE OF THE SET and the most extrapolated card: the deflation
  -> stiffening -> attachment-loss chain in 10.3762/bjnano.15.72 is observational
  and correlative (light, SEM and confocal autofluorescence plus force tests), nobody
  measured internal pad pressure, and the ''pressurised pad'' inference is mine, so
  most parameters are null by design. OVERLAP: closest bricks are ''Pressurized thin
  shell, incompressible core'' (bricks.json:3332), ''Pressure-balanced compliant hinge''
  (:3320), ''Hydraulic podium with four retractor columns'' (:2408) and pad_plain''s
  compartmented-lattice sources (blk_heel_pad_compartmented_lattice, blk_microchamber_macrochamber_layered_pad,
  blk_septal_strain_stiffening_heel_fat_pad), which reach load-dependent contact area
  with septa instead of pressure; this card''s distinct content is the failure mode
  plus the diagnostic (pressure as a wear gauge), which none of them carries. USEFUL
  BORROWED METHOD: the ageing study tracks attachment over a large time frame on animals
  that cannot regenerate cuticle - a direct template for a printed-pad endurance protocol
  on our own bricks. No FDM or other print evidence in this seed.'
provenance:
  query: stick insect euplantulae friction
  seed: b002
  source: openalex
  worker: b002
  batch: 3
---

# Hydrostatic pliancy of attachment pad

Organism: Phasmatodea stick insects (Sungaya aeta; Carausius morosus as the pad-mechanics case) - the fluid-filled soft pads of the tarsus and pretarsus.

Structure. Every attachment pad is a thin, foldable, pliant envelope that holds its convex, contact-ready shape only while it carries internal fluid pressure; in the ageing stick insect the envelope visibly deflates, the cuticle scars and stiffens, and the pad stops conforming.

Function. Pliance is the precondition for both jobs: the pad must be pushed into contact to make the real area that friction and adhesion come from, so losing internal pressure or cuticle compliance costs attachment even though the surface texture is unchanged.

Mechanism. Grote et al. followed adults after the imaginal moult (no further moult, so the cuticle ages in place) and found adhesion and friction both decline with age, with pad deflation, scarring and cuticle autofluorescence changes consistent with stiffening accumulating over the same period - a pressure-and-materials failure mode, not a wear of the texture. Combined with the load-dependent contact area of the same organ, that means the contact footprint is set by inflation state and load, not only by surface pattern. A printed version: close the pad shell over a small air/water chamber behind the nubbed face, so pressurising the chamber pushes fresh nub tips into the counter (grip on demand, even with the jaw nearly open), and venting collapses the face so the finger slides, releases a cloth, or slips out from under a wrapped object. It also makes the pad serviceable - pressure is the observable proxy for 'is my grip gone because the skin is scarred'.

Scale: organism 0.15 to 0.6 mm; proposed brick 20 to 60 mm.

References:
- The effect of age on the attachment ability of stick insects (Phasmatodea) (2024), doi:10.3762/bjnano.15.72
- Surface contact and design of fibrillar 'friction pads' in stick insects (Carausius morosus): mechanisms for large friction coefficients and negligible adhesion (2014), doi:10.1098/rsif.2014.0034
- Functionally Different Pads on the Same Foot Allow Control of Attachment: Stick Insects Have Load-Sensitive 'Heel' Pads for Friction and Shear-Sensitive 'Toe' Pads for Adhesion (2013), doi:10.1371/journal.pone.0081943

Notes. WEAKEST EVIDENCE OF THE SET and the most extrapolated card: the deflation -> stiffening -> attachment-loss chain in 10.3762/bjnano.15.72 is observational and correlative (light, SEM and confocal autofluorescence plus force tests), nobody measured internal pad pressure, and the 'pressurised pad' inference is mine, so most parameters are null by design. OVERLAP: closest bricks are 'Pressurized thin shell, incompressible core' (bricks.json:3332), 'Pressure-balanced compliant hinge' (:3320), 'Hydraulic podium with four retractor columns' (:2408) and pad_plain's compartmented-lattice sources (blk_heel_pad_compartmented_lattice, blk_microchamber_macrochamber_layered_pad, blk_septal_strain_stiffening_heel_fat_pad), which reach load-dependent contact area with septa instead of pressure; this card's distinct content is the failure mode plus the diagnostic (pressure as a wear gauge), which none of them carries. USEFUL BORROWED METHOD: the ageing study tracks attachment over a large time frame on animals that cannot regenerate cuticle - a direct template for a printed-pad endurance protocol on our own bricks. No FDM or other print evidence in this seed.
