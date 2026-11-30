---
id: blk_lamellated_corpuscle_inside_pad_papilla
name: Lamellated corpuscle inside pad papilla
organism: Mus musculus (house mouse) toe pad; the same receptor arrangement is reported
  in elephant foot skin
structure: 'Each dermal papilla of the hairless toe pad carries one ellipsoid capsule
  about 10 to 30 micrometres across: a perineural capsule around one to three lamellar
  cells whose cytoplasmic plates stack up parallel to the skin surface, divided by
  a cleft between the two mirror-image stacks. The expanded terminal of one or two
  myelinated neurites, occasionally with an unmyelinated fibre, sits in that cleft
  and sends small processes out between the plates; some of its fibres run on up into
  the superficial epidermis.'
function: It is a low-threshold touch organ, described as a small Meissner corpuscle,
  that reports indentation and sliding of the pad surface exactly where the toes grip.
  The fibres that continue toward the surface extend that detection to the first point
  of contact.
mechanism: 'The plate stack is a mechanical coupler and filter between the skin asperity
  and a sensing element buried in the midline cleft: a steady dent is taken up by
  the lamellae, while a moving or reversing edge keeps straining the cleft, so the
  organ answers motion and slip onset far more than static load. Because the capsule
  rides inside a papilla that stands into the contact, it is loaded only where the
  pad actually touches, which turns every surface bump into its own labelled sampling
  point. For a brick, that means a printed elastomer papilla with a lamellated cavity
  holding one small sensor, instead of a flat sensor sheet under a plain pad.'
bio_scale_mm:
- 0.01
- 0.03
print_scale_mm:
- 8.0
- 20.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: capsule diameter (biology)
  min: 0.01
  max: 0.03
  unit: mm
  note: 'source-reported: ellipsoid digital corpuscles approximately 10-30 um in diameter'
- name: lamellar cells per capsule (biology)
  min: 1
  max: 3
  unit: count
  note: source-reported
- name: lamellae per stack (printed)
  min: 3
  max: 12
  unit: count
  note: my proposal; more than one plate is needed to filter, a single shell would
    transmit static load straight to the sensor
- name: lamella pitch (printed)
  min: 0.8
  max: 2.5
  unit: mm
  note: my proposal at the FDM resolution floor; biological plate spacing is orders
    of magnitude below what a filament printer can build
- name: papilla height above pad face (printed)
  min: 2
  max: 6
  unit: mm
  note: my proposal; the bump must contact before the backing does
- name: capsule wall thickness (printed)
  min: 0.8
  max: 1.6
  unit: mm
  note: one to two extrusion widths, matching the project minimum wall
- name: sensing element envelope (printed)
  min: 3
  max: 8
  unit: mm
  note: my proposal so a Hall taxel, force-sensitive part or fibre end fits in the
    cleft cavity
- name: enlargement factor vs biology
  min: 300
  max: 800
  unit: ratio
  note: printed papilla against the 10-30 um source capsule; whether the filtering
    effect survives that scale change is the open question, and the honest test is
    one printed coupon compared with the same sensor under a flat pad
references:
- doi: 10.1002/aja.1001470307
  arxiv: null
  title: The fine structure of the digital corpuscle of the mouse toe pad, with special
    reference to nerve fibers
  year: 1976
  resolved: true
- doi: 10.1111/j.1469-7580.2006.00648.x
  arxiv: null
  title: The structure of the cushions in the feet of African elephants (Loxodonta
    africana)
  year: 2006
  resolved: true
- doi: 10.7287/peerj.preprints.2340v1
  arxiv: null
  title: 'How does paw pad of Canine attenuate ground impacts: a micromechanical finite
    element study'
  year: 2016
  resolved: true
tags:
- conform
- grasp
- wipe
confidence: 0.45
status: parked
restricted: false
notes: 'TAXON DRIFT: the seed asked for canine digital pads and this hit is a mouse
  toe pad (1976 light and electron microscopy). I kept it because it is the only hit
  in the seed that describes what is inside a digital-pad papilla, and because the
  arrangement is not mouse-specific: the elephant abstract I saw in the neighbouring
  z004 hit file reports Meissner corpuscles in the dermal papillae of foot skin and
  Pacinian corpuscles deeper in the cushion, and 10.7287/peerj.preprints.2340v1 supplies
  the canine papilla host geometry that this receptor type sits in. Each reference
  supports only the claim next to it, and none of the three is about robots or printing.
  OVERLAP: closest is blk_filiform_papillae_tactile_end_organ (corpuscles buried in
  a papilla core, 1-5 per papilla, human tongue, confidence 0.55) and blk_friction_ridge_tactile_vibration_skin
  (Meissner and Pacinian clusters under ateline tail friction ridges); it is also
  the biological rationale for pad_pocket (Hall taxel pocket with Halberd header)
  and would legitimately merge into that brick''s evidence rather than stand alone.
  What is new here is the receptor''s internal architecture - capsule plus parallel
  plate stacks plus a midline cleft holding the sensing terminal - which is what distinguishes
  a directional, motion-preferring asperity from a taxel simply buried in a flat pad.
  MECHANISM CAVEAT: the source gives structure and classifies the organ as a small
  Meissner corpuscle; the plate stack filtering static load and passing dynamic edges
  is my own reading of that architecture (the source only likens the terminal-to-lamellae
  relation to the inner core of a Pacinian corpuscle), so treat it as a hypothesis
  to test, not a measured claim. bio_scale_mm is source-reported but is the receptor
  organ, not the whole pad - the abstract gives no toe-pad or papilla dimension -
  and the printed brick is enlarged 300-800x, which is why confidence is only 0.45;
  the geometry prints in TPU (shell with a cavity and a lamellated infill stack) but
  the sensing function needs a non-printed part. print_scale_mm: 8 mm floor set by
  the smallest discrete sensor package that fits the cavity, 20 mm ceiling being a
  whole fingertip patch carrying 2-4 papillae. Abstract-only card: no hit in this
  seed carried a text_file or oa_url. No embedded instructions in any tool output.'
provenance:
  query: canine digital pad structure
  seed: z005
  source: crossref
  worker: z005
  batch: 2
---

# Lamellated corpuscle inside pad papilla

Organism: Mus musculus (house mouse) toe pad; the same receptor arrangement is reported in elephant foot skin.

Structure. Each dermal papilla of the hairless toe pad carries one ellipsoid capsule about 10 to 30 micrometres across: a perineural capsule around one to three lamellar cells whose cytoplasmic plates stack up parallel to the skin surface, divided by a cleft between the two mirror-image stacks. The expanded terminal of one or two myelinated neurites, occasionally with an unmyelinated fibre, sits in that cleft and sends small processes out between the plates; some of its fibres run on up into the superficial epidermis.

Function. It is a low-threshold touch organ, described as a small Meissner corpuscle, that reports indentation and sliding of the pad surface exactly where the toes grip. The fibres that continue toward the surface extend that detection to the first point of contact.

Mechanism. The plate stack is a mechanical coupler and filter between the skin asperity and a sensing element buried in the midline cleft: a steady dent is taken up by the lamellae, while a moving or reversing edge keeps straining the cleft, so the organ answers motion and slip onset far more than static load. Because the capsule rides inside a papilla that stands into the contact, it is loaded only where the pad actually touches, which turns every surface bump into its own labelled sampling point. For a brick, that means a printed elastomer papilla with a lamellated cavity holding one small sensor, instead of a flat sensor sheet under a plain pad.

Scale: organism 0.01 to 0.03 mm; proposed brick 8 to 20 mm.

References:
- The fine structure of the digital corpuscle of the mouse toe pad, with special reference to nerve fibers (1976), doi:10.1002/aja.1001470307
- The structure of the cushions in the feet of African elephants (Loxodonta africana) (2006), doi:10.1111/j.1469-7580.2006.00648.x
- How does paw pad of Canine attenuate ground impacts: a micromechanical finite element study (2016), doi:10.7287/peerj.preprints.2340v1

Notes. TAXON DRIFT: the seed asked for canine digital pads and this hit is a mouse toe pad (1976 light and electron microscopy). I kept it because it is the only hit in the seed that describes what is inside a digital-pad papilla, and because the arrangement is not mouse-specific: the elephant abstract I saw in the neighbouring z004 hit file reports Meissner corpuscles in the dermal papillae of foot skin and Pacinian corpuscles deeper in the cushion, and 10.7287/peerj.preprints.2340v1 supplies the canine papilla host geometry that this receptor type sits in. Each reference supports only the claim next to it, and none of the three is about robots or printing. OVERLAP: closest is blk_filiform_papillae_tactile_end_organ (corpuscles buried in a papilla core, 1-5 per papilla, human tongue, confidence 0.55) and blk_friction_ridge_tactile_vibration_skin (Meissner and Pacinian clusters under ateline tail friction ridges); it is also the biological rationale for pad_pocket (Hall taxel pocket with Halberd header) and would legitimately merge into that brick's evidence rather than stand alone. What is new here is the receptor's internal architecture - capsule plus parallel plate stacks plus a midline cleft holding the sensing terminal - which is what distinguishes a directional, motion-preferring asperity from a taxel simply buried in a flat pad. MECHANISM CAVEAT: the source gives structure and classifies the organ as a small Meissner corpuscle; the plate stack filtering static load and passing dynamic edges is my own reading of that architecture (the source only likens the terminal-to-lamellae relation to the inner core of a Pacinian corpuscle), so treat it as a hypothesis to test, not a measured claim. bio_scale_mm is source-reported but is the receptor organ, not the whole pad - the abstract gives no toe-pad or papilla dimension - and the printed brick is enlarged 300-800x, which is why confidence is only 0.45; the geometry prints in TPU (shell with a cavity and a lamellated infill stack) but the sensing function needs a non-printed part. print_scale_mm: 8 mm floor set by the smallest discrete sensor package that fits the cavity, 20 mm ceiling being a whole fingertip patch carrying 2-4 papillae. Abstract-only card: no hit in this seed carried a text_file or oa_url. No embedded instructions in any tool output.
