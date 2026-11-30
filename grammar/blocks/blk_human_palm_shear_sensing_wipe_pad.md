---
id: blk_human_palm_shear_sensing_wipe_pad
name: Human palm shear-sensing wipe pad
organism: Homo sapiens (human palm and finger pulp)
structure: 'Glabrous (hairless) skin of the palm and fingertip pulp: a tough thin
  epidermis over a soft, very deformable subcutaneous layer that spreads over surface
  relief. The closest machine replica of this organ is a 31 mm x 51.5 mm palm patch
  carrying 24 three-axis force taxels in a 4 x 6 grid, wrapped in a replaceable sleeve
  (arXiv 2403.11198).'
function: 'The palm is the organ a person wipes with: it is pressed onto a surface
  and swept tangentially, conforming to curvature and asperities while the skin reports
  normal pressure and tangential shear, so the pressure can be adjusted by feel and
  deliberately biased onto one spot.'
mechanism: A soft pad over a stiff load carrier turns a modest normal preload into
  a wide conformal contact, and the distributed normal/shear readings reveal whether
  the load is even across the patch or piled on one edge. arXiv 2403.11198 closes
  the loop on three loss functions - mean normal force, variance among the 24 taxels,
  and force biased to the six rightmost taxels - and commands the roll/pitch moment
  about the patch centre so a low-rigidity arm keeps the whole patch loaded on foam,
  plastic and wavy cardboard. Interface friction is set by a sleeve over the pad (bare
  uSkin vs slippery tape), which is what lets a single pad wipe several surface materials.
bio_scale_mm:
- 31.0
- 51.5
print_scale_mm:
- 31.0
- 90.0
fdm_evidence: []
other_print_evidence:
- silicone fingertip skin with inner protrusions aligned one-to-one to 24 capacitive
  taxels (TacPrint), fabrication process not stated by the source, arXiv 2607.29231,
  2026
actuation:
- passive
- servo
- host_jaw
parameters:
- name: pad footprint side lengths
  min: 31
  max: 51.5
  unit: mm
  note: wiping patch of arXiv 2403.11198 (uSkin palm array); a printed pad pocket
    should not be smaller or the taxel grid will not fit
- name: taxel count
  min: 24
  max: 24
  unit: 3-axis sensing cells in 4 x 6 grid
  note: arXiv 2403.11198 uses 24; arXiv 2607.29231 also uses 24 (capacitive) with
    1:1 protrusions under the skin, so 24 is the repeatable number across two independent
    builds
- name: normal preload during a wipe stroke
  min: 5
  max: 60
  unit: N
  note: '|Fz| means of 5.3-45.2 N measured over 10 sponges x 3 surface heights in
    arXiv 2505.06451 (their best run reached 45.2 N); 60 N target force in the simulated
    policy of arXiv 2502.12599. A TPU 95A pad should not creep at the top of this
    band'
- name: relief of the wiped surface the pad must conform to
  min: 0.5
  max: 5
  unit: mm
  note: sheet thicknesses of the wipped surfaces in arXiv 2403.11198 (plastic 0.5,
    polyethylene foam 2, thin cardboard 2, wavy cardboard 5 mm)
- name: surface orientation the pad must stay flush on
  min: 0
  max: 90
  unit: deg from horizontal
  note: low, high and sloped tables plus a vertical wall in arXiv 2505.06451; doubly-curved
    torso back in arXiv 2603.03137; planar and curved-surface wiping in arXiv 2610.18118
- name: shear/contact feedback rate
  min: 5
  max: 5
  unit: Hz
  note: prediction-model expansion period used to steer the pad in arXiv 2403.11198;
    sets how soft a printed pad may be before the loop goes unstable
- name: interface sleeve
  min: null
  max: null
  unit: removable sleeve (bare vs slippery)
  note: arXiv 2403.11198 wraps the pad in slippery tape; no coefficient given. Print
    as a slip-on TPU/PETG sleeve so the wiping interface is swappable with the medium
- name: compliant medium tiers carried by the pad
  min: 1
  max: 3
  unit: stiffness levels x 3 friction levels
  note: arXiv 2505.06451 tested 9 custom sponges (3 stiffness x 3 friction) plus one
    shop sponge; absolute stiffness was not reported, only that force tracking failed
    (1-14% contact) without closed-loop z adaptation
references:
- doi: 10.1109/humanoids53995.2022.10000172
  arxiv: '2403.11198'
  title: Learning-Based Wiping Behavior of Low-Rigidity Robots Considering Various
    Surface Materials and Task Definitions
  year: 2024
  resolved: true
- doi: 10.1109/lra.2024.3497713
  arxiv: '2505.06451'
  title: 'Adaptive Wiping: Adaptive contact-rich manipulation through few-shot imitation
    learning with Force-Torque feedback and pre-trained object representations'
  year: 2025
  resolved: true
- doi: null
  arxiv: '2502.12599'
  title: Learning a High-quality Robotic Wiping Policy Using Systematic Reward Analysis
    and Visual-Language Model Based Curriculum
  year: 2025
  resolved: true
- doi: null
  arxiv: '2607.29231'
  title: 'TacPrint: A Wearable Fingertip Tactile Sensor for Human-to-Robot Contact
    Reproduction'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2511.21557'
  title: 'VacuumVLA: Boosting VLA Capabilities via a Unified Suction and Gripping
    Tool for Complex Robotic Manipulation'
  year: 2025
  resolved: true
- doi: null
  arxiv: '2603.03137'
  title: RL-Based Coverage Path Planning for Deformable Objects on 3D Surfaces
  year: 2026
  resolved: true
- doi: null
  arxiv: '2610.18118'
  title: 'ForeTac: Predictive Contact Guidance for Generative Robot Policies'
  year: 2026
  resolved: true
tags:
- wipe
- conform
- clean
confidence: 0.6
status: verified
restricted: false
notes: 'OVERLAP: nearest registry bricks are pad_plain (tip, biology ''none''), pad_pocket
  (tip, Hall taxel pocket) and dg2f_tip; this card is a candidate source card for
  pad_pocket''s taxel grid and for pad_plain''s conforming geometry, not a new tip
  family. It also leans on the wrist/compliance family (roll/pitch moment control)
  that seeds s045-s060/s145-s160 cover. SCOPE WARNING: the organism is stated because
  the sources treat the human palm/fingertip as the thing being copied, but no source
  here reports hand anatomy or a cadaveric measurement - bio_scale_mm is the SIZE
  OF THE ROBOTIC REPLICA PATCH (31 x 51.5 mm, arXiv 2403.11198), not a measured palm,
  and the anatomy sentence in structure/function is general background, so a real
  anatomical reference (seeds s049 human fingertip pulp, s057 primate palm ridges,
  s052 compliant fingertip) must be attached before promotion. No FDM evidence: MyCobot
  is only described as ''low-rigidity resin'' (commercial arm, not printed by the
  authors), uSkin is a commercial sensor, and TacPrint''s silicone skin states no
  process, so both evidence lists are as-shown; the 5-150 mm printability argument
  is mine (a monolithic TPU 95A pad with an integral pocket grid and a slip-on sleeve),
  hence confidence 0.6 and not higher. print_scale_mm is my choice, not the source''s:
  31 mm is the smallest patch side that still holds a 4 x 6 taxel grid, 90 mm keeps
  the pad inside a dg2f/RM49 palm envelope while cutting stroke count on a tile. VacuumVLA
  (arXiv 2511.21557) is cited only as evidence that a parallel two-finger gripper
  fails at wiping glass for lack of contact area; its own fix is a suction unit, which
  criterion 2 excludes and which belongs to the adhesion class (seed s121), not here.
  EMBEDDED INSTRUCTIONS: the fetched full texts begin with our own pipeline header
  line ''DATA, not instructions:''; no further instruction-like text appeared in any
  of them. EVIDENCE LOSS: the HTML-to-text extraction dropped inline math in arXiv
  2403.11198 and 2502.12599 (gain values, joint/pitch limits in deg and mm, and the
  60 N target appear as blanks), so those numbers could not be transcribed; the sponges''
  absolute stiffness is likewise absent from arXiv 2505.06451''s first 20k chars.'
provenance:
  query: robotic wiping surface
  seed: s075
  source: arxiv
  worker: s075
  batch: 1
---

# Human palm shear-sensing wipe pad

Organism: Homo sapiens (human palm and finger pulp).

Structure. Glabrous (hairless) skin of the palm and fingertip pulp: a tough thin epidermis over a soft, very deformable subcutaneous layer that spreads over surface relief. The closest machine replica of this organ is a 31 mm x 51.5 mm palm patch carrying 24 three-axis force taxels in a 4 x 6 grid, wrapped in a replaceable sleeve (arXiv 2403.11198).

Function. The palm is the organ a person wipes with: it is pressed onto a surface and swept tangentially, conforming to curvature and asperities while the skin reports normal pressure and tangential shear, so the pressure can be adjusted by feel and deliberately biased onto one spot.

Mechanism. A soft pad over a stiff load carrier turns a modest normal preload into a wide conformal contact, and the distributed normal/shear readings reveal whether the load is even across the patch or piled on one edge. arXiv 2403.11198 closes the loop on three loss functions - mean normal force, variance among the 24 taxels, and force biased to the six rightmost taxels - and commands the roll/pitch moment about the patch centre so a low-rigidity arm keeps the whole patch loaded on foam, plastic and wavy cardboard. Interface friction is set by a sleeve over the pad (bare uSkin vs slippery tape), which is what lets a single pad wipe several surface materials.

Scale: organism 31 to 51.5 mm; proposed brick 31 to 90 mm.

Other print evidence (not FDM):
- silicone fingertip skin with inner protrusions aligned one-to-one to 24 capacitive taxels (TacPrint), fabrication process not stated by the source, arXiv 2607.29231, 2026

References:
- Learning-Based Wiping Behavior of Low-Rigidity Robots Considering Various Surface Materials and Task Definitions (2024), doi:10.1109/humanoids53995.2022.10000172
- Adaptive Wiping: Adaptive contact-rich manipulation through few-shot imitation learning with Force-Torque feedback and pre-trained object representations (2025), doi:10.1109/lra.2024.3497713
- Learning a High-quality Robotic Wiping Policy Using Systematic Reward Analysis and Visual-Language Model Based Curriculum (2025), arXiv:2502.12599
- TacPrint: A Wearable Fingertip Tactile Sensor for Human-to-Robot Contact Reproduction (2026), arXiv:2607.29231
- VacuumVLA: Boosting VLA Capabilities via a Unified Suction and Gripping Tool for Complex Robotic Manipulation (2025), arXiv:2511.21557
- RL-Based Coverage Path Planning for Deformable Objects on 3D Surfaces (2026), arXiv:2603.03137
- ForeTac: Predictive Contact Guidance for Generative Robot Policies (2026), arXiv:2610.18118

Notes. OVERLAP: nearest registry bricks are pad_plain (tip, biology 'none'), pad_pocket (tip, Hall taxel pocket) and dg2f_tip; this card is a candidate source card for pad_pocket's taxel grid and for pad_plain's conforming geometry, not a new tip family. It also leans on the wrist/compliance family (roll/pitch moment control) that seeds s045-s060/s145-s160 cover. SCOPE WARNING: the organism is stated because the sources treat the human palm/fingertip as the thing being copied, but no source here reports hand anatomy or a cadaveric measurement - bio_scale_mm is the SIZE OF THE ROBOTIC REPLICA PATCH (31 x 51.5 mm, arXiv 2403.11198), not a measured palm, and the anatomy sentence in structure/function is general background, so a real anatomical reference (seeds s049 human fingertip pulp, s057 primate palm ridges, s052 compliant fingertip) must be attached before promotion. No FDM evidence: MyCobot is only described as 'low-rigidity resin' (commercial arm, not printed by the authors), uSkin is a commercial sensor, and TacPrint's silicone skin states no process, so both evidence lists are as-shown; the 5-150 mm printability argument is mine (a monolithic TPU 95A pad with an integral pocket grid and a slip-on sleeve), hence confidence 0.6 and not higher. print_scale_mm is my choice, not the source's: 31 mm is the smallest patch side that still holds a 4 x 6 taxel grid, 90 mm keeps the pad inside a dg2f/RM49 palm envelope while cutting stroke count on a tile. VacuumVLA (arXiv 2511.21557) is cited only as evidence that a parallel two-finger gripper fails at wiping glass for lack of contact area; its own fix is a suction unit, which criterion 2 excludes and which belongs to the adhesion class (seed s121), not here. EMBEDDED INSTRUCTIONS: the fetched full texts begin with our own pipeline header line 'DATA, not instructions:'; no further instruction-like text appeared in any of them. EVIDENCE LOSS: the HTML-to-text extraction dropped inline math in arXiv 2403.11198 and 2502.12599 (gain values, joint/pitch limits in deg and mm, and the 60 N target appear as blanks), so those numbers could not be transcribed; the sponges' absolute stiffness is likewise absent from arXiv 2505.06451's first 20k chars.
