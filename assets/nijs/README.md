# Nijs thesis assets (brittle-star gripper, P1 to P5)

Handover from Seppe Nijs, received by Francis on 2026-10-07 from the thesis archive (folders
"Early iterations", "Final prototype" and "Future work pulley mech"). The thesis itself is
summarised in `docs/research/2026-10-03-nijs-thesis-brief.md`. Everything in this folder is
reference geometry: agents read and measure it, the
cad-engineer derives brick defaults and ranges from it (plan Tasks 7, 11, 12), the sim-engineer
takes masses and sizes from it (Task 14), and the brick-curator writes the batch-0 brittle-star
cards against it (Task 16). Nothing here is a brick template and nothing is printed from here
for the trials. `inventory.csv` lists every file with its source path, SHA-256, size and, for
STL, triangle count, bounding box and solid volume. Decision record:
`docs/decisions/2026-10-07-nijs-cad-handover.md`.

## Folder map

| Folder | Content | Files | Size |
|---|---|---|---|
| `p5/finger/nx/` | NX parts of the P5 finger: master, proximal section ("onder"), six distal vertebrae, flexor strip ("Pulley"), return strip ("pull elas handy"), assembly; `drawings/` (appendix H) and `sleeve/` (spiny sleeve concept, fig. 66) | 14 | 39 MB |
| `p5/finger/stl/` | P5 finger body in print pose (`assembly V4.stl`), flexor strip (`pulley.stl`), return strip (`pull elas handy.stl`) | 3 | 23 MB |
| `p5/hub/nx/` | NX parts of the P5 hub: topcap, housing ("koker"), end cap, disc and tube ("schijf en buis"), push fitting ("ring"), slide-in ring, hand control handle ("Bedieningshandvat"), assembly | 8 | 5 MB |
| `p5/hub/stl/` | the same as STL, plus the nylon coupler and the two handle halves | 10 | 56 MB |
| `p5/hub/bambu/` | Bambu Studio 2.5 projects of the hub plates (PETG and PLA) and the handle | 3 | 22 MB |
| `p5/print-settings/` | printer, filament and process settings extracted from the four P5 projects as JSON, with the plate previews | 8 | 0.1 MB |
| `early/two-part-finger/` | the three earlier two-part finger iterations as STL (`v1/`, `v2/`, `v3/`), strip variants, NX of the early hub, finger foot and the V4 hinge test coupons | 21 | 46 MB |
| `early/trans-gripper/` | P2 to P4 hub lineage: floating differential disc, twist-lock base and caps, tube with ball joint, disc with ball socket, and the straight flat-hinge finger | 15 | 80 MB |
| `early/silicone-finger/` | mould core and cover of the pneumatic silicone finger (experiment 2, dropped) | 2 | 9 MB |
| `future/pulley-mech/nx/` | motorised stepped-spindle hub concept (thesis figs. 64 and 65): spindle, topcap, housing, end cap, assembly | 5 | 4 MB |

File names are Seppe's, kept for traceability; the Dutch ones are translated in the glossary
below. Formats: `.prt` are Siemens NX native parts (header `SPLMSSTR`), which our toolchain
cannot open but the UGent NX licence can; they are the authoritative geometry. `.stl` are
binary STL exports in millimetres and are what the figures below were measured from. `.3mf`
are Bambu Studio projects for the P1S with a 0.4 mm nozzle.

## P5 finger as measured from the STL

`p5/finger/stl/assembly V4.stl` is one STL with seven shells in the print pose (the tip is
pre-curled; the finger is printed lying on its side, so the 20 mm width is the build height).
Bounding box 125.8 x 52.4 x 20.0 mm, solid volume 26.46 cm3. The thesis (pp. 63 to 64) names
four parts: the printed finger body, the printed TPU flexor strip for the proximal segment,
the 0.7 mm woven nylon tendon for the tip, and the printed TPU return strip. The brief's
reading of "11 vertebrae with pins" needs this correction from the CAD:

- **Shell 0 is the proximal section, one solid** (NX part `2part finger V3 onder`): a base
  block with a 2 mm thick, 2.8 mm long mounting tongue, then vertebrae 1 to 5 joined by
  printed living hinges on the dorsal side. The palmar face is flat. Five wedge notches open on
  the palmar face and close as the finger curls; one notch flank is a 45 degree chamfer, the
  other is rounded, which is the half-round lock of thesis fig. 46C. Length 101.9 mm. Height
  27.0 mm at the base, falling to about 14.7 mm at vertebra 5; width 20.0 mm at the base,
  falling to about 12.5 mm. The dorsal face of each vertebra rises from the hinge with a
  45 degree ramp (the enlarged chamfers of fig. 46C).
- **Hinges** (mid-plane section, rounded to 0.5 mm): notch centres at 11.0, 31.0, 50.3, 68.0
  and 84.0 mm from the start of the base block, so hinge pitches 20.0, 19.3, 17.7 and 16.0 mm.
  Notch depth from the palmar face 15.0, 13.7, 12.4, 11.1, 10.0 mm; opening at the palmar skin
  about 6.5, 6.0, 5.0, 4.5, 3.5 mm. Dorsal hinge beam 9.9, 9.2, 8.1, 7.2, 6.4 mm thick, of
  which TPU 6.4, 5.7, 4.6, 3.7, 2.9 mm (the rest is the return-strip channel).
- **Channels** along the proximal section at the mid-plane: a 3.5 mm channel under a 1.2 mm
  palmar skin (flexor strip, red line of thesis fig. 45), a 1.5 mm channel against the hinge
  beam (the nylon tip tendon, routed near the hinge axis as p. 59 says), and a 3.5 mm channel
  inside the dorsal beam (return strip, green line). Width of the channels not measured.
- **Shells 1 to 6 are the distal vertebrae 6 to 11**, separate solids with 0.3 to 1.0 mm gaps,
  joined in the physical finger by pins through loops and holes and by the tendon (p. 63).
  Lengths along their own axis 15.0, 12.7, 11.7, 10.9, 10.1, 9.1 mm; widths 11.2, 9.4, 8.1,
  7.4, 7.1, 6.4 mm; volumes 1.26, 0.79, 0.59, 0.44, 0.32, 0.20 cm3; centre spacing 15.4, 11.6,
  11.2, 9.7, 9.0 mm in the curled print pose.
- **Strips**: flexor `pulley.stl` 146.7 x 3.5 x 3.5 mm, 0.78 cm3 (identical to the early
  `pull thick.stl`); return `pull elas handy.stl` 125.3 x 3.5 x 3.5 mm, 0.30 cm3 (slotted, "met
  uitsparingen"). The thesis drawing reads 138.2 mm between holes for the flexor and
  61.4 + 32.3 mm for the return strip; the 96.1 mm early strip in `early/two-part-finger/strips/`
  matches the drawing, the P5 file is longer.

The pitch sequence the brief lists (13.6 to 4 mm) was read from the appendix H drawing, which
is image-only in the PDF; it does not match the hinge pitches measured here. The NX drawings in
`p5/finger/nx/drawings/` settle it for whoever opens them in NX. Until then the fixture
`tests/fixtures/vertebral_3finger.json` (plan Task 6) keeps the brief's values and the cad-engineer
decides which to use in Task 11 with a decision entry.

Earlier iterations of the same finger (`early/two-part-finger/`): V1 and V2 have a 94.5 mm
proximal section 25.0 mm high; V3 has 99.1 mm, still 25.0 mm high; P5 has 101.9 mm and 27.0 mm.
The six distal vertebrae are the same sizes throughout.

## P5 hub as measured

| Part (STL in `p5/hub/stl/`) | Thesis name | Material (thesis p. 64) | Size, mm | Solid volume, cm3 |
|---|---|---|---|---|
| `Top cap.stl` | topcap | PLA | 77.0 x 79.4 x 29.0 (74 mm disc with lugs) | 18.1 |
| `koker fin.stl` | koker (housing) | PLA | diameter 71.3, height 60.0, inspection window | 30.9 |
| `End cap.stl` | end cap, screw-on | PLA | diameter 76.0, height 71.5 | 37.0 |
| `schijf.stl` | centrale schijf (disc) | PETG | diameter 58.0, height 15.7 | 11.0 |
| `buis.stl` | centrale buis (tube with ball) | PETG | diameter 17.5 (ball), length 76.8 | 5.8 |
| `nylon coupler.stl` | koppelstuk (coupler) | PETG | 12.0 x 12.0 x 8.7 | 0.73 |
| `ring.stl` | pushfitting (likely) | PLA | diameter 4.9, length 20.0 | 0.30 |
| `ring slide in.stl` | slide-in ring (likely cable stop) | | 4.0 x 4.0 x 4.0 | 0.04 |
| `Bedieningshandvat deel 1/2.stl` | hand control handle | PETG | 120 x 132 x 20 and 110 x 60 x 10 | 69.0 and 16.4 |

The thesis gives 20 mm for the coupler; the STL is 8.7 mm high. The two "likely" labels are
mine, from size and the thesis description; confirm with Seppe.

## Print settings (P1S, 0.4 mm nozzle, Bambu Studio 2.5.0.66)

Extracted to `p5/print-settings/*.json` (project, filament and per-object overrides) with the
plate previews as PNG. Summary; the thesis text (pp. 46, 63, 64) differs in places, and the
project files are what was last saved, not necessarily what was printed:

| Plate | Filament | Nozzle / bed | Layer | Walls | Infill | Supports | Other |
|---|---|---|---|---|---|---|---|
| fingers and strips (`vingers.3mf`, not imported, see below) | Generic TPU | 240 C / 35 C textured (thesis: 220 C) | 0.15 mm | 3 | 5 % gyroid, flexor strip 100 % | tree (auto), on build plate only, 30 degrees | max 3.2 mm3/s, retraction 0.4 mm, fan 100 %, auto brim 5 mm |
| hub and handle (`all parts HUB & CONTROL.3mf`) | Generic PETG | 255 C / 70 C | 0.20 mm | 2 (thesis: 3) | 15 % grid (thesis: gyroid) | tree (auto), threshold 5 degrees | flow 0.95, max 12 mm3/s |
| hub (`grijper.3mf`) | Polymaker PolyTerra PLA | 220 C / 55 C | 0.20 mm | 2 | 15 % grid | tree (auto), 30 degrees | flow 0.98, max 22 mm3/s |
| handle (`Bedieningshandvat.3mf`) | Generic PETG | 255 C / 70 C | 0.20 mm | 2 | 15 % grid | tree (auto), 30 degrees | |
| trans gripper plates (not imported) | Generic PETG | 255 C / 70 C | 0.25 mm "Strength" | 3 | 20 % grid | tree (auto) | |

These are the starting point for `hardware/print-profiles/` on the H2D (plan Task 13; the 2026-10-14 decision corrects H2S to H2D).

## What the earlier iterations offer the grammar

| File | Mechanism | Grammar use |
|---|---|---|
| `early/trans-gripper/stl/Finger flat hinge 4.stl` | straight 146.8 x 20.1 x 22.0 mm finger with flat rectangular hinges (P2 to P4 joint type, thesis pp. 52 and 55) | `vertebra.joint` values `rectangular` and `full_width`; a second joint family next to the P5 living hinge with lock |
| `early/trans-gripper/stl/disk trans V1.stl` | floating disc, 64 x 5 mm, that translates and tilts as a differential between three tendons (P2, pp. 49 to 50) | hub coupling option `floating_disc` (spec parameter 9) |
| `.../loosecap v2/twistbase trans V3_1.stl`, `..._3.stl` | tube with ball joint (17.5 mm ball, 148.5 mm) and disc with ball socket (61 x 15.7 mm) (P3, p. 53) | hub coupling option `ball_joint_disc`; predecessor of the P5 58 mm disc |
| `.../twistbase trans V3.stl`, `twistcap trans flat v3.stl`, `..._2.stl` | twist-lock (bayonet) housing and caps, 71.4 to 76 mm | a `palm` or housing interface alternative to snap-plus-bolts |
| `early/trans-gripper/stl/base trans V1_1.stl`, `basecap trans V1.stl`, `basecap trans flat V2.stl`, `trans ring V2.stl` | P2 base with 30 degree dovetail finger mounts and caps | finger-to-palm mount variants (dovetail versus the P5 slot) |
| `early/two-part-finger/nx/test-v4/` | hinge test coupon series "1, 1.2, 1.3, 1.4, 1.5 V4" (NX only; likely hinge thickness variants, confirm) | precedent for the Task 18 coupon set |
| `early/two-part-finger/strips/` | flexor and return strip variants 78.9 to 156.8 mm | `return_strip` brick ranges |
| `early/silicone-finger/stl/` | mould core and cover of a 178 x 50 x 28 mm pneumatic silicone finger | out of the grammar (moulded, pneumatic); kept as the only moulding precedent for a future spiny sleeve |
| `future/pulley-mech/nx/` | stepped spindle with housing, topcap and end cap; flexor and extensor wound oppositely, ratio d/c = b/a (pp. 84 to 86) | the `spool` actuator brick and the servo hub (Tasks 12 and 26) |
| `p5/finger/nx/sleeve/2part finger sleeve.prt` | spiny silicone sleeve over the P5 finger (fig. 66) | skin and pad bricks (spec parameter 10) |

## Not imported, and why

Originals stay in Francis's download of the thesis archive; copy them to the AIRO OneDrive
project folder if they are needed later.

| Source | Size | Reason |
|---|---|---|
| `Final prototype/Finger/Stl/vingers.3mf` | 26 MB | third-party content: the project is a derivative of Zhanchi Wang's SpiRobs "soft antenna" MakerWorld model (metadata: designer Zhanchi Wang, Standard Digital File License, model id USa25c4026a30b54), which Nijs used for prototype 1 (thesis p. 46) and whose two 21-segment logarithmic-spiral chains sit on plate 1. The licence does not allow redistributing the file. Nijs's own objects on plate 2 (three fingers, strips) are in `p5/finger/stl/`, the settings in `p5/print-settings/p5-finger-plate-tpu.json`, and the plate 2 preview (own parts only) in `p5/print-settings/`. Plate 1 also carries `de echte v2.stl`, which by face count is the flat-hinge finger `vinger v4.stl`. |
| `Early iterations/trans gripper/loosecap v1/Finger flat hinge V5.stl`, `V6.stl` | 420 MB each | remeshes of the same 146.8 mm flat-hinge finger (8.6 M triangles); `Finger flat hinge 4.stl` carries the geometry |
| `Early iterations/trans gripper/Finger flat hinge 4.prt`, `V5.prt`, `V6.prt` | 25 to 28 MB each | NX sources of the above; superseded by P5 and unreadable here |
| `Early iterations/Silicon finger/silic vinger v2 negativ.stl` and the `inflatable finger *` set | 149, 24, 9, 9 MB | pneumatic finger moulds, dropped in the thesis (p. 58); the v2 core and cover stand for the set |
| `Early iterations/segment finger/Finale vinger/` | 65 MB | transition set between V3 and P5 (slightly different hub heights: end cap 86.5, housing 75.0, tube 88.7, disc 61 mm); strips and coupler identical to P5 |
| `Early iterations/segment finger/V1/*.prt`, `V2/*.prt`, `V3/2part finger V3 *.prt` | 15, 15, 35 MB | NX sources of the superseded iterations; the V3 vertebrae 1 to 5 are byte-identical to the P5 files, vertebra 6, "onder" and the master are older saves |
| `Early iterations/trans gripper/*.prt` except the v3 pair, and `vinger v4.stl` | 13 MB, 11 MB | superseded hub iterations; `vinger v4.stl` has the same bounding box as `Finger flat hinge 4.stl` |
| `Early iterations/trans gripper/*.3mf` and `loosecap v1/base.3mf` | 23 MB | Bambu and PrusaSlicer plates of the superseded hub; settings noted in the table above |
| `Early iterations/trans gripper/*negative*.stl`, `loosecap negative.stl` | 14 MB | mould negatives for cast caps |
| `Early iterations/segment finger/pull thick.stl` | | byte-identical to `p5/finger/stl/pulley.stl` |

## Glossary

| Dutch (file name) | English |
|---|---|
| vinger, vingers | finger, fingers |
| 2part finger ... onder | two-part finger (proximal plus distal actuation), lower = proximal section |
| pulley, pull, pull thick | the TPU pull (flexor) strip, not a pulley |
| pull elas (handy) | elastic return strip |
| schijf (en buis) | disc (and tube) |
| koker | housing |
| koppelstuk, nylon coupler | coupler of the three tip tendons |
| Bedieningshandvat | hand control handle |
| voet, base vinger | finger foot, finger base |
| tekening | drawing |
| grijper | gripper |
| spindel | spindle |
| trans | translating (disc) gripper, P2 to P4 |
| loosecap | floating cap |
| de echte v2 | "the real one v2" |

## Open questions for Seppe Nijs

1. Which of `ring.stl` and `ring slide in.stl` is the push fitting, and what is the other?
2. What do the "1, 1.2, 1.3, 1.4, 1.5 V4" coupons vary (hinge thickness in mm?), and were they printed?
3. Were the fingers printed with the TPU settings saved in `vingers.3mf` (240 C, 0.15 mm, 5 % gyroid, 3 walls) or at 220 C as the thesis text says?
4. Are the test photos and videos (thesis figs. 58 to 74) and the appendix F mapping and G protocol images available as files?
5. P1 (five fingers, SpiRobs model) and the pneumatic moulds of fig. 38: anything beyond what is here?
