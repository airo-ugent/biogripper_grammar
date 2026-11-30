---
id: blk_tube_foot_crossed_helical_fibre_sleeve
name: Tube-foot crossed-helical fibre sleeve
organism: Paracentrotus lividus (sea urchin) and Marthasterias glacialis (starfish)
  tube feet
structure: 'The tube-foot wall is a two-sheath fibre composite: an inner sheath of
  longitudinal fibres and an outer sheath of crossed-fibre helical arrays, both collagenous.
  Elsewhere in the same phylum the same tissue class is built as stacked parallel-fibre
  sheets or as three orthogonal-fibre layers, so the ply stack, not the fibre chemistry,
  is the variable part.'
function: It converts internal hydrostatic pressure into either extension or constriction,
  so the foot can probe out, flatten onto a surface and hold there. The dermis of
  the same foot is reversibly mutable, which gives the attached foot a stiffer state
  once it is on the surface and a compliant state for release.
mechanism: 'Ply angle decides what pressure does: longitudinal fibres restrain hoop
  expansion so pressure extends the tube, while crossed outer helices restrain extension
  so pressure constricts it. Putting the two handednesses against each other yields
  a sleeve that is compliant when unloaded and locks down on whatever is inside it
  as pressure rises - a conform-and-hold skin with no latching part. Table 1 codes
  the tube-foot dermis of both species R, so the biological version also retunes its
  own modulus after attachment, which the printed version must get from geometry instead.'
bio_scale_mm:
- 1.0
- 10.0
print_scale_mm:
- 15.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- hydraulic
- passive
parameters:
- name: outer helix ply angle
  min: 20
  max: 70
  unit: deg
  note: proposal; source says only 'crossed-fiber helical arrays' and gives no angle.
    Near 55 deg an isotropic braid neither extends nor constricts
- name: number of plies
  min: 2
  max: 4
  unit: count
  note: 'source: inner longitudinal + outer crossed helical for the tube foot; three
    orthogonal layers for starfish dorsolateral dermis and urchin peristomial membrane'
- name: sleeve length / diameter
  min: 3
  max: 10
  unit: ratio
  note: proposal for a wrapping sleeve over a tool shaft or a finger segment
- name: wall thickness
  min: 1
  max: 3
  unit: mm
  note: proposal; floor is 3-4 perimeter paths at 0.4 mm nozzle so the pressure envelope
    does not rupture
- name: operating pressure
  min: null
  max: null
  unit: kPa
  note: not reported in the fetched text
- name: inner longitudinal-fibre count
  min: 6
  max: 24
  unit: count
  note: proposal for how many run-through strands to print inside the sleeve
references:
- doi: 10.3390/encyclopedia5040185
  arxiv: null
  title: 'Strength in Weakness: The Mutable Collagenous Tissue of Echinoderms'
  year: 2025
  resolved: true
tags:
- wrap
- conform
- lock
- adhere
confidence: 0.55
status: verified
restricted: false
notes: 'Basis is one sentence in Section 4.1 of the review plus two Table 1 rows (tube-foot
  dermis R for both species, ref 55); the review''s own treatment of tube-foot adhesion
  and the water-vascular part is beyond the 20k-character cut. The pressure-to-extension
  reasoning from ply angle is standard hydrostatic-muscle mechanics that I applied,
  not a claim the source makes - flagged as the main doubt on this card. Print as
  a sleeve with internal helical and longitudinal ribs, or a printed flat helical
  strip wound and bonded, and pressurise it to grip a cleaning instrument or a curved
  surface: a media-handling / conforming-pad brick as much as a lock. Overlaps: functionally
  with ''jamming_string'' (pressurised lock to a rigid state), structurally with ''log_spiral''
  (fibre-angled continuum), and it competes with ''pad_plain'' and ''pad_scales''
  for the tip slot. No print evidence of any kind in the seed. bio_scale 1-10 mm is
  my estimate of a tube foot''s diameter-to-length unit (no mm dimension reported);
  print_scale 15-60 mm chosen as a wrapping grip sleeve for a carried instrument.'
provenance:
  query: echinoderm catch connective tissue mechanics
  seed: s017
  source: openalex
  worker: s017
  batch: 1
---

# Tube-foot crossed-helical fibre sleeve

Organism: Paracentrotus lividus (sea urchin) and Marthasterias glacialis (starfish) tube feet.

Structure. The tube-foot wall is a two-sheath fibre composite: an inner sheath of longitudinal fibres and an outer sheath of crossed-fibre helical arrays, both collagenous. Elsewhere in the same phylum the same tissue class is built as stacked parallel-fibre sheets or as three orthogonal-fibre layers, so the ply stack, not the fibre chemistry, is the variable part.

Function. It converts internal hydrostatic pressure into either extension or constriction, so the foot can probe out, flatten onto a surface and hold there. The dermis of the same foot is reversibly mutable, which gives the attached foot a stiffer state once it is on the surface and a compliant state for release.

Mechanism. Ply angle decides what pressure does: longitudinal fibres restrain hoop expansion so pressure extends the tube, while crossed outer helices restrain extension so pressure constricts it. Putting the two handednesses against each other yields a sleeve that is compliant when unloaded and locks down on whatever is inside it as pressure rises - a conform-and-hold skin with no latching part. Table 1 codes the tube-foot dermis of both species R, so the biological version also retunes its own modulus after attachment, which the printed version must get from geometry instead.

Scale: organism 1 to 10 mm; proposed brick 15 to 60 mm.

References:
- Strength in Weakness: The Mutable Collagenous Tissue of Echinoderms (2025), doi:10.3390/encyclopedia5040185

Notes. Basis is one sentence in Section 4.1 of the review plus two Table 1 rows (tube-foot dermis R for both species, ref 55); the review's own treatment of tube-foot adhesion and the water-vascular part is beyond the 20k-character cut. The pressure-to-extension reasoning from ply angle is standard hydrostatic-muscle mechanics that I applied, not a claim the source makes - flagged as the main doubt on this card. Print as a sleeve with internal helical and longitudinal ribs, or a printed flat helical strip wound and bonded, and pressurise it to grip a cleaning instrument or a curved surface: a media-handling / conforming-pad brick as much as a lock. Overlaps: functionally with 'jamming_string' (pressurised lock to a rigid state), structurally with 'log_spiral' (fibre-angled continuum), and it competes with 'pad_plain' and 'pad_scales' for the tip slot. No print evidence of any kind in the seed. bio_scale 1-10 mm is my estimate of a tube foot's diameter-to-length unit (no mm dimension reported); print_scale 15-60 mm chosen as a wrapping grip sleeve for a carried instrument.
