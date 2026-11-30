# 2026-10-07: Nijs CAD handover received and imported into assets/nijs/

- Decision: the CAD of Seppe Nijs's brittle-star gripper (final prototype P5, the earlier
  iterations and the motorised spindle concept) arrived on 2026-10-07 and is imported into
  `assets/nijs/` (89 files, 278 MB, inventory in `assets/nijs/inventory.csv`, analysis in
  `assets/nijs/README.md`). Selection rule: the complete P5 (NX sources, STL, Bambu projects of
  Nijs's own parts, extracted print settings); for the earlier iterations one measurable file per
  distinct mechanism in its latest version; nothing third-party; nothing over 30 MB; no
  byte-identical duplicates. Not imported: `vingers.3mf` (a derivative of Zhanchi Wang's SpiRobs
  MakerWorld model under its Standard Digital File License; Nijs's objects and settings were taken
  out of it instead), the two 420 MB remeshes of the flat-hinge finger, the 149 MB silicone mould
  negative, the superseded NX iterations and the transition set; the list with reasons is in
  the README. The folder is tracked in git despite the global `*.stl` and `*.3mf` ignore.
- Why: the P5 is the human-designed reference the grammar must reproduce (fixture
  `tests/fixtures/vertebral_3finger.json`, plan Task 6) and the brittle-star bricks derive their
  defaults from it (Tasks 7, 11, 12, 14, 16). The earlier iterations hold joint and hub
  mechanisms the thesis describes but the P5 no longer shows (flat rectangular hinges, floating
  differential disc, ball-joint tube, twist-lock caps, dovetail mounts, hinge coupons). The
  repo stays private and under a size a clone on Mammoet tolerates.
- Finding that changes a reading: the P5 proximal section (base block and vertebrae 1 to 5)
  is one printed TPU solid with living hinges on the dorsal side, palmar wedge notches and the
  half-round lock on the notch flanks; only the six distal vertebrae are separate pinned
  pieces (thesis pp. 59 to 63, confirmed by the mesh: one connected shell plus six). The brief
  of 2026-10-03 and the plan's `vertebra` brick (`ports: mech_in: pin2, mech_out: pin2`) read
  the proximal joints as pinned. Measured hinge pitches (20.0, 19.3, 17.7, 16.0 mm), hinge
  thickness (6.4 to 2.9 mm TPU), notch depths and the three channels are in the README; they do
  not match the pitch sequence the brief read off the image-only appendix H.
- Consequences: Task 16 step 6 can write the batch-0 cards `blk_brittle_star_ossicle`,
  `blk_brittle_star_lock` and `blk_brittle_star_disc` against this folder. In Task 11 the
  cad-engineer decides, with a decision entry, whether the `vertebra` brick models the P5 joint
  as a living hinge with a lock (a `hinge_mm` parameter and a monolithic proximal print) or as a
  pinned joint, and whether the fixture keeps the brief's pitch sequence or the measured one;
  until then the plan text stands. Task 13 starts the H2S profiles from
  `assets/nijs/p5/print-settings/`. Task 18 may reuse the V4 coupon idea. Spec section 14
  item 2 is updated in place. The five
  questions for Seppe at the end of the README go with the next contact.
- Decided by: Francis wyffels (handover and import request); selection, exclusions and the
  licence reading proposed by Clairo and standing unless Francis changes them.
