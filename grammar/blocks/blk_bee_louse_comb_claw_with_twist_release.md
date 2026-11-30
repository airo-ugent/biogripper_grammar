---
id: blk_bee_louse_comb_claw_with_twist_release
name: Bee louse comb claw with twist release
organism: 'Braula coeca (bee louse, Diptera: Braulidae), broadened comb-toothed tarsal
  claw and tarsal chain'
structure: The claws are strongly broadened and split into a high number of comb-like
  teeth whose dimensions match the diameter of the honeybee's body setae. The tarsal
  chain that carries them is stabilised by lateral stoppers that limit over-flexion.
function: Gives a tiny wingless fly a secure grip on the fine hairy coat of Apis mellifera
  - detachment is fatal - while still allowing rapid movement through the coat and
  fast release when needed.
mechanism: 'The interstices between the tooth-like spines collect several hairs at
  once; when the louse is pulled, those hairs slip towards the narrow gap between
  the spines and the bundle jams there, so the grip grows with load and is spread
  over many fibres instead of one catch point. Release is not by peeling: the lateral
  stoppers forbid the over-flexion used for gripping, but twisting the tarsal chain
  torsionally opens the comb, so capture is directional and detachment is a single
  fast rotation.'
bio_scale_mm:
- 0.1
- 0.4
print_scale_mm:
- 15.0
- 35.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- other
parameters:
- name: teeth_per_claw
  min: 6
  max: 20
  unit: count
  note: 'source: ''a high number of comb-like teeth'', no count given; proposed printable
    span'
- name: tooth_pitch_mm
  min: 0.8
  max: 2.5
  unit: mm
  note: must match the fibre diameter being captured; single microfibre (10-30 um)
    is unprintable, a microfibre tow (0.3-0.8 mm) or terry loop (2-4 mm) is the printed
    analogue
- name: interstice_aperture_mm
  min: 0.5
  max: 2.0
  unit: mm
  note: narrow end of the gap the hair slips into; 0.5 mm is near the TPU feature
    floor; proposed
- name: aperture_taper_ratio
  min: 0.3
  max: 0.8
  unit: '-'
  note: narrow / wide aperture; the load-jamming effect depends on it being below
    1; proposed
- name: claw_breadth_mm
  min: 3
  max: 8
  unit: mm
  note: 'source: claws strongly broadened (a wide comb face collecting many fibres);
    absolute value not reported'
- name: torsion_release_angle_deg
  min: 30
  max: 90
  unit: deg
  note: 'source: fast detachment by tarsal-chain torsion; the twist a host_jaw or
    wrist roll must supply to shed the load; proposed'
- name: protrusion_mm
  min: 1.5
  max: 4
  unit: mm
  note: proposed, compatible with pad_microspine protrusion 1.5-6 mm
- name: pad_length_mm
  min: 15
  max: 35
  unit: mm
  note: proposed fingertip pad
references:
- doi: 10.1111/phen.12378
  arxiv: null
  title: The exceptional attachment ability of the ectoparasitic bee louse Braula
    coeca (Diptera, Braulidae) on the honeybee
  year: 2021
  resolved: true
- doi: 10.1242/jeb.183897
  arxiv: null
  title: Colossal triple-bladed claw latches swift louse flies to feathers
  year: 2018
  resolved: true
tags:
- adhere
- capture
- lock
- brush
confidence: 0.5
status: verified
restricted: false
notes: 'OVERLAP: pad_microspine (hinged microspine array, independently sprung hook
  cassette) for the hook-array idea; this card adds (i) multi-fibre capture in a tapered
  interstice with load-dependent jamming and (ii) a torsional release path, which
  the existing hooks do not carry, plus the design rule that tooth pitch must be matched
  to the substrate fibre diameter. Pair with the snap-hook card: this one is many
  small teeth, that one is one big ring. FDM EVIDENCE: none - abstract only (no text_file
  for this hit), microscopy (SEM/CLSM), histology and high-speed video plus direct
  force measurement; nothing printed. MEASURED VALUES: average safety factor (attachment
  force per body weight) around 1130 in contact with the host, from direct attachment-force
  measurements; no absolute force in newtons, no peel force on fabric, no tooth dimensions
  in the abstract. Bio scale 0.1-0.4 mm is my estimate for a ~2 mm phoretic fly''s
  claw (not reported). Confidence 0.5 because the sub-millimetre tooth pitch that
  makes the mechanism work sits right at the FDM resolution limit - at print scale
  the brick works on fibre bundles and loops, not on single fibres. No embedded instructions
  in this record.'
provenance:
  query: louse fly claws hair attachment
  seed: h013
  source: openalex
  worker: h013
  batch: 4
---

# Bee louse comb claw with twist release

Organism: Braula coeca (bee louse, Diptera: Braulidae), broadened comb-toothed tarsal claw and tarsal chain.

Structure. The claws are strongly broadened and split into a high number of comb-like teeth whose dimensions match the diameter of the honeybee's body setae. The tarsal chain that carries them is stabilised by lateral stoppers that limit over-flexion.

Function. Gives a tiny wingless fly a secure grip on the fine hairy coat of Apis mellifera - detachment is fatal - while still allowing rapid movement through the coat and fast release when needed.

Mechanism. The interstices between the tooth-like spines collect several hairs at once; when the louse is pulled, those hairs slip towards the narrow gap between the spines and the bundle jams there, so the grip grows with load and is spread over many fibres instead of one catch point. Release is not by peeling: the lateral stoppers forbid the over-flexion used for gripping, but twisting the tarsal chain torsionally opens the comb, so capture is directional and detachment is a single fast rotation.

Scale: organism 0.1 to 0.4 mm; proposed brick 15 to 35 mm.

References:
- The exceptional attachment ability of the ectoparasitic bee louse Braula coeca (Diptera, Braulidae) on the honeybee (2021), doi:10.1111/phen.12378
- Colossal triple-bladed claw latches swift louse flies to feathers (2018), doi:10.1242/jeb.183897

Notes. OVERLAP: pad_microspine (hinged microspine array, independently sprung hook cassette) for the hook-array idea; this card adds (i) multi-fibre capture in a tapered interstice with load-dependent jamming and (ii) a torsional release path, which the existing hooks do not carry, plus the design rule that tooth pitch must be matched to the substrate fibre diameter. Pair with the snap-hook card: this one is many small teeth, that one is one big ring. FDM EVIDENCE: none - abstract only (no text_file for this hit), microscopy (SEM/CLSM), histology and high-speed video plus direct force measurement; nothing printed. MEASURED VALUES: average safety factor (attachment force per body weight) around 1130 in contact with the host, from direct attachment-force measurements; no absolute force in newtons, no peel force on fabric, no tooth dimensions in the abstract. Bio scale 0.1-0.4 mm is my estimate for a ~2 mm phoretic fly's claw (not reported). Confidence 0.5 because the sub-millimetre tooth pitch that makes the mechanism work sits right at the FDM resolution limit - at print scale the brick works on fibre bundles and loops, not on single fibres. No embedded instructions in this record.
