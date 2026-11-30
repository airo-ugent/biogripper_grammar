---
id: blk_midcarpal_dominant_two_row_wrist
name: Midcarpal-dominant two-row wrist
organism: Quadrupedal monkeys (Cercopithecidae and Cebidae, seven species) plus Homo
  sapiens
structure: Two rows of short carpals stacked between forearm and metacarpals, giving
  two joint lines in series - antebrachiocarpal below, midcarpal above - crossed on
  the ulnar side by a fibrocartilaginous partition and, in some taxa, a bony process
  that rides in the notch of the bone across the joint.
function: It swings the hand onto a substrate while body weight or grip force runs
  through the same joint, and it must stay braced in the direction the animal cannot
  yield. Daver reads the kinematic pattern as tracking locomotor hand posture.
mechanism: 'Most of the arc is spent distally: the midcarpal joint contributes roughly
  54-83% of total range in the species studied, so the proximal joint is a short-travel
  conforming bearing rather than a co-equal hinge. In the human the distal row behaves
  as one rigid group during flexion-extension but neither row does during radioulnar
  deviation, where the rows split the motion differently while all bones still move
  synchronously, so the coupling comes from contact geometry rather than from a pinned
  axis. Terminal travel is stopped by hard geometry, as when a radial process projects
  into the scaphoid notch and limits extension.'
bio_scale_mm:
- 25.0
- 45.0
print_scale_mm:
- 45.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
- servo
parameters:
- name: distal_joint_share_of_total_arc
  min: 54
  max: 83
  unit: '%'
  note: midcarpal share of total wrist range, measured on cadaver radiographs at maximum
    deviation and flexion-extension; the design rule is to spend the bigger arc distally
- name: proximal_joint_share_of_total_arc
  min: 17
  max: 46
  unit: '%'
  note: complement of the distal share, derived here rather than reported
- name: rows_in_chain
  min: 2
  max: 2
  unit: rows
  note: two joint lines in series
- name: links_fused_into_distal_plate
  min: 3
  max: 4
  unit: links
  note: the distal row acts as one fixed group in flexion (human data), so print it
    as a single tilting plate; the abstracts give eight carpals and do not split them
    by row
- name: hinge_axis_skew_deg
  min: null
  max: null
  unit: deg
  note: considerable out-of-plane carpal rotation is reported without values, so the
    template needs a skew between the two axes rather than two parallel hinges
- name: stop_rib_height_mm
  min: 1
  max: 3
  unit: mm
  note: my proposal for the printed analogue of a bony process entering a notch to
    end terminal extension
references:
- doi: 10.1111/j.1469-7580.2011.01448.x
  arxiv: null
  title: 'Carpal kinematics in quadrupedal monkeys: towards a better understanding
    of wrist morphology and function'
  year: 2011
  resolved: true
- doi: 10.1002/jor.1100030107
  arxiv: null
  title: 'Kinematic behavior of the human wrist joint: A roentgen-stereophotogrammetric
    analysis'
  year: 1985
  resolved: true
- doi: 10.1002/jor.1100090509
  arxiv: null
  title: Human carpal ligament recruitment and three-dimensional carpal motion
  year: 1991
  resolved: true
tags:
- conform
- wipe
confidence: 0.6
status: verified
restricted: false
notes: 'The one transferable rule is where to put the arc: a printed wiping wrist
  should give the distal joint the larger swing and make the proximal joint a short-travel
  conforming bearing, which also keeps the actuator mass proximal. Cross-source scale
  caution: the 54-83% figure is from monkey wrists, which are smaller than human ones,
  so I carry it as a dimensionless share and take the mm from human carpal volumes
  (Foster 2017''s reported 570-3701 mm^3 per bone, 08.txt:229) - bio_scale_mm is my
  conversion, not a span any source states. Two mechanisms that would otherwise be
  cards here are not citable because the hits file gives them empty abstracts and
  no text file: ''Wrist kinematics after limited intercarpal arthrodesis'' (10.1016/s0363-5023(89)80077-2,
  Garcia-Elias, Cooney, An, Linscheid 1989), where fusing selected carpals trades
  arc for stability - the direct analogue of a printed clamp that locks chosen links
  in a chain, worth fetching for a later batch; and ''Load dependence in carpal kinematics
  during wrist flexion in vivo'' (10.1016/s0268-0033(96)00071-x, Valero-Cuevas and
  Small 1997), which is presumably the in-vivo reason a contact-guided wrist re-centres
  under pressing load - exactly what keeps a pad flush during a wipe stroke. Overlap:
  wrist and dxl_wrist are single-joint plated bricks, so this is a chain-level rule
  rather than a new part; a curator may prefer to merge it into the vertebra/fin_ray
  chain family. No printed version in this seed, so both evidence lists are empty;
  the mechanical argument is that two short hinge lines 20-30 mm apart in one PETG
  body with TPU bushings prints trivially, and the real risk is that an unpinned contact-guided
  coupling cannot hold its slop within FDM tolerance, so the first coupon should be
  the second row alone.'
provenance:
  query: human wrist carpal kinematics
  seed: s147
  source: openalex
  worker: s147
  batch: 1
---

# Midcarpal-dominant two-row wrist

Organism: Quadrupedal monkeys (Cercopithecidae and Cebidae, seven species) plus Homo sapiens.

Structure. Two rows of short carpals stacked between forearm and metacarpals, giving two joint lines in series - antebrachiocarpal below, midcarpal above - crossed on the ulnar side by a fibrocartilaginous partition and, in some taxa, a bony process that rides in the notch of the bone across the joint.

Function. It swings the hand onto a substrate while body weight or grip force runs through the same joint, and it must stay braced in the direction the animal cannot yield. Daver reads the kinematic pattern as tracking locomotor hand posture.

Mechanism. Most of the arc is spent distally: the midcarpal joint contributes roughly 54-83% of total range in the species studied, so the proximal joint is a short-travel conforming bearing rather than a co-equal hinge. In the human the distal row behaves as one rigid group during flexion-extension but neither row does during radioulnar deviation, where the rows split the motion differently while all bones still move synchronously, so the coupling comes from contact geometry rather than from a pinned axis. Terminal travel is stopped by hard geometry, as when a radial process projects into the scaphoid notch and limits extension.

Scale: organism 25 to 45 mm; proposed brick 45 to 90 mm.

References:
- Carpal kinematics in quadrupedal monkeys: towards a better understanding of wrist morphology and function (2011), doi:10.1111/j.1469-7580.2011.01448.x
- Kinematic behavior of the human wrist joint: A roentgen-stereophotogrammetric analysis (1985), doi:10.1002/jor.1100030107
- Human carpal ligament recruitment and three-dimensional carpal motion (1991), doi:10.1002/jor.1100090509

Notes. The one transferable rule is where to put the arc: a printed wiping wrist should give the distal joint the larger swing and make the proximal joint a short-travel conforming bearing, which also keeps the actuator mass proximal. Cross-source scale caution: the 54-83% figure is from monkey wrists, which are smaller than human ones, so I carry it as a dimensionless share and take the mm from human carpal volumes (Foster 2017's reported 570-3701 mm^3 per bone, 08.txt:229) - bio_scale_mm is my conversion, not a span any source states. Two mechanisms that would otherwise be cards here are not citable because the hits file gives them empty abstracts and no text file: 'Wrist kinematics after limited intercarpal arthrodesis' (10.1016/s0363-5023(89)80077-2, Garcia-Elias, Cooney, An, Linscheid 1989), where fusing selected carpals trades arc for stability - the direct analogue of a printed clamp that locks chosen links in a chain, worth fetching for a later batch; and 'Load dependence in carpal kinematics during wrist flexion in vivo' (10.1016/s0268-0033(96)00071-x, Valero-Cuevas and Small 1997), which is presumably the in-vivo reason a contact-guided wrist re-centres under pressing load - exactly what keeps a pad flush during a wipe stroke. Overlap: wrist and dxl_wrist are single-joint plated bricks, so this is a chain-level rule rather than a new part; a curator may prefer to merge it into the vertebra/fin_ray chain family. No printed version in this seed, so both evidence lists are empty; the mechanical argument is that two short hinge lines 20-30 mm apart in one PETG body with TPU bushings prints trivially, and the real risk is that an unpinned contact-guided coupling cannot hold its slop within FDM tolerance, so the first coupon should be the second row alone.
