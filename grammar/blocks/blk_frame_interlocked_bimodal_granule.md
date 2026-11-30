---
id: blk_frame_interlocked_bimodal_granule
name: Frame-interlocked bimodal granule jamming
organism: None reported (membrane-packed granule column with printed interlocking
  frames; the biological kin is osteoderm islands in flexible skin, already carried
  by blk_armadillo_osteoderm_layer_jamming)
structure: 'A cylindrical column sealed in a 0.24 mm PE tube: printed rhombic frames
  are threaded at equal spacing on an elastic cord through a 4 mm hole in each frame,
  a 13 mm-diameter rigid sphere nests between every pair of frames, and the remaining
  voids are packed with 3 mm granules. In the prototype this jamming core sits inside
  a three-channel PneuNet (channels at 120 degrees, 2 mm wall) which is itself skinned
  by a silicone-fibre ring layer that stops radial ballooning.'
function: It turns a segment from flowing to solid on command and holds that state
  with no power, so a probe or finger can conform first and then carry a load; the
  authors built it for a soft arm that must be compliant in transit and rigid at the
  task.
mechanism: 'Evacuating the tube presses the granules against the frames and spheres;
  the authors model each granule-to-film and granule-to-sphere contact with Hertzian
  theory and sum the resulting friction and normal terms into a locking force, so
  stiffness scales with vacuum level, granule hardness and the radii of sphere, frame
  and tube. The novel part for a brick is the ordering: because the big spheres are
  always nested in the frame valleys and the frames are tethered on the cord, the
  packing cannot rearrange when the column is flexed repeatedly, which is what wrecks
  repeatability in plain small-particle jamming. Over 100 cycles the bimodal column''s
  stiffness standard deviation was 0.0021 N/mm (coefficient of variation 1.54%) against
  0.0029 N/mm (2.18%) for a small-particle-only column, and maximum absolute deviation
  0.00625 against 0.0078 N/mm.'
bio_scale_mm:
- 28.0
- 32.0
print_scale_mm:
- 32.0
- 100.0
fdm_evidence: []
other_print_evidence:
- End plugs and rhombic interlocking frames made by 3D printing in PLA, process stated
  only as printing with PLA material (Xu 2020, JME)
- Separable moulds for the three-chamber PneuNet and for the silicone-fibre restrainer
  layer 3D printed, then Ecoflex-0030 and Dragon Skin-10 silicone cast in them and
  peeled off (Xu 2020, JME)
actuation:
- vacuum
- pneumatic
- tendon
parameters:
- name: filling granule radius
  min: 2
  max: 4
  unit: mm
  note: stiffness ratio (80 kPa / 0 kPa) 5.10, 6.58, 4.53 for 2, 3, 4 mm; 3 mm was
    the optimum - smaller颗粒 rearrange, larger ones waste the module
- name: large nesting sphere radius
  min: 3
  max: 7
  unit: mm
  note: modelled span; prototype built at 6.5 mm, and locking torque grows with it
- name: rhombic frame radius
  min: 10
  max: 15
  unit: mm
  note: measured 0.085, 0.133, 0.180 N/mm for 13, 14, 15 mm; larger frame, larger
    stiffness
- name: membrane tube radius
  min: 16
  max: 16
  unit: mm
  note: model parameter r; its bore diameter is the module diameter
- name: film thickness
  min: 0.24
  max: 0.24
  unit: mm
  note: PE tube wall; thin enough to bulge and press the granules
- name: vacuum pressure
  min: 0
  max: 80
  unit: kPa
  note: tested 0, 20, 40, 60, 80 kPa; model limit 101 kPa
- name: measured end stiffness range
  min: 0.025
  max: 0.138
  unit: N/mm
  note: same device reported in the IEEE Access companion paper
- name: cord hole in frame
  min: 4
  max: 4
  unit: mm
  note: elastic cord 2.8 mm passes plug and every frame centre; this tether is what
    a tendon version would pull on
references:
- doi: 10.3901/jme.2020.23.067
  arxiv: null
  title: Design and Testing of a Soft Robot with Variable Stiffness Based on Jamming
    Principles
  year: 2020
  resolved: true
- doi: 10.1109/access.2020.2968928
  arxiv: null
  title: Soft Actuator Model for a Soft Robot With Variable Stiffness by Coupling
    Pneumatic Structure and Jamming Mechanism
  year: 2020
  resolved: true
- doi: 10.1088/1748-3190/ab3d1b
  arxiv: null
  title: A soft continuum robot, with a large variable-stiffness range, based on jamming
  year: 2019
  resolved: true
tags:
- stiffen
- lock
- conform
- grasp
- reach
confidence: 0.6
status: verified
restricted: false
notes: 'fdm_evidence left empty on purpose: the paper says the frames, plugs and moulds
  were printed with PLA by 3D printing but never names the process, and the rule is
  not to infer it. A printed brick of this mechanism is a stack of PLA or PETG rhombic
  frames on a TPU or Dyneema cord inside a printed TPU sleeve - the tethering cord
  is already in the design, so the column can be jammed by pulling the cord (tendon
  or servo) instead of by vacuum; that is my proposal, not the paper''s, and the paper''s
  own introduction does describe rope-driven jamming hybrids (its refs to Kim, Cheng,
  Lin, Zhang). Overlaps: blk_particle_fibre_jamming_self_lock (Zhao 2019, cited here
  - fibres threaded through granules for the same anti-rearrangement purpose; a TPU/PLA
  print of frames is the discrete version of that), blk_granular_jamming_growing_spine,
  blk_caddisfly_granular_case_armour, blk_three_zone_graded_particle_sieve. Not cited
  as a reference: Xu''s ref [2] Hou and Yang, Mechanism and Machine Theory 133:706-719
  (DOI 10.1016/j.mechmachtheory.2018.12.013, in these hits with an empty abstract)
  is the same negative-pressure granular jamming in a universal two-finger hand. bio_scale_mm
  and print_scale_mm are machine dimensions, since no organism is reported: 28-32
  mm is the built frame and tube bore, 100 mm a four-frame finger segment. Chinese
  full text read with no embedded instructions.'
provenance:
  query: variable stiffness soft finger mechanical jamming
  seed: j021
  source: openalex
  worker: j021
  batch: 3
---

# Frame-interlocked bimodal granule jamming

Organism: None reported (membrane-packed granule column with printed interlocking frames; the biological kin is osteoderm islands in flexible skin, already carried by blk_armadillo_osteoderm_layer_jamming).

Structure. A cylindrical column sealed in a 0.24 mm PE tube: printed rhombic frames are threaded at equal spacing on an elastic cord through a 4 mm hole in each frame, a 13 mm-diameter rigid sphere nests between every pair of frames, and the remaining voids are packed with 3 mm granules. In the prototype this jamming core sits inside a three-channel PneuNet (channels at 120 degrees, 2 mm wall) which is itself skinned by a silicone-fibre ring layer that stops radial ballooning.

Function. It turns a segment from flowing to solid on command and holds that state with no power, so a probe or finger can conform first and then carry a load; the authors built it for a soft arm that must be compliant in transit and rigid at the task.

Mechanism. Evacuating the tube presses the granules against the frames and spheres; the authors model each granule-to-film and granule-to-sphere contact with Hertzian theory and sum the resulting friction and normal terms into a locking force, so stiffness scales with vacuum level, granule hardness and the radii of sphere, frame and tube. The novel part for a brick is the ordering: because the big spheres are always nested in the frame valleys and the frames are tethered on the cord, the packing cannot rearrange when the column is flexed repeatedly, which is what wrecks repeatability in plain small-particle jamming. Over 100 cycles the bimodal column's stiffness standard deviation was 0.0021 N/mm (coefficient of variation 1.54%) against 0.0029 N/mm (2.18%) for a small-particle-only column, and maximum absolute deviation 0.00625 against 0.0078 N/mm.

Scale: organism 28 to 32 mm; proposed brick 32 to 100 mm.

Other print evidence (not FDM):
- End plugs and rhombic interlocking frames made by 3D printing in PLA, process stated only as printing with PLA material (Xu 2020, JME)
- Separable moulds for the three-chamber PneuNet and for the silicone-fibre restrainer layer 3D printed, then Ecoflex-0030 and Dragon Skin-10 silicone cast in them and peeled off (Xu 2020, JME)

References:
- Design and Testing of a Soft Robot with Variable Stiffness Based on Jamming Principles (2020), doi:10.3901/jme.2020.23.067
- Soft Actuator Model for a Soft Robot With Variable Stiffness by Coupling Pneumatic Structure and Jamming Mechanism (2020), doi:10.1109/access.2020.2968928
- A soft continuum robot, with a large variable-stiffness range, based on jamming (2019), doi:10.1088/1748-3190/ab3d1b

Notes. fdm_evidence left empty on purpose: the paper says the frames, plugs and moulds were printed with PLA by 3D printing but never names the process, and the rule is not to infer it. A printed brick of this mechanism is a stack of PLA or PETG rhombic frames on a TPU or Dyneema cord inside a printed TPU sleeve - the tethering cord is already in the design, so the column can be jammed by pulling the cord (tendon or servo) instead of by vacuum; that is my proposal, not the paper's, and the paper's own introduction does describe rope-driven jamming hybrids (its refs to Kim, Cheng, Lin, Zhang). Overlaps: blk_particle_fibre_jamming_self_lock (Zhao 2019, cited here - fibres threaded through granules for the same anti-rearrangement purpose; a TPU/PLA print of frames is the discrete version of that), blk_granular_jamming_growing_spine, blk_caddisfly_granular_case_armour, blk_three_zone_graded_particle_sieve. Not cited as a reference: Xu's ref [2] Hou and Yang, Mechanism and Machine Theory 133:706-719 (DOI 10.1016/j.mechmachtheory.2018.12.013, in these hits with an empty abstract) is the same negative-pressure granular jamming in a universal two-finger hand. bio_scale_mm and print_scale_mm are machine dimensions, since no organism is reported: 28-32 mm is the built frame and tube bore, 100 mm a four-frame finger segment. Chinese full text read with no embedded instructions.
