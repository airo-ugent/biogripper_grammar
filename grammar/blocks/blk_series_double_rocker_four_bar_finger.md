---
id: blk_series_double_rocker_four_bar_finger
name: Series double-rocker four-bar finger chain
organism: 'Homo sapiens (adult finger chain: metacarpophalangeal, proximal and distal
  interphalangeal joints; the thumb has no intermediate phalanx)'
structure: 'A printed finger in which three planar double-rocker four-bars sit in
  series between a palm-mounted actuator frame and the proximal, intermediate and
  distal phalanges, each joint a pinned revolute pair with an integral stopper block.
  Segment lengths are the adult bone lengths the design copies: 39.6 mm proximal,
  24.0 mm intermediate, 23.25 mm distal, and the whole finger lifts off the palm frame
  as a detachable module.'
function: 'No animal uses it: this is the skeleton of a trans-radial prosthetic hand,
  whose job is to curl a three-joint finger from one actuator per finger instead of
  one per joint, staying inside the human flexion envelope while a broken finger can
  be swapped on the palm. For a gripper the same part is a rigid load-bearing spine
  that places a tip pad at a known posture.'
mechanism: Both grounded links of each four-bar are rockers, so an input rotation
  is mapped onto a fixed output rotation and the next phalanx follows by geometry;
  the paper's argument for bars over cables is that wire stretch and shape change
  made the range of motion inaccurate. Because the joints are hard-coupled the finger
  traces one curl path whatever it touches, and printed stoppers, not motor control,
  set the extension and flexion limits.
bio_scale_mm:
- 62.9
- 86.9
print_scale_mm:
- 60.0
- 90.0
fdm_evidence: []
other_print_evidence:
- five-finger prosthetic hand skeleton with four-bar-linkage fingers, ABS printed
  on a UPBOX+ machine and load tested to 1.6 kg; the paper says only 3D printing technology,
  not FDM or filament, Abdul Wahit 2020
actuation:
- servo
- passive
parameters:
- name: proximal_phalanx_len
  min: 39.6
  max: 39.6
  unit: mm
  note: source Table 2; adult human bone lengths used directly as the printed dimensions,
    so the brick is hand-sized by construction
- name: intermediate_phalanx_len
  min: 24.0
  max: 24.0
  unit: mm
  note: Table 2; the thumb omits this segment, so a two-phalanx brick drops one four-bar
- name: distal_phalanx_len
  min: 23.25
  max: 23.25
  unit: mm
  note: Table 2, identical in thumb and long fingers - the natural length for a fingertip-pad
    segment
- name: joint_flexion_limit
  min: 85
  max: 105
  unit: deg
  note: Table 3 gives 85, 90 and 105 deg across DIP, PIP and MCP; the extracted text
    of that table lost its row order, so treat the set of stopper limits as the datum,
    not the joint pairing
- name: four_bars_per_finger
  min: 3
  max: 3
  unit: count
  note: 'three double-rockers in series: actuator frame to proximal to intermediate
    to distal phalanx'
- name: dof_per_finger
  min: 1
  max: 1
  unit: count
  note: abduction and adduction are deliberately excluded, which is what makes the
    joints dependent and the finger one-input
- name: static_load_capacity
  min: 1.6
  max: 1.6
  unit: kg
  note: same limit in the static simulation and the real load test on the printed
    ABS structure - the payload figure for a linkage spine
- name: motion_fidelity_to_cad
  min: 70
  max: 98
  unit: '%'
  note: measured printed motion against the CAD range of motion; the spread is printed
    pin-joint play, so a template should carry clearance as an explicit parameter
references:
- doi: 10.3390/s20154174
  arxiv: null
  title: 3D Printed Robot Hand Structure Using Four-Bar Linkage Mechanism for Prosthetic
    Application
  year: 2020
  resolved: true
tags:
- grasp
- wrap
- lock
confidence: 0.85
status: verified
restricted: false
notes: 'OVERLAP: a variant of blk_single_dof_four_bar_finger_linkage (same human MCP-IP
  chain replaced by rigid bars, which already cites Bustamante 2018), kept because
  it adds what that card lacks: a built and load-tested print, the series double-rocker
  topology, the segment lengths it copies, and two features the library has no printed
  reference for - an integral joint stopper (compare the biological end-stop cards
  Elbow olecranon bony end-stop and Palmar plate extension end-stop) and a detachable
  finger root for the finger_root brick. Also overlaps the parked blk_single_servo_linkage_coupled_finger,
  with this honest caveat: this hand is NOT single-servo, it puts one actuator per
  finger (five in the palm) and only the joints within a finger are coupled. PROCESS:
  the print sits in other_print_evidence on purpose - the paper names only 3D printing
  technology (UPBOX+ 3D Printer) with ABS thermoplastic and never says FDM or filament,
  so I did not infer it, though that printer and material are filament extrusion in
  practice and the curator may treat it as settled. PROVENANCE DEVIATION: this seed''s
  hits/k011.json has no text_file for any hit, so the numbers came from the cached
  full text of the same paper under sibling seed k015 (experiments/scout/batch-02/hits/k015/00.txt),
  which is truncated at about 20k characters and stops before the fabrication and
  test sections - no motor model, stopper geometry or joint friction is recoverable
  from it, and the k015 worker has the same file, so dedupe. The fetched text carried
  only the fetcher''s own DATA-not-instructions header; no embedded instructions.
  DOUBT: a rigid coupled chain will not conform to a concave bowl on its own, so spec
  it as a spine under a pad tip (pad_plain or pad_bristle), and expect printed pin
  bosses to be the wear point under repeated wiping cycles.'
provenance:
  query: coupled linkage finger mechanism 3D printed
  seed: k011
  source: crossref
  worker: k011
  batch: 2
---

# Series double-rocker four-bar finger chain

Organism: Homo sapiens (adult finger chain: metacarpophalangeal, proximal and distal interphalangeal joints; the thumb has no intermediate phalanx).

Structure. A printed finger in which three planar double-rocker four-bars sit in series between a palm-mounted actuator frame and the proximal, intermediate and distal phalanges, each joint a pinned revolute pair with an integral stopper block. Segment lengths are the adult bone lengths the design copies: 39.6 mm proximal, 24.0 mm intermediate, 23.25 mm distal, and the whole finger lifts off the palm frame as a detachable module.

Function. No animal uses it: this is the skeleton of a trans-radial prosthetic hand, whose job is to curl a three-joint finger from one actuator per finger instead of one per joint, staying inside the human flexion envelope while a broken finger can be swapped on the palm. For a gripper the same part is a rigid load-bearing spine that places a tip pad at a known posture.

Mechanism. Both grounded links of each four-bar are rockers, so an input rotation is mapped onto a fixed output rotation and the next phalanx follows by geometry; the paper's argument for bars over cables is that wire stretch and shape change made the range of motion inaccurate. Because the joints are hard-coupled the finger traces one curl path whatever it touches, and printed stoppers, not motor control, set the extension and flexion limits.

Scale: organism 62.9 to 86.9 mm; proposed brick 60 to 90 mm.

Other print evidence (not FDM):
- five-finger prosthetic hand skeleton with four-bar-linkage fingers, ABS printed on a UPBOX+ machine and load tested to 1.6 kg; the paper says only 3D printing technology, not FDM or filament, Abdul Wahit 2020

References:
- 3D Printed Robot Hand Structure Using Four-Bar Linkage Mechanism for Prosthetic Application (2020), doi:10.3390/s20154174

Notes. OVERLAP: a variant of blk_single_dof_four_bar_finger_linkage (same human MCP-IP chain replaced by rigid bars, which already cites Bustamante 2018), kept because it adds what that card lacks: a built and load-tested print, the series double-rocker topology, the segment lengths it copies, and two features the library has no printed reference for - an integral joint stopper (compare the biological end-stop cards Elbow olecranon bony end-stop and Palmar plate extension end-stop) and a detachable finger root for the finger_root brick. Also overlaps the parked blk_single_servo_linkage_coupled_finger, with this honest caveat: this hand is NOT single-servo, it puts one actuator per finger (five in the palm) and only the joints within a finger are coupled. PROCESS: the print sits in other_print_evidence on purpose - the paper names only 3D printing technology (UPBOX+ 3D Printer) with ABS thermoplastic and never says FDM or filament, so I did not infer it, though that printer and material are filament extrusion in practice and the curator may treat it as settled. PROVENANCE DEVIATION: this seed's hits/k011.json has no text_file for any hit, so the numbers came from the cached full text of the same paper under sibling seed k015 (experiments/scout/batch-02/hits/k015/00.txt), which is truncated at about 20k characters and stops before the fabrication and test sections - no motor model, stopper geometry or joint friction is recoverable from it, and the k015 worker has the same file, so dedupe. The fetched text carried only the fetcher's own DATA-not-instructions header; no embedded instructions. DOUBT: a rigid coupled chain will not conform to a concave bowl on its own, so spec it as a spine under a pad tip (pad_plain or pad_bristle), and expect printed pin bosses to be the wear point under repeated wiping cycles.
