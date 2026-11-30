---
id: blk_flexor_tendon_drives_claw_and_pad
name: Flexor tendon drives claw and pad
organism: Anolis sagrei (brown anole, Dactyloidae), palmar flexor digitorum longus
  tendon to the distal phalanx and claw sheath
structure: One flexor tendon spans the whole digit and runs to the distal phalanx
  that bears the claw, so the hook is the terminal stiff element on the tendon line
  while the subdigital pad lies on the same phalanges; flexion of that single tendon
  both protracts the claw tip and presses the pad down onto the surface.
function: It gives the lizard one actuator for two attachment modes, grip on rough
  by the claw and adhesion on smooth by the pad. Cutting the claw off at the pad margin
  (complete removal) severs that tendon and cost clinging performance heavily, whereas
  cutting every claw back to half its length - leaving the tendon intact - produced
  no significant change in clinging force on smooth substrates.
mechanism: 'Tendon tension flexes the distal phalanx, driving the curved tip into
  asperities (or into a soft layer''s backing) while the same pull preloads the pad,
  and pad adhesion scales with that preload through contact fraction. Because claw
  and pad share the drive, claw geometry and pad loading are only weakly coupled -
  measured clinging was 0.82 N intact versus 0.60 N clipped for a 4.55 g animal (difference
  not significant), while the substrate itself mattered: 0.84 N on glass versus 0.59
  N on acetate, consistent with the higher surface energy of glass. For a brick this
  means a single tendon pull can switch a fingertip between frictional-adhesive and
  interlocking engagement without a second actuator.'
bio_scale_mm:
- 4.0
- 12.0
print_scale_mm:
- 35.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
- host_jaw
parameters:
- name: tendon pull (distal phalanx flexion travel)
  min: 1
  max: 5
  unit: mm
  note: proposed for a printed fingertip; the source reports anatomy and forces, not
    excursion
- name: claw tip protrusion at full pull
  min: 1
  max: 4
  unit: mm
  note: how far the hard spigot clears the pad face when the tendon is loaded
- name: pad preload from the same pull
  min: 0.2
  max: 2
  unit: N
  note: adhesive force rises with preload through contact fraction (invoked in Garner
    2017); value proposed
- name: fraction of claw length sacrificial
  min: 0.5
  max: 1.0
  unit: ratio
  note: half of every claw could be removed without detectable loss on smooth substrates,
    so the tip is a wear/engagement allowance
- name: specific clinging force
  min: 0.1
  max: 0.2
  unit: N per g body mass
  note: 0.82 N from a 4.55 g anole - the load anchor for scaling a printed tip to
    a gripper mass
- name: test pull speed
  min: 40
  max: 60
  unit: mm per s
  note: feet were dragged at about 5 cm/s, three pulls per substrate, in the reported
    rig
references:
- doi: 10.13128/acta_herpetol-20572
  arxiv: null
  title: Brown anole (Anolis sagrei) adhesive forces remain unaffected by partial
    claw clipping
  year: 2017
  resolved: true
- doi: 10.1093/icb/icz027
  arxiv: null
  title: 'Attachment beyond the adhesive system: the contribution of claws in gecko
    clinging and locomotion.'
  year: 2019
  resolved: true
tags:
- adhere
- lock
- grasp
- conform
- stiffen
confidence: 0.6
status: verified
restricted: false
notes: 'The brick value is actuation economy: one tendon line gives both a pad preload
  and a hook deployment, which suits a single-motor printed fingertip. OVERLAP: same
  abstraction as blk_unguitractor_tendon_claw_pad_coupling (Coreus marginatus, insect)
  and blk_unguitractor_plate_claw_pull_lock, and it borders blk_cat_paw_claw_and_pad_climbing_grip;
  the addition is a squamate tendon anatomy with a quantitative null result, plus
  the glass-versus-acetate substrate-energy control (0.84 vs 0.59 N). CAUTION on reading
  it too strongly: the claw-state effect was not significant, so this card supports
  ''claw geometry is not load-bearing for pad adhesion on smooth surfaces'' rather
  than any positive claim. I did not cite Bloch and Irschick 2005 (10.1670/97-04n)
  or Zani 2000 because the seed hits carry empty abstracts for them, even though their
  results are discussed inside the text I read. bio_scale_mm [4,12] mm (anole digit,
  4.55 g animal) and print_scale_mm [35,70] mm are scout estimates. Nothing printed
  in this source; the fetched paper contains no instructions.'
provenance:
  query: lizard claw clinging rough
  seed: b029
  source: s2
  worker: b029
  batch: 3
---

# Flexor tendon drives claw and pad

Organism: Anolis sagrei (brown anole, Dactyloidae), palmar flexor digitorum longus tendon to the distal phalanx and claw sheath.

Structure. One flexor tendon spans the whole digit and runs to the distal phalanx that bears the claw, so the hook is the terminal stiff element on the tendon line while the subdigital pad lies on the same phalanges; flexion of that single tendon both protracts the claw tip and presses the pad down onto the surface.

Function. It gives the lizard one actuator for two attachment modes, grip on rough by the claw and adhesion on smooth by the pad. Cutting the claw off at the pad margin (complete removal) severs that tendon and cost clinging performance heavily, whereas cutting every claw back to half its length - leaving the tendon intact - produced no significant change in clinging force on smooth substrates.

Mechanism. Tendon tension flexes the distal phalanx, driving the curved tip into asperities (or into a soft layer's backing) while the same pull preloads the pad, and pad adhesion scales with that preload through contact fraction. Because claw and pad share the drive, claw geometry and pad loading are only weakly coupled - measured clinging was 0.82 N intact versus 0.60 N clipped for a 4.55 g animal (difference not significant), while the substrate itself mattered: 0.84 N on glass versus 0.59 N on acetate, consistent with the higher surface energy of glass. For a brick this means a single tendon pull can switch a fingertip between frictional-adhesive and interlocking engagement without a second actuator.

Scale: organism 4 to 12 mm; proposed brick 35 to 70 mm.

References:
- Brown anole (Anolis sagrei) adhesive forces remain unaffected by partial claw clipping (2017), doi:10.13128/acta_herpetol-20572
- Attachment beyond the adhesive system: the contribution of claws in gecko clinging and locomotion. (2019), doi:10.1093/icb/icz027

Notes. The brick value is actuation economy: one tendon line gives both a pad preload and a hook deployment, which suits a single-motor printed fingertip. OVERLAP: same abstraction as blk_unguitractor_tendon_claw_pad_coupling (Coreus marginatus, insect) and blk_unguitractor_plate_claw_pull_lock, and it borders blk_cat_paw_claw_and_pad_climbing_grip; the addition is a squamate tendon anatomy with a quantitative null result, plus the glass-versus-acetate substrate-energy control (0.84 vs 0.59 N). CAUTION on reading it too strongly: the claw-state effect was not significant, so this card supports 'claw geometry is not load-bearing for pad adhesion on smooth surfaces' rather than any positive claim. I did not cite Bloch and Irschick 2005 (10.1670/97-04n) or Zani 2000 because the seed hits carry empty abstracts for them, even though their results are discussed inside the text I read. bio_scale_mm [4,12] mm (anole digit, 4.55 g animal) and print_scale_mm [35,70] mm are scout estimates. Nothing printed in this source; the fetched paper contains no instructions.
