# Scouting brief, batch 01

Written by the brick-curator (Claude Opus 5.5) for the Fable orchestrator, 2026-10-14 (plan
Task 16, Step 7; G0 evidence). `uv run biogripper scout brief --batch 1` checks this file;
`uv run biogripper scout run --brief experiments/scout/brief-01.md --batch 1 --workers 16`
runs one read-only Qwen scout worker per seed (`--mode plan`, pre-fetched hits,
`docs/decisions/2026-10-14-scout-workers-read-only.md`).

## Scope

Batch 1 is the first wide batch. Batch 0 wrote the cards the cycle-1 bricks cite (brittle-star
ossicle, lock and disc; fin ray; log spiral; beaded string; bird tendon lock; snake scale; Venus
flytrap). Batch 1 looks for mechanisms that are not in that set, or for printed evidence and new
parameters for it.

The targets are the twelve task-target pairs of spec section 6.1: wiping a flat tile, a
concave bowl, a convex pipe and an inside corner with a held microfibre cloth (S1 to S4);
carrying a centrifuge tube, a petri dish, a reagent bottle and a spatula through a brush
station under contact disturbance (I1 to I4); picking a flat and a crumpled cloth, a sponge
and a dish brush (M1 to M4). The bricks they need: segments and chains that wrap and conform,
locks and stiffening that hold under disturbance, tips and pads that wipe, brush and scrape,
wrists and compliant mounts that keep a pad flush on a curved or cornered surface, joints with
an integrated Dynamixel servo (decision D7, 2026-10-14), and slender, tapering or
self-steering structures that reach into gaps, corners and concave targets. Registry gaps:
`pad_bristle` has no source card (seed insect grooming combs and setae); `dxl_joint`,
`dxl_wrist`, `flexure`, `route`, `return_strip` and `spool` have no source card.

Breadth per the project brief: robotics, biology, biomechanics, soft robotics, compliant
mechanisms, prosthetics, origami-inspired design, tendon-driven systems, FDM printing.
Biology seeds go mostly to OpenAlex and Crossref; robotics and printing seeds mostly to arXiv
and Semantic Scholar.

## Mechanism classes

Grasp and wrap (segments and chains). Multi-segment appendages that close around objects of
varied size: prehensile tails, trunks, tentacles, tarsal chains, rolling-contact and
underactuated finger chains, tendril coiling. Wanted: segment geometry, joint type, tendon
routing, taper.

Lock and hold. Mechanisms that hold a pose or a grip with little or no power: catch
connective tissue, claw and tarsal locks, interlocking hooks, ratchets, friction locks,
self-locking tendon sheaths, prosthetic locking joints.

Stiffness switching. Changing bending stiffness on demand without vacuum: layer and fibre
jamming by tendon tension, antagonistic tendon co-contraction, sliding plates, interlocking
scales, tensegrity, variable-length lever arms.

Conforming pads and skins. Fingertip and palm pads that spread contact over curved or
uneven surfaces: digital pads, foot pads, fingertip ridges, foam-like lattices, hierarchical
fibrillar pads, fluid-free compliant skins.

Scraping and wiping organs. Organs that remove material from a surface by contact: cat and
cattle tongue papillae, radula teeth, mandibles, beaks, gill rakers, baleen, claw scraping,
mouthpart wiping.

Bristle and comb arrays. Arrays of setae, combs and brushes: insect antenna cleaners,
tarsal grooming combs, bee pollen brushes, honey-possum and bat tongue hairs, mammal
grooming claws, bird preening; printed bristle and brush geometries.

Debris capture. Structures that collect and retain particles: filter feeders, gill rakers,
pollen baskets, sticky or hooked hairs, cleaning of fur and feathers.

Adhesion without vacuum. Friction and interlocking grip without suction: microspines,
claws on rough surfaces, wet-friction pads, tree-frog toe pads, beetle setae, hooked burrs.
Gecko-type dry adhesion is in scope only with a printable route.

Reach into narrow spaces. Slender, tapering, telescoping or self-steering structures for
gaps, corners and occluded spots: ovipositors, proboscises, tongues, snakes, worms,
continuum and concentric-tube robots, growing (eversion) robots, tapered tendon-driven
probes.

Wrists and compliant mounts. Passive and tendon-driven compliant wrists that let a pad or
finger align to a surface: remote centre compliance, vertebrate wrist and ankle,
cockroach and insect leg joints, compliant universal joints, origami wrists.

Dynamixel-integrated joints. Segment and wrist joints with a servo as direct-drive joint,
combinations of a servo proximal joint with a tendon-driven distal chain, open-source printed
hands and grippers driven by Dynamixel servos.

Media handling. Mechanisms for picking and holding cloth, sponge and brush handles: pinch
and scoop of thin sheets, cloth separation, gripping deformable foam, insect and bird beak
handling of fibrous material.

Compliant mechanisms, origami and prosthetics. Monolithic flexure joints, lattice and
metamaterial fingers, origami and kirigami grippers, body-powered and printed prosthetic
hands, whiffletree and differential tendon routing.

## Promotion criteria

The six criteria of `.claude/agents/brick-curator.md`:
1. Printable at 5 to 150 mm on FDM in TPU 95A, PETG or PLA, with at least one resolved
   reference showing a built or printed version, or a plain mechanical argument why a coupon
   will print.
2. Actuation by tendon, a Dynamixel servo integrated in the brick (servo model from
   `hardware/servos.yaml`), a combination, passive deflection or the host jaw; mechanical, not
   chemical; no pneumatics, SMA or EAP.
3. A parameter set of at most eight that one build123d template can span.
4. At least one resolved reference for the mechanism itself.
5. Not a duplicate of an existing brick; a variant of one is a `merge`.
6. Relevance to the task set: conforming to curved surfaces, reaching into corners, gaps and
   concave targets, holding media under contact disturbance, carrying instruments, scraping
   or brushing.

Workers record pneumatic, vacuum, SMA and hydraulic actuation truthfully; such cards are not
dropped by the worker, the curator decides.

## Yield target

At least 40 verified cards (G0), with at least one verified card in each of: bristle and comb
arrays (for `pad_bristle`), Dynamixel-integrated joints, reach into narrow spaces, wrists and
compliant mounts, scraping and wiping organs.

## Query seeds

208 seeds over thirteen classes, 16 per class, plus three seeds h01 to h03 for the papers
Francis suggested on 2026-10-14 (German 1982; Lemelin 1995; Naleway et al. 2016); sources balanced over OpenAlex, Semantic
Scholar, Crossref and arXiv.

The arXiv seeds are two to four words: the arXiv search ANDs every word of the query
(`all:w1 AND all:w2 ...`), and the first, longer phrasings returned no hits. Each arXiv query
below was checked for at least one hit on 2026-10-14 before the run.

```yaml
classes:
  - grasp and wrap
  - lock and hold
  - stiffness switching
  - conforming pads and skins
  - scraping and wiping organs
  - bristle and comb arrays
  - debris capture
  - adhesion without vacuum
  - reach into narrow spaces
  - wrists and compliant mounts
  - dynamixel-integrated joints
  - media handling
  - compliant mechanisms origami and prosthetics
seeds:
  # grasp and wrap
  - {id: s001, class: grasp and wrap, source: openalex, query: "prehensile tail biomechanics grasping"}
  - {id: s002, class: grasp and wrap, source: openalex, query: "octopus arm bending wrapping kinematics"}
  - {id: s003, class: grasp and wrap, source: s2, query: "elephant trunk grasping biomechanics"}
  - {id: s004, class: grasp and wrap, source: arxiv, query: "elephant trunk robot"}
  - {id: s005, class: grasp and wrap, source: crossref, query: "chameleon tail prehensile coiling"}
  - {id: s006, class: grasp and wrap, source: arxiv, query: "underactuated tendon finger"}
  - {id: s007, class: grasp and wrap, source: s2, query: "rolling contact joint finger 3D printed"}
  - {id: s008, class: grasp and wrap, source: openalex, query: "plant tendril coiling mechanics"}
  - {id: s009, class: grasp and wrap, source: arxiv, query: "tendril robot"}
  - {id: s010, class: grasp and wrap, source: crossref, query: "insect tarsus claw grasping mechanics"}
  - {id: s011, class: grasp and wrap, source: s2, query: "monkey tail inspired soft gripper"}
  - {id: s012, class: grasp and wrap, source: arxiv, query: "wrapping gripper"}
  - {id: s013, class: grasp and wrap, source: crossref, query: "bird foot perching grasp mechanism robot"}
  - {id: s014, class: grasp and wrap, source: openalex, query: "snake constriction coiling force"}
  - {id: s015, class: grasp and wrap, source: s2, query: "caterpillar proleg grasping"}
  - {id: s016, class: grasp and wrap, source: arxiv, query: "twining gripper"}
  # lock and hold
  - {id: s017, class: lock and hold, source: openalex, query: "echinoderm catch connective tissue mechanics"}
  - {id: s018, class: lock and hold, source: crossref, query: "sea urchin spine catch apparatus"}
  - {id: s019, class: lock and hold, source: s2, query: "tendon locking mechanism robotic hand passive hold"}
  - {id: s020, class: lock and hold, source: arxiv, query: "self-locking gripper"}
  - {id: s021, class: lock and hold, source: openalex, query: "beetle elytra locking microstructure"}
  - {id: s022, class: lock and hold, source: crossref, query: "insect wing coupling hooks hamuli"}
  - {id: s023, class: lock and hold, source: s2, query: "bat roosting passive digital locking"}
  - {id: s024, class: lock and hold, source: arxiv, query: "ratchet robotic finger"}
  - {id: s025, class: lock and hold, source: openalex, query: "mantis raptorial foreleg locking grasp"}
  - {id: s026, class: lock and hold, source: crossref, query: "click beetle latch mechanism"}
  - {id: s027, class: lock and hold, source: arxiv, query: "tendon clutch finger"}
  - {id: s028, class: lock and hold, source: s2, query: "prosthetic hand locking mechanism body-powered"}
  - {id: s029, class: lock and hold, source: openalex, query: "interlocking suture joints biological"}
  - {id: s030, class: lock and hold, source: s2, query: "bistable compliant mechanism gripper 3D printed"}
  - {id: s031, class: lock and hold, source: crossref, query: "flea catapult latch resilin"}
  - {id: s032, class: lock and hold, source: arxiv, query: "latching gripper"}
  # stiffness switching
  - {id: s033, class: stiffness switching, source: arxiv, query: "layer jamming tendon"}
  - {id: s034, class: stiffness switching, source: s2, query: "fibre jamming variable stiffness finger"}
  - {id: s035, class: stiffness switching, source: openalex, query: "antagonistic tendon co-contraction stiffness finger"}
  - {id: s036, class: stiffness switching, source: arxiv, query: "tensegrity spine robot"}
  - {id: s037, class: stiffness switching, source: crossref, query: "fish scale armour flexibility stiffness"}
  - {id: s038, class: stiffness switching, source: openalex, query: "pangolin scales overlapping articulation"}
  - {id: s039, class: stiffness switching, source: s2, query: "interlocking chain mail variable stiffness printed"}
  - {id: s040, class: stiffness switching, source: arxiv, query: "variable stiffness continuum robot"}
  - {id: s041, class: stiffness switching, source: crossref, query: "sea cucumber dermis stiffness change"}
  - {id: s042, class: stiffness switching, source: openalex, query: "hydrostatic skeleton muscle stiffness worm"}
  - {id: s043, class: stiffness switching, source: s2, query: "variable stiffness mechanism tendon-driven soft robot"}
  - {id: s044, class: stiffness switching, source: arxiv, query: "metamaterial gripper"}
  - {id: s045, class: stiffness switching, source: crossref, query: "armadillo osteoderm flexible armour"}
  - {id: s046, class: stiffness switching, source: arxiv, query: "variable stiffness joint"}
  - {id: s047, class: stiffness switching, source: s2, query: "boxfish carapace scute"}
  - {id: s048, class: stiffness switching, source: openalex, query: "vertebrate intervertebral disc stiffness bending"}
  # conforming pads and skins
  - {id: s049, class: conforming pads and skins, source: openalex, query: "human fingertip pulp mechanics contact"}
  - {id: s050, class: conforming pads and skins, source: crossref, query: "fingerprint ridges friction grip"}
  - {id: s051, class: conforming pads and skins, source: s2, query: "soft fingertip lattice 3D printed TPU"}
  - {id: s052, class: conforming pads and skins, source: arxiv, query: "compliant fingertip design"}
  - {id: s053, class: conforming pads and skins, source: openalex, query: "mammal foot pad structure cushioning"}
  - {id: s054, class: conforming pads and skins, source: crossref, query: "cat paw pad mechanics"}
  - {id: s055, class: conforming pads and skins, source: s2, query: "tree frog toe pad hexagonal friction"}
  - {id: s056, class: conforming pads and skins, source: arxiv, query: "hexagonal friction pad"}
  - {id: s057, class: conforming pads and skins, source: openalex, query: "primate palm friction ridged skin"}
  - {id: s058, class: conforming pads and skins, source: arxiv, query: "lattice soft fingertip"}
  - {id: s059, class: conforming pads and skins, source: crossref, query: "insect arolium pad attachment"}
  - {id: s060, class: conforming pads and skins, source: s2, query: "conformable gripper pad uneven surfaces"}
  - {id: s061, class: conforming pads and skins, source: openalex, query: "starfish tube feet attachment"}
  - {id: s062, class: conforming pads and skins, source: arxiv, query: "pin array gripper"}
  - {id: s063, class: conforming pads and skins, source: crossref, query: "woodpecker skull cushioning sponge bone"}
  - {id: s064, class: conforming pads and skins, source: s2, query: "printed soft skin anisotropic friction gripper"}
  # scraping and wiping organs
  - {id: s065, class: scraping and wiping organs, source: openalex, query: "cat tongue papillae grooming mechanics"}
  - {id: s066, class: scraping and wiping organs, source: s2, query: "cat tongue papillae grooming 3D printed"}
  - {id: s067, class: scraping and wiping organs, source: crossref, query: "mollusc radula scraping mechanics"}
  - {id: s068, class: scraping and wiping organs, source: openalex, query: "limpet radula teeth feeding"}
  - {id: s069, class: scraping and wiping organs, source: arxiv, query: "radula"}
  - {id: s070, class: scraping and wiping organs, source: s2, query: "sea urchin Aristotle's lantern grasping"}
  - {id: s071, class: scraping and wiping organs, source: crossref, query: "parrotfish beak scraping"}
  - {id: s072, class: scraping and wiping organs, source: openalex, query: "cattle tongue papillae prehension"}
  - {id: s073, class: scraping and wiping organs, source: s2, query: "giraffe tongue prehensile"}
  - {id: s074, class: scraping and wiping organs, source: crossref, query: "snail feeding rasping mechanics"}
  - {id: s075, class: scraping and wiping organs, source: arxiv, query: "robotic wiping surface"}
  - {id: s076, class: scraping and wiping organs, source: openalex, query: "insect mandible cutting edge wear"}
  - {id: s077, class: scraping and wiping organs, source: s2, query: "tongue inspired soft robot surface cleaning"}
  - {id: s078, class: scraping and wiping organs, source: arxiv, query: "robot scraping tool"}
  - {id: s079, class: scraping and wiping organs, source: crossref, query: "fish teeth scraping algae feeding mechanics"}
  - {id: s080, class: scraping and wiping organs, source: openalex, query: "sloth claw grooming"}
  # bristle and comb arrays
  - {id: s081, class: bristle and comb arrays, source: s2, query: "insect antenna cleaning comb mechanics"}
  - {id: s082, class: bristle and comb arrays, source: openalex, query: "ant antenna cleaner strigil"}
  - {id: s083, class: bristle and comb arrays, source: crossref, query: "insect grooming tarsal comb setae"}
  - {id: s084, class: bristle and comb arrays, source: openalex, query: "honeybee pollen brush hairs grooming"}
  - {id: s085, class: bristle and comb arrays, source: arxiv, query: "bristle robot"}
  - {id: s086, class: bristle and comb arrays, source: s2, query: "fly leg grooming setae particle removal"}
  - {id: s087, class: bristle and comb arrays, source: crossref, query: "honey possum tongue brush nectar"}
  - {id: s088, class: bristle and comb arrays, source: openalex, query: "bat tongue hairs nectar feeding"}
  - {id: s089, class: bristle and comb arrays, source: s2, query: "bristlebot printed bristles locomotion"}
  - {id: s090, class: bristle and comb arrays, source: arxiv, query: "3D printed hair"}
  - {id: s091, class: bristle and comb arrays, source: crossref, query: "bird preening feather cleaning beak"}
  - {id: s092, class: bristle and comb arrays, source: openalex, query: "mosquito antenna cleaning comb"}
  - {id: s093, class: bristle and comb arrays, source: s2, query: "lemur toothcomb grooming"}
  - {id: s094, class: bristle and comb arrays, source: arxiv, query: "brushing robot"}
  - {id: s095, class: bristle and comb arrays, source: crossref, query: "3D printed hair FDM stringing bristles"}
  - {id: s096, class: bristle and comb arrays, source: openalex, query: "honeybee tongue hairs viscous fluid"}
  # debris capture
  - {id: s097, class: debris capture, source: openalex, query: "gill rakers filter feeding particle capture"}
  - {id: s098, class: debris capture, source: crossref, query: "baleen filter mechanics"}
  - {id: s099, class: debris capture, source: s2, query: "manta ray filtration cross-step"}
  - {id: s100, class: debris capture, source: openalex, query: "bee pollen basket corbicula"}
  - {id: s101, class: debris capture, source: arxiv, query: "bioinspired cleaning robot"}
  - {id: s102, class: debris capture, source: crossref, query: "flamingo bill filter lamellae"}
  - {id: s103, class: debris capture, source: s2, query: "barnacle cirri feeding net"}
  - {id: s104, class: debris capture, source: openalex, query: "duck bill lamellae filter feeding"}
  - {id: s105, class: debris capture, source: arxiv, query: "net gripper"}
  - {id: s106, class: debris capture, source: crossref, query: "self-cleaning surfaces insect legs particle"}
  - {id: s107, class: debris capture, source: s2, query: "caddisfly larva net capture"}
  - {id: s108, class: debris capture, source: openalex, query: "anteater tongue capture insects"}
  - {id: s109, class: debris capture, source: arxiv, query: "scooping gripper"}
  - {id: s110, class: debris capture, source: crossref, query: "pelican pouch scooping"}
  - {id: s111, class: debris capture, source: s2, query: "hooked hairs burr capture"}
  - {id: s112, class: debris capture, source: openalex, query: "dust removal insect cuticle grooming efficiency"}
  # adhesion without vacuum
  - {id: s113, class: adhesion without vacuum, source: arxiv, query: "microspine gripper"}
  - {id: s114, class: adhesion without vacuum, source: s2, query: "insect claw interlocking rough surface attachment"}
  - {id: s115, class: adhesion without vacuum, source: openalex, query: "beetle tarsal setae attachment"}
  - {id: s116, class: adhesion without vacuum, source: crossref, query: "remora suction disc lamellae friction"}
  - {id: s117, class: adhesion without vacuum, source: arxiv, query: "remora"}
  - {id: s118, class: adhesion without vacuum, source: s2, query: "gecko adhesive 3D printed mould"}
  - {id: s119, class: adhesion without vacuum, source: openalex, query: "burdock hook velcro attachment mechanics"}
  - {id: s120, class: adhesion without vacuum, source: crossref, query: "clingfish attachment friction"}
  - {id: s121, class: adhesion without vacuum, source: arxiv, query: "dry adhesive gripper"}
  - {id: s122, class: adhesion without vacuum, source: s2, query: "climbing plant hooks attachment"}
  - {id: s123, class: adhesion without vacuum, source: openalex, query: "wet adhesion torrent frog"}
  - {id: s124, class: adhesion without vacuum, source: crossref, query: "squirrel claw climbing"}
  - {id: s125, class: adhesion without vacuum, source: arxiv, query: "claw perching gripper"}
  - {id: s126, class: adhesion without vacuum, source: s2, query: "anisotropic friction pad printed scales"}
  - {id: s127, class: adhesion without vacuum, source: openalex, query: "mushroom-shaped microstructures adhesion"}
  - {id: s128, class: adhesion without vacuum, source: crossref, query: "cockroach tarsal adhesion friction"}
  # reach into narrow spaces
  - {id: s129, class: reach into narrow spaces, source: arxiv, query: "tendon-driven continuum robot printed"}
  - {id: s130, class: reach into narrow spaces, source: openalex, query: "wood wasp ovipositor steering"}
  - {id: s131, class: reach into narrow spaces, source: crossref, query: "ovipositor reciprocating valves insertion"}
  - {id: s132, class: reach into narrow spaces, source: arxiv, query: "ovipositor"}
  - {id: s133, class: reach into narrow spaces, source: s2, query: "butterfly proboscis coiling uncoiling"}
  - {id: s134, class: reach into narrow spaces, source: openalex, query: "woodpecker tongue hyoid apparatus"}
  - {id: s135, class: reach into narrow spaces, source: arxiv, query: "everting vine robot"}
  - {id: s136, class: reach into narrow spaces, source: s2, query: "concentric tube robot design"}
  - {id: s137, class: reach into narrow spaces, source: crossref, query: "earthworm burrowing peristalsis"}
  - {id: s138, class: reach into narrow spaces, source: arxiv, query: "snake robot confined spaces"}
  - {id: s139, class: reach into narrow spaces, source: openalex, query: "chameleon tongue projection"}
  - {id: s140, class: reach into narrow spaces, source: s2, query: "telescoping mechanism 3D printed robot arm"}
  - {id: s141, class: reach into narrow spaces, source: arxiv, query: "telescoping arm"}
  - {id: s142, class: reach into narrow spaces, source: crossref, query: "hummingbird tongue nectar trapping"}
  - {id: s143, class: reach into narrow spaces, source: s2, query: "notched tube continuum wrist minimally invasive"}
  - {id: s144, class: reach into narrow spaces, source: arxiv, query: "continuum robot cleaning"}
  # wrists and compliant mounts
  - {id: s145, class: wrists and compliant mounts, source: arxiv, query: "passive compliant wrist"}
  - {id: s146, class: wrists and compliant mounts, source: s2, query: "remote center compliance device design"}
  - {id: s147, class: wrists and compliant mounts, source: openalex, query: "human wrist carpal kinematics"}
  - {id: s148, class: wrists and compliant mounts, source: crossref, query: "compliant universal joint flexure 3D printed"}
  - {id: s149, class: wrists and compliant mounts, source: arxiv, query: "tendon-driven wrist"}
  - {id: s150, class: wrists and compliant mounts, source: s2, query: "origami wrist joint robot"}
  - {id: s151, class: wrists and compliant mounts, source: openalex, query: "insect leg joint passive compliance"}
  - {id: s152, class: wrists and compliant mounts, source: arxiv, query: "compliant wrist wiping"}
  - {id: s153, class: wrists and compliant mounts, source: crossref, query: "ankle joint compliance biomechanics prosthetic foot"}
  - {id: s154, class: wrists and compliant mounts, source: s2, query: "prosthetic wrist flexion passive compliant"}
  - {id: s155, class: wrists and compliant mounts, source: openalex, query: "vertebrate neck vertebrae flexibility range"}
  - {id: s156, class: wrists and compliant mounts, source: arxiv, query: "compliant end effector surface"}
  - {id: s157, class: wrists and compliant mounts, source: crossref, query: "tensegrity joint wrist robot"}
  - {id: s158, class: wrists and compliant mounts, source: s2, query: "spherical compliant mechanism 3D printed"}
  - {id: s159, class: wrists and compliant mounts, source: arxiv, query: "parallel continuum wrist"}
  - {id: s160, class: wrists and compliant mounts, source: openalex, query: "bird neck vertebrae stabilization head"}
  # dynamixel-integrated joints
  - {id: s161, class: dynamixel-integrated joints, source: arxiv, query: "open-source robot hand"}
  - {id: s162, class: dynamixel-integrated joints, source: arxiv, query: "low-cost dexterous hand"}
  - {id: s163, class: dynamixel-integrated joints, source: s2, query: "Dynamixel servo gripper design 3D printed"}
  - {id: s164, class: dynamixel-integrated joints, source: arxiv, query: "direct drive gripper"}
  - {id: s165, class: dynamixel-integrated joints, source: crossref, query: "servo driven underactuated gripper linkage"}
  - {id: s166, class: dynamixel-integrated joints, source: s2, query: "hybrid servo tendon finger proximal joint"}
  - {id: s167, class: dynamixel-integrated joints, source: arxiv, query: "series elastic actuator printed"}
  - {id: s168, class: dynamixel-integrated joints, source: openalex, query: "biarticular muscle robot joint coupling"}
  - {id: s169, class: dynamixel-integrated joints, source: arxiv, query: "low-cost robot arm teleoperation"}
  - {id: s170, class: dynamixel-integrated joints, source: s2, query: "rolling contact knee joint robot servo"}
  - {id: s171, class: dynamixel-integrated joints, source: crossref, query: "compliant joint servo finger impact"}
  - {id: s172, class: dynamixel-integrated joints, source: arxiv, query: "quasi-direct drive gripper"}
  - {id: s173, class: dynamixel-integrated joints, source: openalex, query: "human finger extensor mechanism tendon"}
  - {id: s174, class: dynamixel-integrated joints, source: s2, query: "anthropomorphic finger servo tendon combined actuation"}
  - {id: s175, class: dynamixel-integrated joints, source: arxiv, query: "modular robot joint servo"}
  - {id: s176, class: dynamixel-integrated joints, source: crossref, query: "insect leg muscle joint torque"}
  # media handling
  - {id: s177, class: media handling, source: arxiv, query: "cloth grasping gripper"}
  - {id: s178, class: media handling, source: arxiv, query: "fabric gripper"}
  - {id: s179, class: media handling, source: s2, query: "textile grasping end effector single layer"}
  - {id: s180, class: media handling, source: crossref, query: "garment handling gripper"}
  - {id: s181, class: media handling, source: arxiv, query: "sponge grasping"}
  - {id: s182, class: media handling, source: openalex, query: "bird beak nest material manipulation"}
  - {id: s183, class: media handling, source: s2, query: "crumpled cloth grasp point gripper"}
  - {id: s184, class: media handling, source: arxiv, query: "cloth edge tactile"}
  - {id: s185, class: media handling, source: crossref, query: "pinch grasp thin flat object fingernail"}
  - {id: s186, class: media handling, source: openalex, query: "spider silk handling leg combs"}
  - {id: s187, class: media handling, source: s2, query: "fingernail inspired gripper thin object"}
  - {id: s188, class: media handling, source: arxiv, query: "scooping grasp"}
  - {id: s189, class: media handling, source: crossref, query: "tool handle grasping power grasp prosthetic"}
  - {id: s190, class: media handling, source: openalex, query: "weaver bird knot nest building"}
  - {id: s191, class: media handling, source: s2, query: "needle gripper textile"}
  - {id: s192, class: media handling, source: arxiv, query: "robot brush tool use"}
  # compliant mechanisms, origami and prosthetics
  - {id: s193, class: compliant mechanisms origami and prosthetics, source: arxiv, query: "origami gripper"}
  - {id: s194, class: compliant mechanisms origami and prosthetics, source: s2, query: "kirigami gripper grasp"}
  - {id: s195, class: compliant mechanisms origami and prosthetics, source: arxiv, query: "Yoshimura origami robot"}
  - {id: s196, class: compliant mechanisms origami and prosthetics, source: crossref, query: "monolithic compliant gripper flexure hinge"}
  - {id: s197, class: compliant mechanisms origami and prosthetics, source: s2, query: "3D printed compliant mechanism TPU flexure fatigue"}
  - {id: s198, class: compliant mechanisms origami and prosthetics, source: openalex, query: "earwig wing folding"}
  - {id: s199, class: compliant mechanisms origami and prosthetics, source: crossref, query: "ladybird wing folding origami"}
  - {id: s200, class: compliant mechanisms origami and prosthetics, source: arxiv, query: "tendon routing hand"}
  - {id: s201, class: compliant mechanisms origami and prosthetics, source: s2, query: "3D printed prosthetic hand body-powered"}
  - {id: s202, class: compliant mechanisms origami and prosthetics, source: openalex, query: "adaptive prosthetic hand compliant fingers"}
  - {id: s203, class: compliant mechanisms origami and prosthetics, source: arxiv, query: "metamaterial finger"}
  - {id: s204, class: compliant mechanisms origami and prosthetics, source: crossref, query: "leaf hinge plant movement compliant"}
  - {id: s205, class: compliant mechanisms origami and prosthetics, source: s2, query: "bird of paradise flower valvular pollination compliant"}
  - {id: s206, class: compliant mechanisms origami and prosthetics, source: arxiv, query: "lattice finger soft"}
  - {id: s207, class: compliant mechanisms origami and prosthetics, source: openalex, query: "ligament joint human finger collateral"}
  - {id: s208, class: compliant mechanisms origami and prosthetics, source: crossref, query: "living hinge 3D printed polypropylene PETG fatigue"}
  # suggested by Francis 2026-10-14 (sources, not a pre-selection). Source `human`: no search; the
  # `file:` field names the supplied PDF (or text file), absolute or relative to the scout cache
  # (state/scout-cache/), and the worker gets its full text (pdftotext, extracted once into
  # state/scout-cache/human-text/). `query` is the paper's title. The batch-1 run (2026-10-14) used
  # Crossref title searches for these three, before the `human` source existed.
  - {id: h01, class: grasp and wrap, source: human, file: human-suggested/2026-10-14-francis/caudal-vertebrae.pdf, query: "The functional morphology of caudal vertebrae in New World monkeys"}
  - {id: h02, class: grasp and wrap, source: human, file: human-suggested/2026-10-14-francis/prehensile-tail-myology.pdf, query: "Comparative and functional myology of the prehensile tail in New World monkeys"}
  - {id: h03, class: stiffness switching, source: human, file: human-suggested/2026-10-14-francis/protective-systems.pdf, query: "Structure and mechanical properties of selected protective systems in marine organisms"}
```
