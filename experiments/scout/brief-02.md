# Scouting brief, batch 02

Written by the brick-curator (Claude Opus 5.5) for the Fable orchestrator, 2026-10-14 (plan
Task 16; closes before the G1 library freeze). `uv run biogripper scout brief --batch 2` checks
this file; `uv run --env-file ~/.config/biogripper/env biogripper scout run --brief
experiments/scout/brief-02.md --batch 2 --workers 10 --time 25m` runs one read-only Qwen scout
worker per seed (`--mode plan`, pre-fetched hits).

## Scope

Batch 2 is a gap batch, not a second wide batch. Batch 1 verified 700 cards; 124 of them name
Homo sapiens and 17 of its top 30 were human hand or fingertip mechanisms, which the promotion
pass mostly merged. The index now holds 710 cards. This brief steers away from that cluster:
no seed asks for human hand anatomy, and workers should prefer a non-human organism or a
printed robot build when a paper offers both.

The targets are unchanged: the twelve task-target pairs of `assets/tasks/README.md` (wiping a
flat tile, a concave bowl, a convex 63 mm pipe and an inside corner with a held microfibre
cloth; carrying a 50 mL tube, a 90 mm petri dish, a 250 mL bottle and a spatula through a
brush station; picking a flat and a crumpled cloth, a sponge and a dish brush). The gaps come
from `experiments/scout/batch-01/summary.md` and the "Gaps brief 02 must target" list in
`docs/decisions/2026-10-14-promotions-batch-01.md`:

1. Servo integration. Printed hands and grippers that name the servo model (Dynamixel first:
   XL330, XC330, XM430, XH430, MX-28, AX-12, XL-320; other servos are recorded truthfully) and
   say how it is mounted: horn-to-link coupling, case bracket, bearing or load shoulder,
   cable exit. Batch 1 ranked its three servo cards at 160, 469 and 484.
2. Single-servo linkage fingers with a printed build (four-bar, six-bar, crossed linkages,
   Kempe and Hoeckens linkages). Start point: batch-1 card
   `blk_single_dof_four_bar_finger_linkage`.
3. Full text. Francis's three papers (h01 to h03) through the new `human` source; the five
   arXiv papers whose numbers the HTML extraction lost (2408.00610, 2504.20506, 2510.13535,
   2608.28578, 2608.16712).
4. The five seeds escalated in batch 1 (s033, s039, s044, s122, s142) and the seven that found
   nothing (s094, s121, s141, s144, s145, s152, s159), rephrased; ids `r<nnn>` keep the
   batch-1 number.
5. TPU 95A and PETG evidence where batch 1 only proved PLA or another material: printed TPU
   bristles, TPU flexure bands for rolling-contact joints, PETG snap ribbons, TPU shear pads
   for a remote-centre wrist.
6. Hooks and microspines on fabric and foam (burrs, hook-and-loop, plant and insect hooks), to
   ground `pad_microspine` on the media rather than on rock.
7. Reach into inside corners and gaps: wedge and pointed tips and slender tapered probes with
   printed builds, and the animals that probe crevices (aye-aye finger, probing bills).
8. Zoology references for cards whose biology was the scout's framing: heel-pad septa (for
   `pad_plain` lattice cores), duck bill lamellae (`blk_high_edge_count_branching_comb`), the
   radula (`blk_mollusc_radular_tooth_ribbon`) and muscular hydrostat pads.

Scraping with hard printed elements stays out unless a scraping task enters the set at
`prereg-v1` (gap 9 of the batch-1 decision file).

## Mechanism classes

Servo-integrated hands and grippers. Printed grippers, hands and wrists driven by a named
servo. Wanted per card: the servo model, how many, where they sit (in the joint, in the palm,
in the wrist), how the horn couples to the printed link, the printed material and process, the
finger length and the measured grip force or payload.

Single-servo linkage fingers. One actuator closing coupled phalanges through bars; adaptive
(self-adaptive or underactuated) linkages; linkage fingers that keep a parallel pinch and
switch to an enveloping grasp. Wanted: link lengths or ratios, joint type (pin, flexure,
rolling), printed material, servo or motor model.

Full-text follow-ups. The worker reads the supplied or pre-fetched full text and writes cards
with the numbers the earlier cards lacked: dimensions, materials, print settings, forces,
angles, servo models. Re-finding a mechanism is fine here; the card must carry the new numbers.

TPU and PETG compliant elements. Printed bristles, flexures, living hinges, rolling-contact
bands, bistable strips and shear pads in TPU (Shore 95A or close) or PETG, with fatigue,
stiffness or force numbers and print settings.

Hooks on fabric and foam. Hooks, burrs, microspines and needles that engage loops, fibres and
open-cell foam: burr and fruit hooks, hook-and-loop, plant trichomes, insect and parasite
claws on hair and fibre, feather barbule hooklets, needle and hook grippers for textiles.

Corner and gap reach. Tips and probes that enter an inside corner, a slot or a crevice: wedge
and pointed fingertips, slender and tapered fingers and continuum probes with printed builds,
wiping tools for corners; animals that probe crevices and narrow holes.

Zoology grounding. Primary biology for the scout-framed cards: heel and foot pad septa and
chambers, anatid bill lamellae, radula teeth and ribbon, muscular hydrostats. Cards from these
seeds name the organism and the measured structure (spacing, thickness, modulus).

The rephrased batch-1 seeds keep their batch-1 classes (stiffness switching, adhesion without
vacuum, reach into narrow spaces, bristle and comb arrays, wrists and compliant mounts); h01 to
h03 keep grasp and wrap and stiffness switching.

## Card fields

As in batch 1 (`biogripper/agents/schemas/scout_worker.json`): name, organism (the organism or
"none" for a purely engineered mechanism; never invent a biological analogy the sources do not
make), structure, function, mechanism, bio and print scale in mm, FDM and other print evidence,
actuation (record pneumatic, vacuum, SMA and hydraulic truthfully; the curator decides),
parameters with ranges and units, references (DOI or arXiv id, title, year), tags, the
`restricted` flag and notes. Servo cards name the servo model in `actuation` notes or
`parameters` and the mount in `structure`.

## Promotion criteria

The six criteria of `.claude/agents/brick-curator.md`:
1. Printable at 5 to 150 mm on FDM in TPU 95A, PETG or PLA, with at least one resolved
   reference showing a built or printed version, or a plain mechanical argument why a coupon
   will print.
2. Actuation by tendon, a Dynamixel servo integrated in the brick (direct-drive joint or wrist
   joint, servo model from `hardware/servos.yaml`), a combination, passive deflection or the
   host jaw; no pneumatics, SMA or EAP.
3. A parameter set of at most eight that one build123d template can span.
4. At least one resolved reference for the mechanism itself.
5. Not a duplicate of an existing brick; a variant of one is a `merge`.
6. Relevance to the task set: conforming to curved surfaces, reaching into corners, gaps and
   concave targets, holding media under contact disturbance, carrying instruments, scraping
   or brushing.

## Yield target

At least 40 verified cards in the gap classes (all classes above except the rephrased batch-1
classes), and among them at least 10 servo-integration cards that name a servo model. At least
one verified card each for: TPU or PETG bristles, flexure bands or bistable strips; hooks on
fabric or foam; corner-reaching tips or slender probes with a printed build; and one zoology
reference each for heel-pad septa, bill lamellae, the radula and muscular hydrostats.

## Query seeds

171 seeds: 48 servo integration, 16 linkage fingers, 8 full text (5 arXiv plus h01 to h03), 12
rephrased batch-1 seeds, 26 TPU and PETG, 20 hooks, 24 corner and gap reach, 17 zoology.
Every arXiv query is two to four words (the arXiv search ANDs every word) and returned at least
one hit on 2026-10-14 before the run; the zero-hit candidates ("tendon hand Dynamixel", "XL330
servo", "Feetech servo", "corner cleaning robot", "Velcro gripper", "remote centre
compliance") were replaced or moved to Semantic Scholar.

```yaml
classes:
  - servo-integrated hands and grippers
  - single-servo linkage fingers
  - full-text follow-ups
  - TPU and PETG compliant elements
  - hooks on fabric and foam
  - corner and gap reach
  - zoology grounding
  - grasp and wrap
  - stiffness switching
  - adhesion without vacuum
  - reach into narrow spaces
  - bristle and comb arrays
  - wrists and compliant mounts
seeds:
  # servo-integrated hands and grippers
  - {id: v001, class: servo-integrated hands and grippers, source: arxiv, query: "Dynamixel gripper"}
  - {id: v002, class: servo-integrated hands and grippers, source: arxiv, query: "Dynamixel hand"}
  - {id: v003, class: servo-integrated hands and grippers, source: arxiv, query: "LEAP Hand"}
  - {id: v004, class: servo-integrated hands and grippers, source: arxiv, query: "ORCA hand tendon"}
  - {id: v005, class: servo-integrated hands and grippers, source: arxiv, query: "ROBEL benchmarks"}
  - {id: v006, class: servo-integrated hands and grippers, source: arxiv, query: "ALOHA teleoperation"}
  - {id: v007, class: servo-integrated hands and grippers, source: arxiv, query: "GELLO teleoperation"}
  - {id: v008, class: servo-integrated hands and grippers, source: arxiv, query: "Universal Manipulation Interface"}
  - {id: v009, class: servo-integrated hands and grippers, source: arxiv, query: "printed gripper servo"}
  - {id: v010, class: servo-integrated hands and grippers, source: arxiv, query: "RUKA tendon hand"}
  - {id: v011, class: servo-integrated hands and grippers, source: arxiv, query: "servo tendon hand"}
  - {id: v012, class: servo-integrated hands and grippers, source: arxiv, query: "open-source dexterous hand"}
  - {id: v013, class: servo-integrated hands and grippers, source: arxiv, query: "ISyHand"}
  - {id: v014, class: servo-integrated hands and grippers, source: arxiv, query: "DexHand"}
  - {id: v015, class: servo-integrated hands and grippers, source: arxiv, query: "XM430"}
  - {id: v016, class: servo-integrated hands and grippers, source: arxiv, query: "servo-driven soft gripper"}
  - {id: v017, class: servo-integrated hands and grippers, source: arxiv, query: "OpenHand underactuated"}
  - {id: v018, class: servo-integrated hands and grippers, source: s2, query: "3D printed gripper Dynamixel XM430 servo mount"}
  - {id: v019, class: servo-integrated hands and grippers, source: s2, query: "open-source robot hand Dynamixel XC330 3D printed"}
  - {id: v020, class: servo-integrated hands and grippers, source: s2, query: "Yale OpenHand Model T42 Dynamixel underactuated"}
  - {id: v021, class: servo-integrated hands and grippers, source: s2, query: "Dynamixel AX-12A gripper 3D printed design"}
  - {id: v022, class: servo-integrated hands and grippers, source: s2, query: "XL-320 servo gripper printed fingers"}
  - {id: v023, class: servo-integrated hands and grippers, source: s2, query: "tendon-driven hand Dynamixel spool pulley 3D printed"}
  - {id: v024, class: servo-integrated hands and grippers, source: s2, query: "InMoov hand MG996R servo tendon printed"}
  - {id: v025, class: servo-integrated hands and grippers, source: s2, query: "Feetech STS3215 servo low-cost gripper arm"}
  - {id: v026, class: servo-integrated hands and grippers, source: s2, query: "servo horn coupling 3D printed finger direct drive joint"}
  - {id: v027, class: servo-integrated hands and grippers, source: s2, query: "fin ray gripper servo actuated 3D printed TPU"}
  - {id: v028, class: servo-integrated hands and grippers, source: s2, query: "robot gripper cleaning wiping servo 3D printed"}
  - {id: v029, class: servo-integrated hands and grippers, source: s2, query: "interchangeable printed fingers servo gripper modular"}
  - {id: v030, class: servo-integrated hands and grippers, source: s2, query: "Dynamixel wrist module compliant end effector printed"}
  - {id: v031, class: servo-integrated hands and grippers, source: s2, query: "Dynamixel MX-64 gripper fingers"}
  - {id: v032, class: servo-integrated hands and grippers, source: crossref, query: "open-source 3D printed robotic gripper HardwareX"}
  - {id: v033, class: servo-integrated hands and grippers, source: crossref, query: "low-cost 3D printed robotic hand servo actuated"}
  - {id: v034, class: servo-integrated hands and grippers, source: crossref, query: "Dynamixel servo robotic finger design"}
  - {id: v035, class: servo-integrated hands and grippers, source: crossref, query: "servo actuated 3D printed prosthetic hand underactuated"}
  - {id: v036, class: servo-integrated hands and grippers, source: crossref, query: "3D printed gripper collaborative robot open hardware"}
  - {id: v037, class: servo-integrated hands and grippers, source: crossref, query: "tendon-driven robotic hand servo motor 3D printing"}
  - {id: v038, class: servo-integrated hands and grippers, source: crossref, query: "servo motor bracket printed robot joint housing"}
  - {id: v039, class: servo-integrated hands and grippers, source: crossref, query: "servo driven robotic wrist printed parallel mechanism"}
  - {id: v040, class: servo-integrated hands and grippers, source: crossref, query: "Dynamixel underactuated hand"}
  - {id: v041, class: servo-integrated hands and grippers, source: openalex, query: "Dynamixel 3D printed gripper"}
  - {id: v042, class: servo-integrated hands and grippers, source: openalex, query: "Dynamixel tendon-driven robotic hand"}
  - {id: v043, class: servo-integrated hands and grippers, source: openalex, query: "XM430 robotic gripper"}
  - {id: v044, class: servo-integrated hands and grippers, source: openalex, query: "open hardware robotic gripper servo"}
  - {id: v045, class: servo-integrated hands and grippers, source: openalex, query: "servo-actuated soft robotic gripper TPU printed"}
  - {id: v046, class: servo-integrated hands and grippers, source: openalex, query: "low-cost anthropomorphic hand servo 3D printed"}
  - {id: v047, class: servo-integrated hands and grippers, source: openalex, query: "Dynamixel wrist joint 3D printed end effector"}
  - {id: v048, class: servo-integrated hands and grippers, source: openalex, query: "AX-12 servo robot hand"}
  # single-servo linkage fingers
  - {id: k001, class: single-servo linkage fingers, source: arxiv, query: "linkage-driven finger"}
  - {id: k002, class: single-servo linkage fingers, source: arxiv, query: "four-bar finger"}
  - {id: k003, class: single-servo linkage fingers, source: arxiv, query: "linkage underactuated hand"}
  - {id: k004, class: single-servo linkage fingers, source: arxiv, query: "single actuator gripper"}
  - {id: k005, class: single-servo linkage fingers, source: arxiv, query: "underactuated gripper printed"}
  - {id: k006, class: single-servo linkage fingers, source: s2, query: "single servo linkage finger 3D printed gripper"}
  - {id: k007, class: single-servo linkage fingers, source: s2, query: "linkage-driven underactuated finger printed servo"}
  - {id: k008, class: single-servo linkage fingers, source: s2, query: "crossed four-bar linkage finger mechanism"}
  - {id: k009, class: single-servo linkage fingers, source: s2, query: "self-adaptive linkage finger parallel grasp servo"}
  - {id: k010, class: single-servo linkage fingers, source: crossref, query: "linkage-driven anthropomorphic finger single actuator"}
  - {id: k011, class: single-servo linkage fingers, source: crossref, query: "coupled linkage finger mechanism 3D printed"}
  - {id: k012, class: single-servo linkage fingers, source: crossref, query: "underactuated linkage gripper self-adaptive"}
  - {id: k013, class: single-servo linkage fingers, source: openalex, query: "four-bar linkage robotic finger 3D printed"}
  - {id: k014, class: single-servo linkage fingers, source: openalex, query: "single motor multi-finger gripper linkage"}
  - {id: k015, class: single-servo linkage fingers, source: openalex, query: "linkage-driven prosthetic finger 3D printed servo"}
  - {id: k016, class: single-servo linkage fingers, source: openalex, query: "six-bar linkage finger mechanism"}
  # full-text follow-ups (the five arXiv papers of the batch-1 promoted and merged cards)
  - {id: f01, class: full-text follow-ups, source: arxiv, query: "singulation scooping tactile"}
  - {id: f02, class: full-text follow-ups, source: arxiv, query: "SPARK Hand Kempe"}
  - {id: f03, class: full-text follow-ups, source: arxiv, query: "Hoeckens linkages scooping"}
  - {id: f04, class: full-text follow-ups, source: arxiv, query: "Aero Hand Open"}
  - {id: f05, class: full-text follow-ups, source: arxiv, query: "H-PAC Hand"}
  # rephrased batch-1 seeds: escalated (s033, s039, s044, s122, s142) and zero-card (s094, s121, s141, s144, s145, s152, s159)
  - {id: r033, class: stiffness switching, source: s2, query: "tendon-driven layer jamming finger without vacuum"}
  - {id: r039, class: stiffness switching, source: openalex, query: "3D printed chain mail structured fabric tunable stiffness"}
  - {id: r044, class: stiffness switching, source: arxiv, query: "mechanical metamaterial gripper"}
  - {id: r122, class: adhesion without vacuum, source: openalex, query: "climbing plant hooks attachment mechanics"}
  - {id: r142, class: reach into narrow spaces, source: openalex, query: "hummingbird tongue fluid trapping"}
  - {id: r094, class: bristle and comb arrays, source: arxiv, query: "toilet cleaning robot"}
  - {id: r121, class: adhesion without vacuum, source: arxiv, query: "gecko adhesive gripper"}
  - {id: r141, class: reach into narrow spaces, source: arxiv, query: "telescoping robot"}
  - {id: r144, class: reach into narrow spaces, source: arxiv, query: "cleaning manipulator"}
  - {id: r145, class: wrists and compliant mounts, source: arxiv, query: "wrist compliance"}
  - {id: r152, class: wrists and compliant mounts, source: s2, query: "compliant end effector wiping force surface"}
  - {id: r159, class: wrists and compliant mounts, source: arxiv, query: "parallel continuum robot"}
  # TPU and PETG compliant elements
  - {id: t001, class: TPU and PETG compliant elements, source: arxiv, query: "TPU printed gripper"}
  - {id: t002, class: TPU and PETG compliant elements, source: arxiv, query: "TPU flexure"}
  - {id: t003, class: TPU and PETG compliant elements, source: arxiv, query: "rolling contact joint"}
  - {id: t004, class: TPU and PETG compliant elements, source: arxiv, query: "bistable gripper"}
  - {id: t005, class: TPU and PETG compliant elements, source: arxiv, query: "snap-through gripper"}
  - {id: t006, class: TPU and PETG compliant elements, source: arxiv, query: "remote center compliance"}
  - {id: t007, class: TPU and PETG compliant elements, source: arxiv, query: "printed bristles"}
  - {id: t008, class: TPU and PETG compliant elements, source: s2, query: "TPU printed brush bristles fused deposition"}
  - {id: t009, class: TPU and PETG compliant elements, source: openalex, query: "thermoplastic polyurethane bristles 3D printed brush"}
  - {id: t010, class: TPU and PETG compliant elements, source: crossref, query: "3D printed flexible bristles thermoplastic polyurethane"}
  - {id: t011, class: TPU and PETG compliant elements, source: s2, query: "printed hair structures fused deposition modeling TPU"}
  - {id: t012, class: TPU and PETG compliant elements, source: openalex, query: "3D printed cleaning brush flexible filament"}
  - {id: t013, class: TPU and PETG compliant elements, source: s2, query: "TPU flexure hinge rolling contact joint printed"}
  - {id: t014, class: TPU and PETG compliant elements, source: crossref, query: "compliant rolling contact element flexure bands"}
  - {id: t015, class: TPU and PETG compliant elements, source: openalex, query: "TPU living hinge fatigue fused filament fabrication"}
  - {id: t016, class: TPU and PETG compliant elements, source: s2, query: "thermoplastic polyurethane flexure hinge cyclic fatigue FDM"}
  - {id: t017, class: TPU and PETG compliant elements, source: crossref, query: "flexure hinge thermoplastic polyurethane 3D printed stiffness"}
  - {id: t018, class: TPU and PETG compliant elements, source: s2, query: "bistable PETG strip snap-through gripper printed"}
  - {id: t019, class: TPU and PETG compliant elements, source: openalex, query: "3D printed bistable beam snap-through PETG"}
  - {id: t020, class: TPU and PETG compliant elements, source: crossref, query: "fused deposition bistable mechanism prestressed strip"}
  - {id: t021, class: TPU and PETG compliant elements, source: s2, query: "remote center compliance elastomer shear pads 3D printed"}
  - {id: t022, class: TPU and PETG compliant elements, source: openalex, query: "remote center compliance device elastomer shear pad"}
  - {id: t023, class: TPU and PETG compliant elements, source: crossref, query: "remote centre compliance device printed flexible"}
  - {id: t024, class: TPU and PETG compliant elements, source: openalex, query: "TPU 95A mechanical properties fused filament fabrication"}
  - {id: t025, class: TPU and PETG compliant elements, source: s2, query: "TPU 95A printed compliant gripper finger"}
  - {id: t026, class: TPU and PETG compliant elements, source: crossref, query: "thermoplastic polyurethane infill compression stiffness lattice"}
  # hooks on fabric and foam
  - {id: o001, class: hooks on fabric and foam, source: arxiv, query: "microspine fabric"}
  - {id: o002, class: hooks on fabric and foam, source: arxiv, query: "hook gripper fabric"}
  - {id: o003, class: hooks on fabric and foam, source: openalex, query: "burr hook attachment animal fur dispersal mechanics"}
  - {id: o004, class: hooks on fabric and foam, source: openalex, query: "hook and loop fastener engagement mechanics"}
  - {id: o005, class: hooks on fabric and foam, source: openalex, query: "Galium aparine hooks attachment"}
  - {id: o006, class: hooks on fabric and foam, source: crossref, query: "burdock bur hooks attachment fabric"}
  - {id: o007, class: hooks on fabric and foam, source: crossref, query: "hook and loop fastener peel shear strength hook geometry"}
  - {id: o008, class: hooks on fabric and foam, source: s2, query: "microspine gripper fabric textile grasping"}
  - {id: o009, class: hooks on fabric and foam, source: s2, query: "needle gripper fabric foam penetrating"}
  - {id: o010, class: hooks on fabric and foam, source: s2, query: "hook gripper textile grasping industrial"}
  - {id: o011, class: hooks on fabric and foam, source: s2, query: "insect tarsal claw attachment fabric"}
  - {id: o012, class: hooks on fabric and foam, source: openalex, query: "plant trichome hooks insect attachment"}
  - {id: o013, class: hooks on fabric and foam, source: crossref, query: "feather barbule hooklets interlocking"}
  - {id: o014, class: hooks on fabric and foam, source: s2, query: "3D printed hook and loop fastener"}
  - {id: o015, class: hooks on fabric and foam, source: crossref, query: "3D printed interlocking hooks mechanical fastener"}
  - {id: o016, class: hooks on fabric and foam, source: openalex, query: "ectoparasite claw attachment host hair"}
  - {id: o017, class: hooks on fabric and foam, source: s2, query: "sponge foam grasping gripper needle hook"}
  - {id: o018, class: hooks on fabric and foam, source: openalex, query: "beetle claw attachment rough fibrous substrate"}
  - {id: o019, class: hooks on fabric and foam, source: crossref, query: "seed hooks epizoochory attachment force"}
  - {id: o020, class: hooks on fabric and foam, source: s2, query: "hooked microstructure gripper fabric printed"}
  # corner and gap reach
  - {id: c001, class: corner and gap reach, source: arxiv, query: "narrow space gripper"}
  - {id: c002, class: corner and gap reach, source: arxiv, query: "slender gripper"}
  - {id: c003, class: corner and gap reach, source: arxiv, query: "tapered continuum robot"}
  - {id: c004, class: corner and gap reach, source: arxiv, query: "pointed fingertip"}
  - {id: c005, class: corner and gap reach, source: arxiv, query: "dish washing robot"}
  - {id: c006, class: corner and gap reach, source: arxiv, query: "wiping table"}
  - {id: c007, class: corner and gap reach, source: arxiv, query: "surface wiping"}
  - {id: c008, class: corner and gap reach, source: s2, query: "corner cleaning robot end effector"}
  - {id: c009, class: corner and gap reach, source: s2, query: "slender tapered probe 3D printed tendon-driven"}
  - {id: c010, class: corner and gap reach, source: s2, query: "tapered soft finger narrow gap grasping"}
  - {id: c011, class: corner and gap reach, source: s2, query: "gripper confined space narrow clearance printed"}
  - {id: c012, class: corner and gap reach, source: s2, query: "inside corner wiping robot tool"}
  - {id: c013, class: corner and gap reach, source: openalex, query: "aye-aye third finger foraging"}
  - {id: c014, class: corner and gap reach, source: openalex, query: "bird bill probing crevices foraging morphology"}
  - {id: c015, class: corner and gap reach, source: openalex, query: "shorebird bill tip probing sediment"}
  - {id: c016, class: corner and gap reach, source: crossref, query: "kiwi bill probing tip"}
  - {id: c017, class: corner and gap reach, source: crossref, query: "crevice foraging morphology lizard flattened"}
  - {id: c018, class: corner and gap reach, source: openalex, query: "insect proboscis insertion narrow flower tubes"}
  - {id: c019, class: corner and gap reach, source: crossref, query: "wedge-shaped fingertip insertion gripper thin gap"}
  - {id: c020, class: corner and gap reach, source: s2, query: "fingertip wedge insertion under object gripper printed"}
  - {id: c021, class: corner and gap reach, source: openalex, query: "woodpecker tongue barbed tip prey extraction"}
  - {id: c022, class: corner and gap reach, source: crossref, query: "tapered tendon-driven continuum manipulator 3D printed"}
  - {id: c023, class: corner and gap reach, source: s2, query: "bin picking gripper narrow gap slender fingers"}
  - {id: c024, class: corner and gap reach, source: openalex, query: "rhynchokinesis bill tip opening probing"}
  # zoology grounding
  - {id: z001, class: zoology grounding, source: openalex, query: "heel fat pad septa structure"}
  - {id: z002, class: zoology grounding, source: crossref, query: "plantar fat pad compartment septa mechanical"}
  - {id: z003, class: zoology grounding, source: s2, query: "heel pad microchamber macrochamber"}
  - {id: z004, class: zoology grounding, source: openalex, query: "elephant foot pad structure"}
  - {id: z005, class: zoology grounding, source: crossref, query: "canine digital pad structure"}
  - {id: z006, class: zoology grounding, source: openalex, query: "duck bill lamellae filter feeding morphology"}
  - {id: z007, class: zoology grounding, source: crossref, query: "Anatidae bill lamellae spacing"}
  - {id: z008, class: zoology grounding, source: s2, query: "duck bill lamellae particle retention"}
  - {id: z009, class: zoology grounding, source: openalex, query: "radula functional morphology feeding gastropod"}
  - {id: z010, class: zoology grounding, source: crossref, query: "radular tooth mechanical properties"}
  - {id: z011, class: zoology grounding, source: s2, query: "radula tooth wear substrate scraping"}
  - {id: z012, class: zoology grounding, source: openalex, query: "chiton radula teeth mineralised"}
  - {id: z013, class: zoology grounding, source: crossref, query: "radula tooth replacement ribbon"}
  - {id: z014, class: zoology grounding, source: openalex, query: "muscular hydrostat mechanics"}
  - {id: z015, class: zoology grounding, source: crossref, query: "muscular hydrostats tongues trunks tentacles"}
  - {id: z016, class: zoology grounding, source: s2, query: "muscular hydrostat tongue shape change"}
  - {id: z017, class: zoology grounding, source: s2, query: "lizard tongue hydrostatic prey adhesion"}
  # suggested by Francis 2026-10-14 (sources, not a pre-selection); full text through the `human`
  # source (the batch-1 run used Crossref title searches); `file:` is relative to the scout cache
  - {id: h01, class: grasp and wrap, source: human, file: human-suggested/2026-10-14-francis/caudal-vertebrae.pdf, query: "The functional morphology of caudal vertebrae in New World monkeys"}
  - {id: h02, class: grasp and wrap, source: human, file: human-suggested/2026-10-14-francis/prehensile-tail-myology.pdf, query: "Comparative and functional myology of the prehensile tail in New World monkeys"}
  - {id: h03, class: stiffness switching, source: human, file: human-suggested/2026-10-14-francis/protective-systems.pdf, query: "Structure and mechanical properties of selected protective systems in marine organisms"}
```
