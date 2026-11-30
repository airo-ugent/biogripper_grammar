# Glossary for the daily report

Plain-word explanations of the terms the daily report cannot avoid, for a reader who knows the
project only from its one-paragraph description. The writer copies the wording of an entry into
the report's terms list when the term appears in the text. One line per term; no numbers that
go stale.

- **Brick**: one reusable 3D-printable part of a gripper, such as a finger segment, a fingertip pad or a wrist joint, with a few adjustable dimensions.
- **Bio-block card**: a one-page summary of a mechanism found in an animal or plant (for example the brittle star's arm), with its source papers; promising cards are turned into bricks.
- **Library**: the set of bricks the design search may use; it is frozen once the bricks have been printed and checked.
- **Archive and MAP-Elites**: MAP-Elites is a search method that keeps the best design found so far in each of many categories instead of a single winner; the archive is that table of best designs.
- **Elite**: the best design found so far in one category of an archive.
- **Cell and descriptor**: a descriptor is a measurable trait used to sort designs (for example how stiff a finger is); a cell is one category, a range of values on each descriptor.
- **Gate (G0 to G4)**: a dated go or no-go review by Francis; G0 is the working set-up, G1 the frozen library and protocol, G2 the chosen designs, G3 the finished trials, G4 the paper draft.
- **Coupon and coupon plate**: a coupon is a small printed test piece of one brick, measured on the bench to tune the simulation; a coupon plate is one print job carrying several coupons.
- **Calibration batch (tranche)**: a group of coupon plates printed and measured together; the first batch covers the bricks every design so far uses, later batches the rest.
- **Pre-registration**: the written experiment protocol (tasks, scores, statistics) fixed before the trials, so the results cannot steer the method.
- **Silence rule**: a question put to Francis with a recommendation and a date; if no answer has come by that date, the recommendation is taken and recorded.
- **Blind arm**: a comparison search that draws random designs, to show what the guided search adds.
- **Library run**: a final search over the frozen library after the comparison searches, to fill the archive as far as the bricks allow.
- **Fixture and digital twin**: a fixture is the real test object the robot cleans (a bowl, a pipe, a corner); its digital twin is the same object in the simulation.
- **Readiness**: the check that a design can be printed, assembled and mounted as drawn, with the evidence for each step.
- **DfM (design for manufacturing)**: the part of the readiness check that looks for features the printer cannot make well, such as walls that are too thin or overhangs that sag.
- **Root**: the base block of a finger that bolts the finger to the palm.
- **Segment**: one link of a finger between two bends; a finger is a chain of segments.
- **Tip and pad**: the tip is the last part of a finger; the pad is the contact surface on it that touches what is being cleaned or held.
- **Wrist**: a compliant joint between the robot arm and the gripper that lets the gripper give way and follow a surface.
- **Palm**: the plate that carries the fingers and the motor, and mounts on the wrist.
- **Tendon and spool**: a tendon is a cord or strip that runs along a finger and curls it when pulled; the spool is the reel on the motor that pulls it.
- **Flexure**: a thin, springy section of printed plastic that bends instead of a hinge.
- **Fin ray**: a finger shaped like a fish fin, a triangle of two flexible walls and cross ribs that wraps around an object when pushed.
- **Vertebra chain**: a finger made of short stacked links, like a spine or a brittle star's arm, that curls when its tendon is pulled.
- **Servo joint (Dynamixel XL330, XM430)**: a finger joint driven by a small robot motor with its own position control; the XL330 is the small model, the XM430 the larger and stronger one.
- **H2D printer**: the lab's Bambu Lab H2D, a two-nozzle 3D printer that the agents start and watch through its camera; it prints most parts of this project.
- **P1S**: the lab's second Bambu Lab printer; the agents cannot start it or watch it through a camera, so a person starts its jobs by hand from a USB stick.
- **Scraper lip**: the soft, tooth-shaped edge of the corner-scraper fingertip; pre-bent means it is printed slightly bent so that it stands straight once pressed.
- **Merge and tests**: a merge adds an agent's finished work to the project's shared code; the tests are automatic checks run on that code.
- **UR5e and RM75**: the robot arms that carry the grippers; the UR5e (Universal Robots) is the one in the simulation and the lab, the RM75 (Realman) is a second lab arm.
- **Robotiq 2F-85**: a commercial two-finger parallel gripper, one of the off-the-shelf grippers the printed ones are compared against.
- **TPU and PETG**: the two printing plastics; TPU is soft and rubbery (pads, flexures), PETG is stiff and tough (frames, links).
- **Simulation**: MuJoCo, a physics program that predicts how a design bends, grips and wipes before it is printed.
- **The orchestrator and its agents**: the orchestrator is the main AI agent (Claude) that runs the plan day and night; it hands specialist jobs (design, CAD, simulation, writing, review) to Claude Opus sub-agents.
- **Qwen**: a language model running on the lab's own GPUs; it drafts many design proposals and literature summaries cheaply, and Claude checks and selects them.
- **Tokens**: the units of text a language model reads and writes; the token count is the measure of how much the AI work used.
- **Simulated test (bench)**: in the simulation, the standard experiment that scores every variant of one part type; for finger segments it is a grasp of a cylinder, for pads a drag over a surface, for wrists a load at the tool. The lab bench is the real test table where a printed finger is assembled and filmed.
- **Show-and-tell**: the Slack channel where the orchestrator posts one result at a time as a picture with a short explanation (what the picture is, how to read it, what it tells us).
- **AX-12A**: an older, larger Dynamixel robot motor the lab has on the bench; the first physical finger is driven by one, and its spool has its own screw pattern.
- **PLA**: a stiff printing plastic that is easy to print; used for bases, spools and fixtures, while TPU makes the soft, bending parts.
- **Return strip**: a flat printed TPU strip along the back of the finger that pulls it straight again when the tendon lets go.
- **Servo, servo bay and shared servo (coupler)**: a servo is a small robot motor with its own position control, which turns the spool that pulls the tendons; the servo bay is the space under the palm that holds it, with holes for the tendons; the shared servo is a floating disc under the palm that one servo pulls down, so all fingers of a palm close together on one motor.
- **Render**: a computer picture drawn from the 3D design files, used to check that the parts fit before anything is printed.
