---
id: blk_janus_lce_coiling_filament
name: Janus LCE coiling filament
organism: synthetic filament inspired by plant tendrils, octopus tentacles and elephant
  trunks (no single organism)
structure: 'A roughly 1 mm diameter elastomer filament whose circular section is split
  into two half-discs by a sharp internal interface: an active liquid-crystal-elastomer
  half and a soft passive acrylate-elastomer half. The interface normal rotates helically
  along the length because the two-channel nozzle is spun while it moves, and the
  mesogens lie along that helix.'
function: 'It is the printed realisation of tendril coiling: heated above the nematic-to-isotropic
  transition, the active half contracts by about a third while the passive half barely
  changes, so the filament bends, twists, coils into a helix or forms a toroidal coil,
  and reversibly returns on cooling. The authors show active filters and grippers
  that manipulate several objects at once, plus sinusoidal-filament lattices that
  contract, expand or move out of plane.'
mechanism: Bending and twisting are set independently at every cross-section by the
  natural curvature-twist vector k(s), which is controlled by the active-to-passive
  material ratio and by the nozzle rotation rate, so the design variable is geometry
  of the internal interface rather than an external mould. Uniaxial contraction converts
  best into torsion when the director sits near 45 deg to the axis, which happens
  at a dimensionless rotation rate of 1; slower rotation gives bending-dominated coils
  that shorten the end-to-end length to about a fifth, faster rotation brings bending
  back. A ~50-fold modulus contrast between the two halves amplifies curvature, and
  covalent bonding between the acrylate inks (90 deg peel peak 1289 +/- 334 N/m, cohesive
  failure of the passive side) means no delamination even at high curvature over 100
  cycles between 25 and 175 C.
bio_scale_mm:
- 1.0
- 100.0
print_scale_mm:
- 1.0
- 100.0
fdm_evidence: []
other_print_evidence:
- Janus active-passive filaments and sinusoidal-filament lattices, oligomeric LCE
  ink plus passive acrylate elastomer ink, co-extruded by rotational multimaterial
  3D printing (custom two semi-circular-channel nozzle, total diameter 1 mm, printed
  at 25 C, UV-cured), Abdelrahman et al. 2026
- grippers and active filters fabricated from the same thermally coiling printed filaments,
  Abdelrahman et al. 2026
actuation:
- other
- passive
- pneumatic
parameters:
- name: filament cross-section diameter
  min: 1
  max: 1
  unit: mm
  note: total nozzle diameter 1 mm split into two semi-circular channels
- name: active fraction of cross-section
  min: 50
  max: 50
  unit: '%'
  note: Janus half-active section as printed; the authors state the active-to-passive
    ratio is a free control alongside nozzle rotation
- name: natural curvature when actuated
  min: 0.13
  max: 0.59
  unit: mm^-1
  note: measured 0.13 +/- 0.02 to 0.59 +/- 0.04; i.e. bent radius about 7.7 mm down
    to 1.7 mm
- name: print speed
  min: 0.25
  max: 3.0
  unit: mm s^-1
  note: sets extrusion shear; mesogen order parameter rises 0.150 to 0.230 across
    this range, and with it the curvature
- name: helical director angle
  min: 0
  max: 90
  unit: deg
  note: 45 deg at dimensionless rotation rate 1 optimises contraction-to-twist conversion
- name: dimensionless nozzle rotation rate
  min: 0.06
  max: 2
  unit: '-'
  note: 0 = straight Janus filament that only bends; 0.06 = tightest coil; 0.25 =
    toroidal coils; 1 = twist-dominated helix; 2 = bending re-emerges
- name: normalised length when hot
  min: 0.67
  max: 1.03
  unit: '-'
  note: pure active filament 0.67 +/- 0.02 and pure passive 1.03 +/- 0.02 at 150 C;
    composite filament end-to-end shortens to 0.22 +/- 0.01 at rotation rate 0.06
- name: active-to-passive modulus ratio
  min: 50
  max: 50
  unit: '-'
  note: 29.67 +/- 2.55 MPa LCE vs 0.57 +/- 0.07 MPa passive at 25 C; larger ratio
    gives larger bending
references:
- doi: null
  arxiv: '2603.04694'
  title: Rotational 3D printing of active-passive filaments and lattices with programmable
    shape morphing
  year: 2026
  resolved: true
tags:
- grasp
- wrap
- conform
- reach
confidence: 0.45
status: verified
restricted: false
notes: 'Key caveat, stated so nobody misfiles it: the paper says ''filament'' constantly
  but the process is NOT fused-filament fabrication - it is rotational multimaterial
  direct-ink co-extrusion of uncured acrylate/LCE inks at 25 C with UV curing, so
  it lives only in other_print_evidence and fdm_evidence is empty. This is the most
  quantitative card of the seed (curvatures, angles, modulus ratio, speeds) and is
  included as the printed realisation of cards 1 and 2, which is why its bio_scale_mm
  [1,100] is the tendril/tentacle scale it imitates rather than anything the paper
  measured. What transfers to FDM: the ENCODING rule (a helically rotating bimaterial
  interface, or in single-extrusion terms a helically varying soft/hard or full/hollow
  infill pattern, with the resulting curvature radius in the 2-8 mm range), and the
  interface-strength target for a TPU/hard filament bimaterial print. What does not
  transfer: LCE thermal actuation (needs heating to 150-175 C, far above TPU service
  temperature), hence confidence 0.45 and a passive or tendon-driven reading of the
  brick; a TPU version would be a pre-coiled shape held by its own residual curvature,
  not a thermally cycling one. OVERLAP: strongest with blk_log_spiral (continuum soft
  arm), and it is a competing way to build blk_taper''s segments; its reversible coil
  also reads as a stiffness-switching element (a helix that tensions locks the wrap),
  left out of the tags because the paper does not claim locking. The paper also cites
  LCE reversible actuation for at least 1e6 cycles, but that is a reference inside
  it, not something I read, so it is not in references. No embedded instructions found
  in the fetched text; the file is truncated at 20k characters mid-sentence, so gripper
  dimensions and cycle counts beyond the 100 shown are unknown.'
provenance:
  query: tendril robot
  seed: s009
  source: arxiv
  worker: s009
  batch: 1
---

# Janus LCE coiling filament

Organism: synthetic filament inspired by plant tendrils, octopus tentacles and elephant trunks (no single organism).

Structure. A roughly 1 mm diameter elastomer filament whose circular section is split into two half-discs by a sharp internal interface: an active liquid-crystal-elastomer half and a soft passive acrylate-elastomer half. The interface normal rotates helically along the length because the two-channel nozzle is spun while it moves, and the mesogens lie along that helix.

Function. It is the printed realisation of tendril coiling: heated above the nematic-to-isotropic transition, the active half contracts by about a third while the passive half barely changes, so the filament bends, twists, coils into a helix or forms a toroidal coil, and reversibly returns on cooling. The authors show active filters and grippers that manipulate several objects at once, plus sinusoidal-filament lattices that contract, expand or move out of plane.

Mechanism. Bending and twisting are set independently at every cross-section by the natural curvature-twist vector k(s), which is controlled by the active-to-passive material ratio and by the nozzle rotation rate, so the design variable is geometry of the internal interface rather than an external mould. Uniaxial contraction converts best into torsion when the director sits near 45 deg to the axis, which happens at a dimensionless rotation rate of 1; slower rotation gives bending-dominated coils that shorten the end-to-end length to about a fifth, faster rotation brings bending back. A ~50-fold modulus contrast between the two halves amplifies curvature, and covalent bonding between the acrylate inks (90 deg peel peak 1289 +/- 334 N/m, cohesive failure of the passive side) means no delamination even at high curvature over 100 cycles between 25 and 175 C.

Scale: organism 1 to 100 mm; proposed brick 1 to 100 mm.

Other print evidence (not FDM):
- Janus active-passive filaments and sinusoidal-filament lattices, oligomeric LCE ink plus passive acrylate elastomer ink, co-extruded by rotational multimaterial 3D printing (custom two semi-circular-channel nozzle, total diameter 1 mm, printed at 25 C, UV-cured), Abdelrahman et al. 2026
- grippers and active filters fabricated from the same thermally coiling printed filaments, Abdelrahman et al. 2026

References:
- Rotational 3D printing of active-passive filaments and lattices with programmable shape morphing (2026), arXiv:2603.04694

Notes. Key caveat, stated so nobody misfiles it: the paper says 'filament' constantly but the process is NOT fused-filament fabrication - it is rotational multimaterial direct-ink co-extrusion of uncured acrylate/LCE inks at 25 C with UV curing, so it lives only in other_print_evidence and fdm_evidence is empty. This is the most quantitative card of the seed (curvatures, angles, modulus ratio, speeds) and is included as the printed realisation of cards 1 and 2, which is why its bio_scale_mm [1,100] is the tendril/tentacle scale it imitates rather than anything the paper measured. What transfers to FDM: the ENCODING rule (a helically rotating bimaterial interface, or in single-extrusion terms a helically varying soft/hard or full/hollow infill pattern, with the resulting curvature radius in the 2-8 mm range), and the interface-strength target for a TPU/hard filament bimaterial print. What does not transfer: LCE thermal actuation (needs heating to 150-175 C, far above TPU service temperature), hence confidence 0.45 and a passive or tendon-driven reading of the brick; a TPU version would be a pre-coiled shape held by its own residual curvature, not a thermally cycling one. OVERLAP: strongest with blk_log_spiral (continuum soft arm), and it is a competing way to build blk_taper's segments; its reversible coil also reads as a stiffness-switching element (a helix that tensions locks the wrap), left out of the tags because the paper does not claim locking. The paper also cites LCE reversible actuation for at least 1e6 cycles, but that is a reference inside it, not something I read, so it is not in references. No embedded instructions found in the fetched text; the file is truncated at 20k characters mid-sentence, so gripper dimensions and cycle counts beyond the 100 shown are unknown.
