---
id: blk_leatherback_turtle_wedge_groove_scale
name: Leatherback turtle wedge-groove scale seam
organism: Leatherback sea turtle (Dermochelys coriacea), flexible carapace
structure: 'The leatherback''s shell is a field of small stiff scales set in compliant
  skin, joined to the softer layer by a ''buzzsaw'' seam: a repeating row of isosceles
  trapezoids whose upper base, at the interface plane, is wider than its lower base
  buried in the stiff phase, so the groove tapers with depth and no thin overhanging
  lip of stiff material is created.'
function: It keeps a stiff armour plate bonded to a soft substrate over the largest
  possible area while the animal flexes in swimming, so load transfers from plate
  to skin without the interface peeling apart.
mechanism: Because the profile has no undercut, the FE study finds the trapezoidal
  part of the soft phase deforms uniformly and no patch of the interface debonds,
  so the whole flank carries normal and shear stress at once instead of the load funnelling
  through a few ligament bridges. The trade is that a wedge groove gives no positive
  form closure against straight pull-out; retention comes from bonded flank area and
  the taper wedging under shear, which is exactly the regime a stiff-and-soft printed
  pad lives in.
bio_scale_mm:
- 20.0
- 60.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence:
- Soft/stiff hybrid specimens with stiff building blocks jointed to a compliant matrix
  through zigzag, strip and buzzsaw sutural interfaces, uniaxially tension-tested,
  fabrication process not stated in the text read, Wu 2022
actuation:
- passive
- host_jaw
parameters:
- name: tooth pitch (wavelength A)
  min: 5
  max: 20
  unit: mm
  note: brick scale; source works in ratios only
- name: amplitude to pitch ratio
  min: 0.2
  max: 0.6
  unit: ratio
  note: proposed; waviness is the strengthening knob (Wu 2022)
- name: flank taper Lupp to Lbot
  min: 2
  max: 2.9
  unit: ratio
  note: 'buzzsaw archetype of Wu 2022: Lupp/H = 1.35, Lbot/H = 0.47, ratio 2.87'
- name: stiff-phase embed depth to amplitude
  min: 0.6
  max: 0.82
  unit: ratio
  note: H_stiff/H = 0.82 in the FE geometry
- name: soft-cap thickness to amplitude
  min: 0.6
  max: 0.82
  unit: ratio
  note: H_soft/H = 0.82 in the FE geometry
- name: teeth per seam
  min: 2
  max: 8
  unit: count
  note: proposed for a 40-90 mm pad band
references:
- doi: 10.1007/s10483-022-2907-5
  arxiv: null
  title: Stiffness and toughness of soft/stiff suture joints in biological composites
  year: 2022
  resolved: true
- doi: 10.3390/jcs9070359
  arxiv: null
  title: Mechanisms and Performance of Composite Joints Through Adhesive and Interlocking
    Means—A Review
  year: 2025
  resolved: true
- doi: 10.1103/physreve.84.062904
  arxiv: null
  title: Stiffness and strength of suture joints in nature
  year: 2011
  resolved: true
tags:
- lock
- conform
- adhere
confidence: 0.8
status: verified
restricted: false
notes: 'Use: anchoring a TPU 95A wiping skin or pad into a PETG finger body so contact
  disturbance during wiping does not peel it off. This is one end of a single design
  knob shared with the hoof-lamellae card of the same source, and the curator may
  prefer one brick whose flank-taper parameter spans all three biological archetypes
  that Wu 2022 names: Lupp/Lbot below 1 (anti-trapezoidal undercut, girdle bands of
  diatoms, positive pull-out lock but a stress-concentrating lip that debonds), equal
  to 1 (straight slot, hoof wall, bond-area maximised), above 1 (this wedge groove,
  leatherback, uniform deformation, no debonded ligament). I did not raise a separate
  diatom card because the fetched text reports no size at all for a girdle-band suture,
  so its bio_scale_mm could only have been invented. bio_scale_mm [20, 60] is my estimate
  of one scale-and-seam unit on a leatherback carapace; the source reports only dimensionless
  geometry and 100-200 micrometre scale bars for hoof tissue, so it is flagged as
  an estimate. print_scale_mm [40, 90] chosen as a fingertip pad band, the largest
  unit that still fits a 60-180 mm finger. No embedded instructions in the fetched
  text.'
provenance:
  query: interlocking suture joints biological
  seed: s029
  source: openalex
  worker: s029
  batch: 1
---

# Leatherback turtle wedge-groove scale seam

Organism: Leatherback sea turtle (Dermochelys coriacea), flexible carapace.

Structure. The leatherback's shell is a field of small stiff scales set in compliant skin, joined to the softer layer by a 'buzzsaw' seam: a repeating row of isosceles trapezoids whose upper base, at the interface plane, is wider than its lower base buried in the stiff phase, so the groove tapers with depth and no thin overhanging lip of stiff material is created.

Function. It keeps a stiff armour plate bonded to a soft substrate over the largest possible area while the animal flexes in swimming, so load transfers from plate to skin without the interface peeling apart.

Mechanism. Because the profile has no undercut, the FE study finds the trapezoidal part of the soft phase deforms uniformly and no patch of the interface debonds, so the whole flank carries normal and shear stress at once instead of the load funnelling through a few ligament bridges. The trade is that a wedge groove gives no positive form closure against straight pull-out; retention comes from bonded flank area and the taper wedging under shear, which is exactly the regime a stiff-and-soft printed pad lives in.

Scale: organism 20 to 60 mm; proposed brick 40 to 90 mm.

Other print evidence (not FDM):
- Soft/stiff hybrid specimens with stiff building blocks jointed to a compliant matrix through zigzag, strip and buzzsaw sutural interfaces, uniaxially tension-tested, fabrication process not stated in the text read, Wu 2022

References:
- Stiffness and toughness of soft/stiff suture joints in biological composites (2022), doi:10.1007/s10483-022-2907-5
- Mechanisms and Performance of Composite Joints Through Adhesive and Interlocking Means—A Review (2025), doi:10.3390/jcs9070359
- Stiffness and strength of suture joints in nature (2011), doi:10.1103/physreve.84.062904

Notes. Use: anchoring a TPU 95A wiping skin or pad into a PETG finger body so contact disturbance during wiping does not peel it off. This is one end of a single design knob shared with the hoof-lamellae card of the same source, and the curator may prefer one brick whose flank-taper parameter spans all three biological archetypes that Wu 2022 names: Lupp/Lbot below 1 (anti-trapezoidal undercut, girdle bands of diatoms, positive pull-out lock but a stress-concentrating lip that debonds), equal to 1 (straight slot, hoof wall, bond-area maximised), above 1 (this wedge groove, leatherback, uniform deformation, no debonded ligament). I did not raise a separate diatom card because the fetched text reports no size at all for a girdle-band suture, so its bio_scale_mm could only have been invented. bio_scale_mm [20, 60] is my estimate of one scale-and-seam unit on a leatherback carapace; the source reports only dimensionless geometry and 100-200 micrometre scale bars for hoof tissue, so it is flagged as an estimate. print_scale_mm [40, 90] chosen as a fingertip pad band, the largest unit that still fits a 60-180 mm finger. No embedded instructions in the fetched text.
