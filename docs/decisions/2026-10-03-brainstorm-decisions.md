# Decisions of the 2026-10-03 brainstorm

Decided by Francis wyffels with Clairo (Fable 5.1), 2026-10-03, in four question rounds and
a five-round point-by-point review of the spec. Format of every later entry in this folder:
Decision, Why, Consequences, Decided by.

## Scope and outcome
- Decision: primary outcome is a paper whose contribution is the agentic design loop; the
  reusable kit is second, fully documented inside the cycle. Why: the agent loop and measured
  sim-to-real evidence carry the novelty; BioBRICKS reviewers called modularity plus
  bio-inspiration alone "not novel". Consequences: pre-registered trials, catalogue and
  tutorial are G3 evidence.
- Decision: task domain is wetlab labware first, deformables (cloth, cable, bag) second.
  Why: fragile, standardised geometry where compliant wrapping and locking bricks have an
  edge; cloth is the group's strongest record. Consequences: 7 labware, 2 EGAD, 3 deformable
  objects; deformables outside H3.
- Decision: fingers on existing grippers and complete grippers on the cobot flange; one
  `wrist` brick as a stretch goal that enters the search only if G1 passes on time.
  Consequences: wrist go/no-go at G1.
- Decision: tendon via Dynamixel is the default actuation; passive bricks driven by the host
  jaw are allowed; no pneumatics, SMA or HASEL. Consequences: spool and host_jaw actuator bricks.

## Sources
- Decision: the Nijs thesis is brittle-star work.

## Venue, people, compute, hardware
- Decision: IROS 2027, deadline 2027-03-01; execution starts mid-October 2026; gates G0 to G4
  as in the spec. Why: Francis's choice of forcing function. Consequences: a five-month cycle,
  four-gripper fallback pre-registered.
- Decision: Francis with the agents; Remko Proesmans carries hardware integration.
- Decision: Mammoet runs Claude Code with Opus 5.5 and a local Qwen3.8-27B behind an
  OpenAI-compatible server; simulators, slicer and printer access are installed in Task 4.
- Decision: hardware on hand: H2S on the LAN with TPU 95A, PLA, PETG; Dynamixel servos and
  U2D2 (inventory pending, XL330-M288 assumed); two TESOLLO DG-2F; Robotiq 2F-85 on a UR;
  labware objects.
- Decision: sensing depth decided at G1 with Remko: sensor-pocket brick only, or instrumented
  fingertips through Halberd.

## Method
- Decision: grammar first, agents search it; blind sampling and evolutionary search over the
  same grammar are the ablations, 100 candidates per arm; agent arm is ten rounds of ten.
- Decision: the library is not limited by human bias: every printable brick from the
  prior-art scout is implemented before G1 (tendon ratchet, beaded-string jamming, log-spiral
  segment, bistable snap tip, scale skin) next to the four in-lab families.
- Decision: agents change parameters and tree only; build123d plus MuJoCo; M3 heat-set
  inserts plus 2 mm pins.
- Decision: composite score drives search (success 0.50, hold margin 0.15, damage 0.15,
  cost 0.10, effort 0.10), Pareto fronts reported; calibration with the UR force/torque sensor
  and a hanging scale, 20% acceptance.
- Decision: H1 as written (an agent design beats every commercial baseline pooled and on 6 of
  12 objects).

- Decision (after the 2026-10-03 review): designer isolation is enforced by ordering. The
  agent arm runs its ten rounds first; the blind and evolutionary arms run afterwards into
  `experiments/arms/`; an audit greps the round folders before the arms start. Why: an
  instruction alone cannot stop an agent with file tools from reading a CSV next to its own.
  Consequences: Task 21 order, `experiments/arms/`, `isolation-audit.txt`.
- Decision (after the 2026-10-03 review): one fallback rule. If fewer than six grippers are
  assembled by 2027-01-20, drop the Realman hand first, then the lowest-ranked printed design;
  Robotiq and DG-2F stay so H1 keeps two commercial baselines; never below four grippers. Why:
  the spec carried three different fallbacks. Consequences: spec sections 10 and 12,
  experiment-registrar, `prereg-v1`.

## Real-world block
- Decision: six grippers (three printed agent designs; Robotiq 2F-85 stock fingers; DG-2F
  stock fingertips; Realman RM56S2B-2R hand), 12 objects, 10 trials, about 720 grasps. The
  blind-search design is printed only if the January budget allows.
- Decision: the arm is a declared nuisance variable (Robotiq and DG-2F on the UR, the hand on
  the RM75), same scripted poses on every arm.
- Decision: the runner scores live; a second rater scores a pre-sampled 20% from video, blind
  to the design; video rating wins on disagreement.
- Decision: panel trio (Asfour, Kuppuswamy, De Baets) at G2, full panel at G4.
