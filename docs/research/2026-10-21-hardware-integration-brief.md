# Hardware-integration brief for Remko Proesmans (2026-10-21)

Written by the writer (Opus) on the orchestrator's dispatch of 2026-10-21. It is item 7 of the spec's
open items (`docs/specs/2026-10-03-biogripper-grammar-design.md` section 14: "Brief Remko Proesmans
on the hardware-integration role, now including the fixtures, the force-regulated wipe on the
UR5e and the platform mount"). Your plan task is Task 26 (`docs/plans/2026-10-03-biogripper-grammar-plan.md`).
Every number below names the file it comes from. Where the repository has no value, the brief says
"not on record".

## 1. What the project needs from you, and when

| Gate | Date | Hardware needed (CLAUDE.md gate table, spec section 10) |
|---|---|---|
| G1 | 2026-11-30 | Calibration coupons printed and measured, task fixtures built, servo inventory done |
| G2 | 2026-12-20 | One finger printed and assembled for each of the top five designs (under 6 h of printer time in total), shortlist approved by Francis, print queue started |
| G3 | 2027-01-31 | Six grippers assembled, fixtures measured on the robot, 720 trials, `data-lock` tag |

Printing order:

- **Now.** The first finger cfd08e0de7ef is printed and confirmed (`hardware/prints/2026-10-15-a.yaml`,
  `2026-10-16-a.yaml`). Its bench curl test with Raman and Elias is still open
  (`hardware/assembly/first-finger-cfd08e0de7ef.md`).
- **Before G1.** Calibration coupons in tranches (`hardware/calibration/coupon-plates/README.md`):
  - t1: 3 plates, 22:49 h, 297 g. Its approval has been open in `#request` since 2026-10-20.
  - t2: 6 plates, 78:20 h, 702 g.
  - t3: 5 plates, 25:23 h, 599 g. Every t3 part is PETG, so the spool on the right nozzle has to be swapped first.
  - hold: 4 plates of Dynamixel housings. They wait for the servo drawings and the inventory.

  The printed fixtures also come before G1: ten parts, 841 g of PLA and 50 g of TPU, 32 h as single
  jobs (`hardware/fixtures/procurement.md`).
- **G2 onward.** Finger proofs, then `trial` prints of the three shortlisted designs plus one spare
  set of segments each (plan Task 25 Steps 2 and 5, Task 26 Step 1).

The six grippers are three printed designs from three different b1 cells, plus three commercial baselines
(spec section 9):

- Robotiq 2F-85 with stock fingers on the UR5e.
- DG-2F with stock tips, on its own 24 V supply of up to 10 A.
- Realman RM56S2B-2R hand on the RM75. Arm and gripper are confounded for this baseline, and the paper says so.

The printed designs must include at least one complete gripper with a Dynamixel on the ISO flange and at
least one passive finger set on the 2F-85. If fewer than six grippers are assembled by 2027-01-20, the
Realman hand is dropped first, then the lowest-ranked printed design. The trial block never goes
below four grippers (spec section 10).

**Arm and platform.** The real platform moves vertically. In simulation it is a static box with its
top at 0.75 m (`docs/decisions/2026-10-14-ops-spec-and-brief-adoption.md`, D6). On 2026-10-16 Raman
said that the trial platform stands at an average table-top height. The height is fixed per task family at G1.
On 2026-10-17 Francis made the UR5e the only arm in the simulation protocol and the trials (same file,
addenda). A Kinova Gen3 comes later for separate tests. If the platform is not available for the
trials, the UR5e stands on a table at the same base height and the pre-registration declares it
(plan Task 26 Step 4).

**Your other Task 26 deliverables:**

- the Dynamixel driver (`biogripper/hw/dynamixel.py`);
- the three scripted primitives (`wipe`, `brush_pass`, `pick_place`) on airo-mono with the wrist F/T
  sensor and force mode or admittance, plus the Realman SDK path;
- the fixtures measured into `experiments/trials/fixtures.yaml` and `hardware/fixtures/as-built.md`;
- a check of the coverage script against ten hand-counted wipes.

The wipe target is 5 N. The draft pre-registration recommends a 20 N limit on surfaces
(`experiments/prereg/prereg-v1-draft.md` section 16, question 12). The coupon decision states that the
UR5e wrist F/T "resolves forces of a few newtons only" (`docs/decisions/2026-10-20-calibration-coupons.md`
choice 5). The wiping coupon measures the force error at 3, 5 and 8 N, with 20 % as the acceptance
limit (`hardware/calibration/coupon-plates/README.md`, test `wipe`). Question 23 of the draft asks how
force is read on the RM75, which has no named F/T sensor. It has not been put to Francis yet.

## 2. Open hardware decisions

Some of these items need your answer and some need lab facts from you. Each item lists the files to read.

**1. Spool bay or `coupler`: one servo per gripper or one per finger.**
Read `docs/decisions/2026-10-20-palm-fit.md` section 3 and `docs/decisions/2026-10-21-coupler-mjcf.md`.

Every blind palm carries one spool per finger. The options:

- **(a) One bay per spool.** The palm drum grows to 77 to 88 mm for two bays and 89 to 96 mm for three, 43.7 mm tall.
- **(b) `coupler` brick.** One servo and one spool drive a floating yoke for two or three tendons. The drum stays at 44 to 50 mm.
- **(c) Servo hub.** The size of (a) as a separate bolted part.

The cost of (b) is force. On an XL330 with three fingers, each finger gets 13.6 N at the median 12.75 mm
spool and 24.8 N at 7 mm. Separate servos give each finger 41 N and 74 N. An XM430 on the coupler gives
91.1 N per finger at r 15 mm. In simulation at 0.6 of full pull, the three-finger fixture on the default
XL330 coupler moves its tips 18.8, 13.3 and 13.3 mm. With three spool servos it moves them 126.7, 87.4
and 110.4 mm, and on an XM430 coupler 112.0, 104.3 and 91.7 mm (coupler-mjcf entry).

Recommendation (cad-engineer, adopted in the orchestrator's question 20 of 2026-10-20 10:12, put to
Francis and you): the coupler with the XL330 for G1, and the XM430 if the coupons show the force is
short. For Francis, that question is decided by silence on 2026-10-23 (`experiments/prereg/prereg-v1-draft.md`
section 16, questions 20 and 25). Your check is the per-finger force against the grip forces you need.

**2. Palm bay size and placement, and the wrist drive.**
Read the palm-fit entry section 3, `docs/decisions/2026-10-21-wrist-servo.md` and
`docs/decisions/2026-10-21-wrist-drive-sim.md`.

The palm bay is 30 x 24 x 20 mm. The XL330 body is 20 x 34 x 26 mm (`hardware/servos.yaml`), so no servo
fits. The bay was left unchanged on purpose: its size depends on item 1 and on the servo orientation,
which is your call. The sizing layout puts the servo horn-up with 0.3 mm clearance and the spool above
it, which gives a 43.7 mm drum height. The XM430 on a coupler needs a larger bay for its 28.5 x 46.5 x 34 mm body.

The tendon wrist now has its own drive. A drum on the servo horn needs these bays:

| Servo | Bay (mm) |
|---|---|
| XL330 or XC330 | 23.8 x 29.8 x 35.9 |
| XM430 | 32.3 x 37.8 x 48.4 |

The placements on record:

- **Between mount and ring.** The wrist gets 36 to 48 mm longer, one hub screw sits under the servo,
  and the cable leaves at the side. In the layout tried, the drum also blocked the 8 mm central cable passage.
- **A servo hub.**

Holding the D5 load needs 0.86 to 1.19 N m:

| Servo | Vertebra wrist |
|---|---|
| XL330 | Sags on every wrist |
| XC330 | Holds, on the 7 mm drum |
| XM430 | Holds |

No recommendation on placement is recorded.

**3. Tendon break load or current limit.**
Read the wrist-servo and wrist-drive-sim entries.

The XM430 pulls 356.5 N at stall on the 11.5 mm wrist drum. Readiness allows 0.6 of stall, which is
213.9 N. The 0.7 mm nylon tendon has no break load on record. `hardware/servos.yaml` lists stall
currents (1.47, 1.80 and 2.3 A) but no rated current or current limit. Plan Task 26 Step 2 sets the
driver's current limit "from the model's rated current".

The options:

- a rated line with a known break load;
- a current limit in the driver, mirrored in the simulated pull;
- both.

No recommendation is recorded, and no break load is on record.

**4. How bead-chain tips are held without link loops.**
Read `docs/decisions/2026-10-21-strip-yoke-coupling.md` (Open) and
`docs/decisions/2026-10-16-chain-joint-links.md` (addendum).

`jamming_string` beads have no pin holes, so the tip pin of a bead chain carries no loops. Only the
tendon and the return strip hold the tip. For vertebra chains, Francis decided on 2026-10-17 that the
bench build uses no loops: the tendon under pretension and the return strip glued at both ends hold
the chain. Two options are kept open there, slack retainer loops and link pins on the bending axis.
The loop sheet waits for the `link_loop` coupon (tranche 1) and Seppe Nijs's answer on how the P5 was linked.
No option for bead chains is recorded.

**5. TPU strip tendon: anchor and fit class.**
Read `docs/decisions/2026-10-21-strip-in-round-channel.md`, `docs/decisions/2026-10-21-spool-flat-pulley.md`
and `docs/decisions/2026-10-21-strip-strain-warning.md`.

The strip is sized to pass the 4 to 5 mm round channel: 3.3 to 4.4 x 1.5 mm, with 0.15 mm play per
side. That play is a fit-class item. On the flat spool, the strip's end hooks over a 2 mm steel dowel.
At 3.3 mm this leaves 0.65 mm of strip on each side of the hole, and at 4.4 mm it leaves 1.2 mm. The end
needs either a widened tab or a smaller pin. The horn screws become M2 x 10 on the XL330.

At XL330 stall the strip strains 28.2 to 37.6 %, against the 10 % readiness limit. That figure uses
E = 26 MPa, a default value that has not been measured. No coupon for the tendon strip or the flat drum
is in `hardware/calibration/coupons.yaml` yet. The proposed coupon pulls the strip through a 4 mm channel
over 30 degree joints and measures anchor tear-out at 3.3 mm. No recommendation is recorded.

**6. Dynamixel inventory (plan Task 26 Step 0).**
Read `hardware/servos.yaml`, `hardware/interfaces/dxl.md`, `docs/decisions/2026-10-14-servo-choice.md`
and `docs/decisions/2026-10-14-dxl-bricks.md` (questions for the inventory).

Raman said on 2026-10-14 that the count on hand does not limit the search, that servos are ordered when a
design needs them, and that the GELLO arms supply XL330s. Still open:

- the horn data, which are datasheet estimates until measured: horn outer diameter 12 and 20 mm, horn
  3 mm proud of the case, axis 10 and 11.25 mm from the top, and the case screws;
- the horn bolt circles (8 and 16 mm), to verify;
- cable lengths;
- the U2D2 count;
- the lab's supply voltage (the simulation assumes 5 V and 12 V);
- whether any XC330 or XM430 is on hand (not on record).

**7. 2F-85 finger hole pattern.**
Read `hardware/interfaces/rq85_finger.md`.

The 2 x 3.4 mm holes 10 mm apart are a placeholder (`RQ85_MEASURED = False`). Measure the lab's 2F-85
finger with calipers, or take the pattern from the Robotiq manual drawing.

**8. DG-2F fingertip drawing.**
Read `hardware/interfaces/dg2f_tip.md`.

The drawing was requested from Tesollo. None is in the repository (status as of 2026-10-14). The fallback
if it has not arrived by December: drop the `dg2f_tip` mount and keep the DG-2F as a baseline with stock
tips (spec section 12).

**9. Fixture procurement and lab stock.**
Read `hardware/fixtures/procurement.md` and `hardware/fixtures/README.md`.

The list has 23 items, about 550 euro if nothing is on hand. No item has been checked against lab stock;
Raman knows the stock. Francis and you confirm the list in `#request` before anything is ordered. The
PETG bowl stencil (P6) is designed after the bowl is bought. The bowl, patch and camera choices are
Francis's (pre-registration questions 2, 3, 14, 15 and 16).

## 3. What the kit already fixes

Please do not re-decide these. A change goes through the cad-engineer with a `docs/decisions/` entry.

- **Interfaces** (`docs/decisions/2026-10-14-task-12-templates.md` section 2, `hardware/interfaces/`):
  - hub pattern: four M3 on a 42 mm circle at 22.5 + k x 90 degrees, inserts in the distal part;
  - root pattern: two M3 10 mm apart, inserts in the palm, screws from the root's distal counterbores;
  - M3 heat-set inserts in 4.0 mm bores and 2 mm steel pins;
  - `iso50` for the UR5e and `rm49` for the RealMan;
  - servo pockets with 0.3 mm clearance until the fit classes are measured;
  - no TPU for servo parts.
- **Print profiles** (`hardware/print-profiles/materials.yaml`):
  - The AMS is off. TPU 95A runs from an external spool on the right nozzle and PLA on the left.
    PETG waits for a spool swap.
  - TPU settings follow Nijs: 240 C, 0.15 mm layers, 3 walls, 8 % gyroid.
  - The table in `hardware/print-profiles/README.md` still shows the mapping of 2026-10-14.
- **Print workflow** (`docs/kit/printing.md`, CLAUDE.md):
  - Prints go only through the `bambu` CLI.
  - Each print needs an approval in `#request`, a plate-clear snapshot, a snapshot at layer 3 or later
    and `bambu wait --snapshot`. A failure pauses the print.
  - When a print finishes, the removal notice and a request for success confirmation go in `#request`.
    A part counts as printed only after a human confirms, and the calliper inspection goes into
    `hardware/prints/<job>.yaml`.
- **Who approves.**
  - Prints: Raman, Francis or Elias (CLAUDE.md; `ops print-log check` accepts only these three).
  - `trial` prints also need `experiments/shortlist-approved.md`, written by Francis, plus a readiness
    pass and a finger proof for each design.
  - Gates and shortlist: Francis.

## 4. How to answer

Answer in `#request`, one item per message or thread, quoting the item number above. The
orchestrator records each answer in `docs/decisions/` and passes it on to the cad-engineer or the
sim-engineer.

Decisions on cards and templates stay with the agents. Francis delegated card decisions on 2026-10-17,
and template changes go through the cad-engineer. Decisions at system and hardware level are yours and
Francis's: servo count and placement, tendon and current limits, how chains and tips are retained,
fit classes on the real parts, procurement, platform and arm.
