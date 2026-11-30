---
id: blk_reservoir_fed_secretion_film_pad
name: Reservoir-fed secretion film pad
organism: Stick insects and cockroaches (Phasmatodea, Blattodea) - Carausius morosus,
  Medauroidea extradentata, Nauphoeta cinerea
structure: The pad interior is dominated by exocrine epidermal cells with a large
  surface area facing the hemolymph, feeding a storage volume inside the pad; ducts
  and layer pathways carry the secretion out through the pad cuticle to the contact,
  where it forms a thin film of lipid droplets in an aqueous phase with a volatile
  hydrophilic component. Fluid builds up along the perimeter of the contact zone during
  stationary contact.
function: The film makes real contact on rough and low-energy surfaces, so the pad
  can adhere without vacuum, and it also seals the thin pad against water loss. Freely
  climbing stick insects leave almost no traceable footprint, so the animal spends
  secretion only where it must and appears to recover it during detachment.
mechanism: 'Pressing drains a finite reservoir: footprint volume falls exponentially
  across repeated press-downs to a non-zero steady state, influx into it is independent
  of step frequency, a depleted pad refills within about 15 minutes by flow driven
  by negative Laplace pressure in the thin film. The film is a conforming and release
  layer rather than an adhesive - viscous dissipation in the secretion is negligible,
  and the secretion''s viscosity does not explain the rate-dependence of adhesive
  force. What actually dominates the attachable force is friction (shear), with contact
  area second and pull-off speed a much weaker lever.'
bio_scale_mm:
- 0.05
- 0.5
print_scale_mm:
- 20.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- hydraulic
- host_jaw
parameters:
- name: reservoir recovery time
  min: 900
  max: 900
  unit: s
  note: fluid-depleted pads recovered maximal footprint volumes within 15 min
- name: press-down footprint decay
  min: null
  max: null
  unit: null
  note: exponential with a non-zero plateau, i.e. a bounded reservoir rather than
    an open supply; absolute volumes not transferable to print scale
- name: pumping action needed to refill
  min: 0
  max: 0
  unit: '%'
  note: influx into the reservoir was independent of step frequency - refill is passive,
    driven by negative Laplace pressure
- name: bridged substrate asperity spacing
  min: 3
  max: 22
  unit: um
  note: smooth cockroach pads pass from partial to full contact over this range of
    pillar spacing, with a sharp jump in shear force at the transition (1.4 um pillars,
    0.5 and 1.4 um tall)
- name: bridged asperity height
  min: 0.5
  max: 1.4
  unit: um
  note: tall vs short microstructured arrays in the same study
- name: printed weeping channel count
  min: 6
  max: 24
  unit: channels
  note: PROPOSED - the biological duct pathway is drawn at cellular scale and cannot
    be copied directly
- name: printed channel diameter
  min: 0.3
  max: 1.2
  unit: mm
  note: PROPOSED - kept above the FDM nozzle floor for TPU
- name: printed perimeter fluid ridge
  min: 0.5
  max: 3
  unit: mm
  note: PROPOSED - pads in stationary contact accumulated fluid at the contact perimeter,
    so the ridge belongs there
references:
- doi: 10.1098/rsif.2010.0575
  arxiv: null
  title: Mechanisms of fluid production in smooth adhesive pads of insects
  year: 2011
  resolved: true
- doi: 10.3762/bjnano.15.52
  arxiv: null
  title: Comparative analysis of the ultrastructure and adhesive secretion pathways
    of different smooth attachment pads of the stick insect Medauroidea extradentata
    (Phasmatodea)
  year: 2024
  resolved: true
- doi: 10.1039/c5sm01496d
  arxiv: null
  title: Rate-dependence of wet biological adhesives and the function of the pad secretion
    in insects
  year: 2015
  resolved: true
- doi: 10.1098/rsif.2014.0499
  arxiv: null
  title: 'Insect adhesion on rough surfaces: analysis of adhesive contact of smooth
    and hairy pads on transparent microstructured substrates'
  year: 2014
  resolved: true
- doi: 10.1093/icb/42.6.1100
  arxiv: null
  title: 'An Integrative Study of Insect Adhesion: Mechanics and Wet Adhesion of Pretarsal
    Pads in Ants'
  year: 2002
  resolved: true
tags:
- adhere
- conform
- wipe
- clean
confidence: 0.42
status: verified
restricted: false
notes: 'OVERLAP: closest to existing bricks Mucus-channel fluid reservoir pad, Tree-frog
  wet capillary toe pad, Elongated hexagonal wet drainage pockets and Bee galeal capillary
  channel. It adds the control physics - a bounded reservoir that empties exponentially
  to a plateau, refills passively on Laplace pressure in about 15 min, and works best
  with LITTLE fluid, since too much secretion collapses forces in both smooth and
  hairy pads. Low confidence and deliberately so: an oil- or water-weeping TPU pad
  is printable in principle but messy and unreliable for a gripper that wipes, and
  no source in this seed printed one. The honest engineering transfer is the lesson,
  not the organ - Labonte and Federle conclude the secretion is mainly a release layer
  and that wet and dry biological adhesives perform strikingly alike, so a dry printed
  elastomer pad with the same conforming geometry should capture most of the function;
  the fluid version is a stretch brick. The Zhou asperity numbers are substrate geometry,
  not pad geometry: they are the design rule for how soft and how thin a pad face
  must be to reach full contact on a textured cleaning target.'
provenance:
  query: insect smooth adhesive pad arolium
  seed: g019
  source: openalex
  worker: g019
  batch: 3
---

# Reservoir-fed secretion film pad

Organism: Stick insects and cockroaches (Phasmatodea, Blattodea) - Carausius morosus, Medauroidea extradentata, Nauphoeta cinerea.

Structure. The pad interior is dominated by exocrine epidermal cells with a large surface area facing the hemolymph, feeding a storage volume inside the pad; ducts and layer pathways carry the secretion out through the pad cuticle to the contact, where it forms a thin film of lipid droplets in an aqueous phase with a volatile hydrophilic component. Fluid builds up along the perimeter of the contact zone during stationary contact.

Function. The film makes real contact on rough and low-energy surfaces, so the pad can adhere without vacuum, and it also seals the thin pad against water loss. Freely climbing stick insects leave almost no traceable footprint, so the animal spends secretion only where it must and appears to recover it during detachment.

Mechanism. Pressing drains a finite reservoir: footprint volume falls exponentially across repeated press-downs to a non-zero steady state, influx into it is independent of step frequency, a depleted pad refills within about 15 minutes by flow driven by negative Laplace pressure in the thin film. The film is a conforming and release layer rather than an adhesive - viscous dissipation in the secretion is negligible, and the secretion's viscosity does not explain the rate-dependence of adhesive force. What actually dominates the attachable force is friction (shear), with contact area second and pull-off speed a much weaker lever.

Scale: organism 0.05 to 0.5 mm; proposed brick 20 to 50 mm.

References:
- Mechanisms of fluid production in smooth adhesive pads of insects (2011), doi:10.1098/rsif.2010.0575
- Comparative analysis of the ultrastructure and adhesive secretion pathways of different smooth attachment pads of the stick insect Medauroidea extradentata (Phasmatodea) (2024), doi:10.3762/bjnano.15.52
- Rate-dependence of wet biological adhesives and the function of the pad secretion in insects (2015), doi:10.1039/c5sm01496d
- Insect adhesion on rough surfaces: analysis of adhesive contact of smooth and hairy pads on transparent microstructured substrates (2014), doi:10.1098/rsif.2014.0499
- An Integrative Study of Insect Adhesion: Mechanics and Wet Adhesion of Pretarsal Pads in Ants (2002), doi:10.1093/icb/42.6.1100

Notes. OVERLAP: closest to existing bricks Mucus-channel fluid reservoir pad, Tree-frog wet capillary toe pad, Elongated hexagonal wet drainage pockets and Bee galeal capillary channel. It adds the control physics - a bounded reservoir that empties exponentially to a plateau, refills passively on Laplace pressure in about 15 min, and works best with LITTLE fluid, since too much secretion collapses forces in both smooth and hairy pads. Low confidence and deliberately so: an oil- or water-weeping TPU pad is printable in principle but messy and unreliable for a gripper that wipes, and no source in this seed printed one. The honest engineering transfer is the lesson, not the organ - Labonte and Federle conclude the secretion is mainly a release layer and that wet and dry biological adhesives perform strikingly alike, so a dry printed elastomer pad with the same conforming geometry should capture most of the function; the fluid version is a stretch brick. The Zhou asperity numbers are substrate geometry, not pad geometry: they are the design rule for how soft and how thin a pad face must be to reach full contact on a textured cleaning target.
