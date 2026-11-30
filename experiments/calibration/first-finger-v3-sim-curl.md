# First finger v3 ac1f4f7a1a4c: simulated bench curl on the AX-12A

Sim-engineer, 2026-11-04 09:20 CET (CPU, MuJoCo 3.15). The reference the v3 bench video is read
against (G0 evidence item 3, `docs/decisions/2026-11-04-gate-G0-evidence.md`). Numbers from
`scripts/first_finger_sim_curl.py --v3 --png`; rows in
`experiments/calibration/first-finger-v3-sim-curl.csv` (33 rows, models `a_bending`,
`b_tension_0N`, `b_tension_15N`); figure
`docs/decisions/fig/2026-11-04-first-finger-v3-sim-curl.png`. The v2 reference (cfd08e0de7ef,
XL330, 10 mm spool) is `experiments/calibration/first-finger-sim-curl.md`.

## Configuration (what differs from v2)

- Finger 0 of ac1f4f7a1a4c (`tests/cad/data/first_finger_v3_ac1f4f7a1a4c.json`: cfd08e0de7ef with
  `chain: one_piece` on every vertebra and `spool: {spool_radius_mm: 11.5, servo: ax12a}`), alone,
  root fixed to the plate, finger up, no palm, no loops. Body masses from a compile of finger 0
  into the git-ignored `build/first-finger-v3/` (root 4.41 g, chain 15.00 g split over its 12
  members by volume, return strip 3.04 g spread by pitch).
- MJCF one-piece joints (`docs/decisions/2026-11-04-one-piece-chain-mjcf.md`): bridge stiffness
  (5.49 N mm/rad at j1 to 1.78 at j10) added to the law, hinges at the bridge axis, flexor at the
  CAD channel, extension stops at the 0.5 mm gap closure (-2.1 deg at j1 to -6.0 deg at j8 to
  j10). The root joint j0 turns about seg00's proximal apex; its extension stop is set to 0 deg
  (root and chain are two parts whose dorsal faces abut, as for every v2 joint).
- AX-12A in position mode on the tendon length, drum radius 11.5 mm (moment arm = drum radius, as
  the 2026-11-03 entry). Torque Limit 205 / 1023: 0.3006 N m, **tendon force cap 26.14 N** (205 /
  1023 x 1.5 N m / 11.5 mm; the 2026-11-03 entry's "about 26 N" checks). kp = params.yaml 9.16 N
  m/rad x 205 / 1023 = 1.836 N m/rad (the compliance slope ramps to the Torque Limit), 13,880 N/m
  on the tendon; kv = back-EMF damping / r^2 as for v2.
- Full travel (flexor straight minus all joints at their 30 deg stops, MJCF geometry): 94.25 -
  74.62 = **19.63 mm** (v2: 22.66 mm; the arms about the moved hinges are shorter), 97.8 deg of
  horn, 334 AX-12A position units (0.2933 deg each). A 10 % step is 9.78 deg, 33.4 units.
- Each step held 1 s; at the end of each hold the fastest joint moves at 0.03 deg/s or less in
  (a), 0.25 deg/s in (b) 0 N (step 1) and 0.05 deg/s in (b) 15 N (CSV `max_joint_speed_deg_s`). Strip models as v2: (a) bending spring on the joints (MJCF default),
  (b) tension-only dorsal member anchored at mid-root and mid-tip, 0 N (just taut) and 15 N
  (`pretension_n`) at the straight pose, k = 4,964 N/m.

## Table (end of each 1 s hold)

Tip in the root frame (x to the flexion side, z along the straight finger), mm. "Cap": the
tendon force has reached 26.14 N, the AX-12A is at its Torque Limit (stalled).

| step | horn deg (units) | (a) curl deg | (a) tip x, z | (a) tendon N | (a) joints at stop | (b) 0 N curl deg | (b) 0 N j1 deg | (b) 0 N tendon N | (b) 0 N strip N | (b) 15 N curl deg | (b) 15 N tendon N |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.0 (0) | 0.0 | 0.0, 127.9 | 0.04 | none | 0.2 | -0.4 | 0.07 | 0.0 | -28.9 | 3.59 |
| 1 | 9.8 (33) | 22.1 | 28.5, 124.3 | 1.55 | none | -15.8 | 20.4 | 9.68 | 3.9 | -23.9 | 21.20 |
| 2 | 19.6 (67) | 44.0 | 54.4, 112.4 | 3.02 | none | -10.5 | 25.4 | 26.14 cap | 10.5 | -22.4 | 26.14 cap |
| 3 | 29.3 (100) | 65.7 | 74.9, 93.4 | 4.49 | none | -10.5 | 25.4 | 26.14 cap | 10.5 | -22.4 | 26.14 cap |
| 4 | 39.1 (133) | 87.4 | 88.5, 69.7 | 5.98 | none | -10.5 | 25.4 | 26.14 cap | 10.5 | -22.4 | 26.14 cap |
| 5 | 48.9 (167) | 109.2 | 93.9, 43.7 | 7.52 | none | -10.5 | 25.4 | 26.14 cap | 10.5 | -22.4 | 26.14 cap |
| 6 | 58.7 (200) | 131.2 | 91.0, 18.1 | 9.16 | none | -10.5 | 25.4 | 26.14 cap | 10.5 | -22.4 | 26.14 cap |
| 7 | 68.5 (233) | 154.3 | 79.7, -4.2 | 11.14 | j0 | -10.5 | 25.4 | 26.14 cap | 10.5 | -22.4 | 26.14 cap |
| 8 | 78.2 (267) | 181.3 | 58.9, -19.1 | 14.27 | j0 j1 | -10.5 | 25.4 | 26.14 cap | 10.5 | -22.4 | 26.14 cap |
| 9 | 88.0 (300) | 214.0 | 33.4, -20.0 | 20.06 | j0 to j3 | -10.5 | 25.4 | 26.14 cap | 10.5 | -22.4 | 26.14 cap |
| 10 | 97.8 (334) | 216.3 | 31.6, -19.7 | 26.14 cap | j0 to j3 | -10.5 | 25.4 | 26.14 cap | 10.5 | -22.4 | 26.14 cap |

Per-joint angles of every row are in the CSV (`joint_deg`). In (b) the curl column is the sum
of all eleven joints: at the stall (0 N) j0 0.0, j1 25.4, j2 -2.3, j3 2.0, j4 to j10 -3.0, -4.2,
-4.6, -5.9, -6.0, -6.0, -6.0 deg, the distal joints at their gap stops; the tip moves 17.3 mm to
the flexion side and 4.1 mm down. At 15 N the strip pulls j4 to j10 to their stops before the
servo moves (step 0, strip relaxed to 1.4 N), and the servo stalls at step 2 with j1 at 18.4 deg.

## Where it stalls

- (a): no stall up to 90 % (20.1 N at step 9, 0.77 of the cap); the cap is reached during the last
  step: 216.3 deg at 100 % with j0 to j3 at their 30 deg stops, tip 19.7 mm below the root origin.
- (b) 0 N: stalls at step 2 (20 %, 19.6 deg of horn, 67 units), 26.14 N on the tendon, 10.5 N in
  the strip; nothing moves after that.
- (b) 15 N: stalls at step 2 as well, 11.1 N in the strip.

Bridge sensitivity (same runs with the bridges' stiffness x 0 and x 2): curl within 0.3 deg on
every reported row (steps 3, 5, 10) of all three models; (a) tendon force at 50 % 7.36 / 7.52 /
7.68 N. The bridges do not decide the curl in either strip model.

## Against the v2 table (cfd08e0de7ef, XL330, 10 mm spool, 52 N)

| | v2 (a) | v3 (a) | v2 (b) 0 N | v3 (b) 0 N | v2 (b) 15 N | v3 (b) 15 N |
|---|---|---|---|---|---|---|
| curl at 50 % | 96.1 deg, 5.3 N | 109.2 deg, 7.5 N | 29.7 deg (stalled) | -10.5 deg (stalled) | 20.8 deg (stalled) | -22.4 deg (stalled) |
| curl at 100 % | 211.2 deg, 37.5 N | 216.3 deg, 26.1 N (cap) | 29.7 deg | -10.5 deg | 20.8 deg | -22.4 deg |
| stall | none (0.72 of 52 N) | at 100 % (26.1 N cap) | step 5, 52 N | step 2, 26.1 N | step 4, 52 N | step 2, 26.1 N |
| joint that bends in (b) | | | j0 only, to its 30 deg stop | j1, 25.4 deg; j4 to j10 bow back to -3 to -6 deg | j0, 20.8 deg | j1, 18.4 deg |

Why they differ: v3's hinges sit at the bridge axis (v2: on the centre line) with the flexor at
the CAD channel, so the flexor arms are 6.29 mm at j0 down to 1.25 mm (v2 9.25 to 1.0 mm) and the
full travel is 19.63 mm, not 22.66 mm; 50 % of v3's travel is a larger share of its curl. The
26 N cap is half the v2 servo's 52 N, so (b) stalls at 20 % instead of 40 to 50 %. In (b) the root
joint moved with its hinge to seg00's apex, where its flexor-to-strip ratio (6.29 / 18.0 = 0.35)
is now below j1's (6.70 / 15.81 = 0.42), so j1 bends instead of j0. The two ratios are within the
MJCF's centre-line stacking error (0.4 mm on j1's arm; CAD: j1 6.29 mm), so on the printed finger
either j0 or j1 may be the one joint that bends. The gap stops let the distal joints extend 2 to
6 deg under the strip; v2's bench model held every joint at 0 deg.

## What the bench video should be read against

- Command the AX-12A Goal Position in steps of 33 units (9.8 deg) from the straight pose, 1 s
  each, with Torque Limit and Max Torque at 205; read the horn angle, not a force. Logging the
  Present Load (address 40) at each hold gives the stall directly (load at the limit).
- The two models separate from step 1: (a) every joint bends a few degrees (22 deg in all, tip
  28.5 mm to the flexion side); (b) one proximal joint bends about 20 deg and the distal two
  thirds of the chain bows dorsally by a few degrees per joint, tip 9 mm to the flexion side.
- If (a): 109 deg at 50 % and 216 deg at 100 %, tip below the root origin from step 7, so the
  root sits at the plate edge with its flexion side over the edge (as v2). The servo reaches its
  205 limit only in the last step.
- If (b): the servo stalls at about 20 % of the travel (67 units) and holds 26 N; the finger
  stays nearly straight. With the control table's default Alarm Shutdown (overload bit set,
  ESTIMATE from the protocol 1.0 defaults, not re-read in this dispatch) a sustained stall may
  switch the torque off; that is a stall, not a fault of the chain.
- The 2026-11-03 buckling estimate for the distal bridges is 17.5 N per bridge (35 N per joint),
  above the 26 N cap per joint; a bridge seen folding sideways under the stall is outside this
  model.

## Known differences between the MJCF and the printed v3 chain (not corrected here)

- Centre-line stacking of tapered segments: the MJCF flexor arms are 0.02 to 0.41 mm longer than
  the CAD's (above), which decides which of j0 and j1 bends in (b).
- Upper stop 30 deg (half the 60 deg wedge, `_range_deg`), the CAD notch closes at 60 deg; in (a)
  the stop decides the locks column, as for v2.
- The tip joint (seg10 to the fused tip, 2.0 N mm/rad, 30 deg) is welded in the MJCF.
- Strip modulus 26 MPa, bridge modulus 26 MPa, joint law and the AX-12A kp and Punch are
  `default` or `derived` values; none is fitted. The strip-modulus sensitivity of the v2 file
  applies to (b) in the same direction (a softer strip lets more joints follow).
- The bench strip is held by the yoke on the two steel pins (root and tip), modelled as anchors
  at mid-root and mid-tip.

## Files

- `scripts/first_finger_sim_curl.py` (`--v3`, `--png`; v2 mode unchanged)
- `experiments/calibration/first-finger-v3-sim-curl.csv`
- `docs/decisions/fig/2026-11-04-first-finger-v3-sim-curl.png`: side view of the MJCF primitives
  at the end of the 50 % and 100 % holds, (a) and (b) 0 N, flexor blue, strip red
- `biogripper/compiler/mjcf/build_mjcf.py` (one-piece joints), `hardware/calibration/params.yaml`
  (`servos.ax12a`)
