# Seppe Nijs master thesis: planning brief

Source: `Seppe_Nijs_masterproef.pdf` (108 pp., Dutch, English extended abstract pp. 6 to 10). Pages are PDF pages; printed folio is one lower.

**Correction to the premise.** The only biological model is the brittle star (Ophiuroidea); the "vertebral column" is its arm's chain of ossicles. Seahorse tails appear once, as a cited armour-versus-grasping trade-off (p. 33, ref [20]).

## 1. Identity and summary
- Title: "Design and prototyping of a bio-inspired soft gripper that translates brittle star morphology into a versatile, gentle, and adaptive grasping mechanism for handling fragile and irregular objects" (p. 1 Dutch, p. 6 English).
- MSc Industrial Design Engineering Technology, UGent, academic year 2025-2026; preface dated July 2026 (pp. 1, 4).
- Promotors: Francis Wyffels, Dominique Adriaens. Supervisors: Danial Forouhar, Bastiaan Baccarne, Matthias Pex, Remko Proesmans (p. 1).

Goal: a tendon-driven, 3D-printed soft gripper copying the brittle star's wrapping grasp for fragile agrifood items; requirements from NPPL-R and Collect & Go: 1 kg payload, 15 cm maximum diameter (pp. 39, 43). Five prototypes and two experiments led to a three-finger gripper (P5) with separate proximal and distal actuation, a biomimetic intervertebral lock and a central hub, pulled by hand (pp. 59 to 65). Outcome: 1.9 kg peak payload but 0.65 to 0.76 kg means; 10/12 bin picking; good bulk textile picking; bananas and tomatoes damaged because bare TPU lacks friction (pp. 74, 78 to 81).

## 2. Building blocks

### A. Vertebral finger (arm ossicles)
- Biology: repeated ossicles joined by zygospondylous ball-and-socket articulations, driven by intervertebral muscle bands, bending mainly in-plane (pp. 30 to 31).
- Mechanism (P5): 11 TPU vertebrae; distal actuation starts at vertebra 6 (p. 60). Proximal flexor: printed TPU strip; distal flexor: woven nylon Ø0.7 mm, routed near the hinge axis proximally, then offset for a longer moment arm (pp. 60, 64). Passive extension: a TPU return strip on the back, anchored at first and last proximal vertebra, also giving the antagonistic pretension (p. 64). Tip printed pre-curled for springback (p. 60). Proximal bending stays in one plane; the tip moves in several (p. 61).
- Joints: round, omnidirectional (P1: five fingers, three Ø0.35 mm nylon tendons each, p. 47); rectangular against torsion (p. 52); full-width (P4, p. 55); half-round lock (P5, pp. 60 to 61).
- Dimensions (appendix H, p. 101): length 156 mm (text: 15.60 cm, all other dimensions scaled from it, p. 64); base 25 mm high, 20 mm wide; tip about 7.5 mm high. Pitches 13.6, 12.3, 11.5, 10, 9 mm (proximal) and 7, 6, 5.5, 5, 4.5, 4 mm (distal). Wedge gap 65° proximal, 60° distal. 5 mm channels for the TPU strips, Ø2 mm pin holes, Ø1.5 mm tip-tendon channel. Proximal strip 138.2 mm between Ø1.8 holes, 3.5 mm thick; return strip 61.4 + 32.3 mm, Ø1.8 and Ø1.3 holes, 3.5 mm thick.
- Connections: pins through holes and loops (p. 62); nylon knotted and pinned at the smallest vertebra (p. 64).
- Manufacture: Bambu P1S, 0.4 mm nozzle, TPU 95A at 220 °C (p. 46); finger 5% gyroid, 3 walls, tree supports; proximal strip 100% infill (p. 64). P1 was print-in-place (p. 47).
- Measured: a 15 N antagonistic pretension turns tip-first curling into an even curl (pp. 51 to 53). Stiffness, joint range, cycle life: not in thesis.

### B. Intervertebral lock
- Biology: each ossicle's protrusion seats in the next one's recess during curling (Tomholt et al. [10]; Fig. 46, p. 61, labels about −14° and 11°).
- Mechanism: half-round boss plus recess on each proximal vertebra; in-plane stability without a full-width hinge, keeping out-of-plane freedom; final version narrows the hinge, enlarges chamfers (p. 61). Drawing shows R6.5, R6.2, Ø10 features (p. 101). Measured: qualitative only (p. 67).

### C. Central hub (central disc)
- Biology: the central disc links the arms (p. 44). Hand drive via PETG handles and bicycle-cable sheaths (p. 65).
- Evolution: P2 fingers on 30° dovetails, closing tendons on a floating disc that translates and tilts as a differential (pp. 49 to 50); P3 disc on a hollow tube through a ball joint (p. 53); P4 perpendicular dovetails (p. 55).
- P5 parts (pp. 64 to 65; dimensions pp. 102 to 103): topcap, PLA, Ø74, three finger slots, snap fit plus bolts and nuts; coupler joining the three distal tendons into one, knotted and glued, PETG, 20 mm; disc Ø58 with three pin slots for the proximal strips, on a tube with ball Ø20/18/17.5, Ø4 bore, 70 mm, PETG; push fitting pressed into the tube, PLA, Ø4; housing, PLA, Ø71.4/70/65, 60 mm high, one 3 mm guide rib, 38 × 29.8 mm inspection window; screw-on end cap, PLA, Ø76. All 15% gyroid, 3 walls.

### D. Spiny sleeve (lateral spines, podia)
- Biology: spines resist slip, podia add contact area (p. 45).
- Concept only: latex-glove test (p. 58); CAD concept (p. 87); moulding proposed (p. 88).

### E. Pneumatic silicone finger (Experiment 2, dropped)
Shore 45 silicone, 0.8 mm wall, after Soft Gripping Gorilla Fingers (pp. 57 to 58). Dropped: tendons fit imec projects better (p. 58).

## 3. Tasks and results
All tests hand-actuated; no robot arm; operator bias acknowledged (p. 77).
- Versatility and damage: 11 objects (p. 71), N = 20, grasp, lift, move over a 50 × 50 cm plane, release (p. 69). Success: onion net, padel ball, mop 100%; mushroom pack 95%; packaged cylinder 90%; single mushroom 65%; tomato truss 55%; nectarine 50%; bananas 35%; tin can 10%; pointed pepper 0% (p. 74). Damage: bananas scratched brown, tomatoes cracked with 50% dropping off the truss, mushroom dented (p. 74).
- Failures: no consistent pinch (base must flex first, tip load twists the finger); triangular layout misses elongated objects (p. 75); limited inward curl (p. 76).
- Payload: hanging scale (Max Ranger, 10 g resolution), 10 successful pulls each (p. 71). Ball mean 0.65 kg (6.38 N), range 0.54 to 0.75; cylinder mean 0.76 kg (7.42 N), range 0.16 to 1.90 (p. 78). Both means are below 1 kg; the abstract's "exceeds 1 kg" (p. 5) rests on 2 of 10 form-closed pulls.
- Bin picking: 54 × 39 × 27 cm bins, 10/12 objects (pp. 72, 79). Failures: friction, neighbour interference, corners where the curled rest pose pushes the hub away (p. 80).
- Textiles (mop, T-shirt, five-mop stacks, dropped from 40 cm): good bulk picking; folds lost; no singulation (pp. 73, 80 to 81).

## 4. Simulation
Not in thesis: no FEM, kinematic model or simulator. Only analytic element: proposed spindle rule d/c = b/a (p. 85).

## 5. Limitations and future work (author's)
- Industrial comparison only via datasheets (p. 83); A/B test on a robot arm needed (p. 88).
- TPU too hard and slippery (p. 87); add silicone sleeve with spines for friction and hygiene (pp. 87 to 88).
- Three fingers; move to six, longer fingers or larger hub (pp. 76 to 77, 82).
- Larger inward curl, straight neutral rest pose, independent proximal control for pinch (pp. 76, 80 to 82).
- Assembly labour and glue; print-in-place tendons with multi-material AMS after Xstrings (p. 84).
- Motorised stepped spindle (pp. 84 to 86).
- Cleanability, cycle time deferred (pp. 41, 43).

## 6. Sensors, electronics, robot interface
None built. Proposed: geared or belt-driven motor on a stepped spindle (wide d, narrow c), flexor and extensor wound oppositely, cable eyes on springs for preload and asymmetric closure (pp. 84 to 86). Not flange-mounted: axial manual cables force an off-centre mount (p. 88).

## 7. Assets to ask for
The thesis names no filenames, repository or code. Candidates:
- P5 CAD and print files: finger, both TPU strips, topcap, coupler, disc and tube, push fitting, housing, end cap, Bambu Studio setup (Fig. 51) (pp. 63 to 65, 101 to 103).
- P1 to P4 models; SpiRobs finger by Zhanchi Wang via Bambu Studio (p. 47).
- Pneumatic moulds (Fig. 38, p. 57).
- Concept CAD: spindle hub (Figs. 64 to 65), sleeve (Fig. 66), arm mount (Fig. 67) (pp. 86 to 88).
- Appendices F mapping (p. 99) and G protocol (p. 100), image-only, not rendered; sketches (p. 46); test photos (Figs. 58 to 74).

## 8. Ten parameters for a block grammar
1. Vertebra count and proximal/distal split (11; split at 6).
2. Taper law: pitch sequence and section (13.6 to 4 mm; 25 × 20 mm base to about 7.5 mm tip).
3. Wedge gap angle per joint, which caps curl (65°/60°; thesis wants more curl).
4. Joint type per segment: round, rectangular, full-width rectangular, half-round lock with chamfer size.
5. Tendon moment arm and route per segment (near-axis pass-through or offset).
6. Tendon type and anchor vertebra (printed TPU strip or Ø0.7 nylon).
7. Antagonist: return-strip geometry, pretension (15 N), printed rest curl.
8. Finger count and mount (3, 5 or 6; Ø74 topcap; 30° or perpendicular).
9. Hub coupling: tilting disc, ball-joint disc, sprung cable eyes, spindle ratio d/c = b/a.
10. Skin and infill: bare TPU at 5% gyroid or silicone sleeve (Shore hardness, spine geometry).

Shared interfaces: Ø2 mm pins, dovetail or snap-plus-bolt mounts, press-fit cable ends.

## 9. Update 2026-10-07: CAD received
The P5 CAD (NX, STL, Bambu projects), the P1 to P4 iterations and the spindle concept arrived
and sit in `assets/nijs/` (inventory, measurements and exclusions in `assets/nijs/README.md`;
decision `docs/decisions/2026-10-07-nijs-cad-handover.md`). Two corrections to the reading
above: the proximal section (base and vertebrae 1 to 5) is one printed TPU solid with living
hinges and the half-round lock on the notch flanks, and only the six distal vertebrae are
separate pinned pieces (pp. 59 to 63); and the pitch sequence in sections 2A and 8 was read
from the image-only appendix H and does not match the hinge pitches measured from the STL
(20.0, 19.3, 17.7, 16.0 mm). The P5 finger is printed lying on its side at 0.15 mm layers.
