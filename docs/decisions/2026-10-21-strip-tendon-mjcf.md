# 2026-10-21: the `tpu_strip` flexor in the MJCF: r + t / 2 and an elastic strip

Sim-engineer (Opus), orchestrator dispatch of 2026-10-21 (item 1), from "For the sim-engineer" in
`docs/decisions/2026-10-21-strip-in-round-channel.md` and "Not done" in
`docs/decisions/2026-10-21-spool-flat-pulley.md`. Code: `biogripper/compiler/mjcf/build_mjcf.py`.
No parameter, range, bench or archive change; `experiments/bricks/bench.yaml` untouched (its
benches drive cord routes only). CPU only.

## Model

For a finger whose first tendon has `route.tendon: tpu_strip` and a `spool` actuator:

- **Moment arm on the drum**: r + t / 2 (the strip's centre line on the flat drum,
  `SpoolCAD.dims()["r_eff"]`), t from `effective.spool_context` of the route, which is
  `strip_section_mm(channel_mm)`, the same rule as the compile's BOM `section_mm` and
  `channels.json` `strip_tendons`. The maximum pull is stall / (r + t / 2), the no-load reel-in
  speed (`f{i}_act_speed_m_s`) w0 (r + t / 2), the position-mode gains servo kp / (r + t / 2)^2
  and back-EMF damping / (r + t / 2)^2. The moment arm in the channel (the segment sites) stays
  the channel centre.
- **Elastic strip in series**: the spool end is a reel slide `f{i}_reel` (body `f{i}_reel_body`,
  site `f{i}_s_spool`) at the palm's lower face under the root's channel, travel 0 to 0.3 m
  (`REEL_RANGE_M`: the finger's travel plus the stretch at stall). The flexor `f{i}_tendon` runs
  from that site through the root and segment sites to the anchor, as before, and carries a
  tension-only spring: stiffness k = E w t / L, deadband [0, L], damping 0.04 s x k (numerical,
  as the return strip's tension model). L is the path length from the palm's lower face to the
  anchor with every joint at 0, read from one probe compile of the model without the springs
  (`_resolve_strip_flexors`). E = `materials.tpu95a.modulus_mpa` = 26 MPa, `source: default`
  in `hardware/calibration/params.yaml`: not measured; the strip coupon (Task 18 fit class in the
  strip decision) fits it. No pretension: the strip is just taut at the straight pose.
- **Drive**: the actuator `f{i}_act` pulls the fixed tendon `f{i}_drive` (= minus the reel
  travel), so the backend's speed governor (`ten_velocity` of the actuated tendon) and the peak
  force (`actuator_force x gear`) work unchanged. Current mode: ctrl in [0, 1] as for a cord.
  Position mode: ctrl is the drive length, in [-0.3, 0] m (minus the reel travel).
- Reel armature 4 k dt^2 (k the strip's stiffness bound over the straight run, plus the position
  gain in position mode): numerical, as `_armature`; the reel carries no servo inertia, as the
  cord's spool does not. The joint armature bounds take the strip's stiffness in place of the
  spool's position gain (in series, the chain never sees more than the stiffer of the two).
- A strip on a `coupler` or `host_jaw` actuator, and a second tendon on a finger, are not
  changed (the builder models the first tendon only, as before).

## Numbers at the defaults (XL330-M288 at 5 V, r 10 mm, t 1.5 mm)

| Route channel | strip (w x t) | E w t | moment arm | max pull | k on the 3-finger fixture (L 116.2 mm) | k on core_finger (L 90.1 mm) |
|---|---|---|---|---|---|---|
| 4.0 mm | 3.3 x 1.5 mm | 128.7 N | 10.75 mm | 48.37 N (cord 52.00 N) | 1,107 N/m | 1,428 N/m |
| 4.5 mm | 3.9 x 1.5 mm | 152.1 N | 10.75 mm | 48.37 N | 1,308 N/m | 1,688 N/m |
| 5.0 mm | 4.4 x 1.5 mm | 171.6 N | 10.75 mm | 48.37 N | 1,476 N/m | 1,904 N/m |

Smoke run (`mjcf_smoke.curl_run`, current mode, 0.6 of the maximum pull, 2 s) on the eight
fixtures with their routes turned into strips: all 24 runs (3 channels x 8) finite and stable.
The strip stretches by the pull / k: on the 3-finger fixture (29.0 N) 26.2 / 22.2 / 19.7 mm at
4.0 / 4.5 / 5.0 mm (23 / 19 / 17 % of L), on `blind_long_return_strip` (XM430 on a 15.5 mm spool,
159 N) 161 / 136 / 121 mm (124 / 105 / 93 %), which is beyond any linear TPU law: the model is
linear-elastic to any strain, and the strip coupon has to say where TPU 95A stops being so.
Curl per finger on the 3-finger fixture: 238.7, 125.6, 164.5 deg at 4.0 mm against 241.0,
128.9, 168.3 deg with the cord.

## Cord routes unchanged

- `build_mjcf` XML of the eight `tests/fixtures/*.json` (all nylon routes) in the default,
  `spool_mode="position"` and `strip_model="tension"` builds: 24 of 24 sha256 identical before
  (361d1f9) and after. The strip code runs only for a strip route (`_resolve_strip_flexors` is a
  no-op without one).
- Smoke run on the eight fixtures: identical numbers (the same XML), e.g. the 3-finger fixture
  578.7589 deg summed |q|, tips 126.69 / 87.44 / 110.43 mm.
- `scripts/first_finger_sim_curl.py` (cfd08e0de7ef finger 0, compiled masses, all three
  variants, the Task 14 smoke and the curl video probe): CSV byte-identical and the printed
  output identical to before (step 10 of (a): 211.2 deg, 37.5 N; (b) 0 N stall at step 5, 29.7
  deg; (b) 15 N 20.8 deg; smoke 192.9 deg mean, video probe 188.7 deg), see
  `experiments/calibration/first-finger-sim-curl.md`, which needs no update.

## Tests

`tests/mjcf/test_strip_flexor.py` (15): the eight fixtures carry no reel, drive or spring and
their motor pulls the finger path with stall / r; at 4.0, 4.5 and 5.0 mm channels the gear is
stall / (r + t / 2), the speed numeric w0 (r + t / 2), the spring E w t / L with L the straight
path length and the deadband [0, L]; at half pull the strip holds the pull to 5 % and the finger
curls; a slack strip exerts no force; position mode gains and ctrl range; a strip design on the
UR5e scene loads and steps.

## Open

- E (26 MPa), the strip's damping and its strain limit are defaults; the strip coupon fits E
  (`source: fitted <date>`), and above it the strain at stall needs a readiness warning (the
  strip decision's "strain at the servo's stall pull as a warning", not done here).
- A `coupler` tendon in the MJCF gets the host-jaw force (235 N), an existing gap in
  `build_mjcf` (no coupler branch), not changed here.
