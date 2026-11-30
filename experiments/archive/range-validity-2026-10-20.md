# Range validity, 2026-10-20

cad-engineer, for the orchestrator's finding that blind designs rarely pass the validators.
Script: `scripts/range_validity.py` (`uv run python scripts/range_validity.py --n 400 --blind 2000
--seed 1001`). Decision: `docs/decisions/2026-10-20-parameter-ranges.md`.

How to read the tables. Segment rows: 400 designs derived with that family as the only usable
segment family; "Own check fails" is the share of fingers with at least one segment failing the
family's `check()` (validator `brick_geometry`, with the compiler's segment context), "Valid
designs" the share of those 400 designs passing every validator. Other rows: "Own check fails"
is 400 draws uniform in the YAML ranges, checked standalone; "As derived" is every instance of
the brick inside the 2000 blind derivations (instances, share failing its check). "Blind
overall" is the share of 2000 derivations (class, mount, `derive`, as `sampler.blind_stream`
draws them) that pass every validator. Numbers in check messages are replaced by `#`.

The "before" run is main at f006468 (the same script on the extracted tree); the "after" run is
this branch. The orchestrator's note of 0.1 to 0.5 % per draw was not reproduced at seed 1001:
the before run gives 2.60 % (52 of 2000); both are far from usable. Before, `derive` drew the
non-segment bricks uniformly in their YAML ranges, so their "Own check fails" column is also
their rate as derived (the before table has no separate column).

## Range validity before (main f006468)

Seed 1001; 400 draws per brick (segment families: designs with that family only, counted per finger); blind: 2000 derivations.

| Brick | Kind | Draws | Own check fails | Valid designs | First failing check (count) |
|---|---|---|---|---|---|
| fin_ray | segment | 941 | 0.0 % | 10.0 % | none |
| flexure | segment | 959 | 58.3 % | 4.5 % | flexure: blocks too short for pin holes (547); flexure: channel reaches the hinge (9) |
| jamming_string | segment | 938 | 0.0 % | 0.0 % | none |
| log_spiral | segment | 931 | 70.0 % | 1.0 % | log_spiral: tendon channel # mm above the joint axis, needs # (pitch too short for the wedge, or height too low for wall and channel) (652) |
| rolling_contact | segment | 925 | 37.6 % | 3.2 % | rolling_contact: the distal cam's flats reach the band pockets; pitch_mm >= # at this cam_d_mm and range_deg (161); rolling_contact: the proximal cam's flats reach the band pockets; pitch_mm >= # at this cam_d_mm and range_deg (110) |
| vertebra | segment | 934 | 43.1 % | 2.2 % | vertebra: tendon channel # mm above the joint axis, needs # (pitch too short for the wedge, or height too low for wall and channel) (271); vertebra: no room for the half-round lock boss on the flank (132) |
| finger_root | root | 400 | 0.0 % | n/a | none |
| pad_microspine | tip | 400 | 0.0 % | n/a | none |
| pad_pocket | tip | 400 | 0.0 % | n/a | none |
| palm | hub | 400 | 62.2 % | n/a | palm: root pockets reach r = # mm, past the # mm disc (249) |
| ratchet | lock | 400 | 0.0 % | n/a | none |
| return_strip | antagonist | 400 | 0.0 % | n/a | none |
| spool | actuator | 400 | 39.5 % | n/a | spool: radius # mm leaves no room for horn screw counterbores; screws run the full # mm (158) |
| wrist_buckle_ring | wrist | 400 | 0.2 % | n/a | wrist_buckle_ring: # modules leave # mm per module at the apex (1) |

Blind overall: 52 of 2000 valid (2.60 %).

First error of the rejected blind designs:

| Error | Count |
|---|---|
| hub: brick_geometry: palm: root pockets reach r = # mm, past the # mm disc | 858 |
| tendon actuator: brick_geometry: spool: radius # mm leaves no room for horn screw counterbores; screws run the full # mm | 229 |
| segment #: brick_geometry: log_spiral: tendon channel # mm above the joint axis, needs # (pitch too short for the wedge, or height too low for wall and channel) | 145 |
| segment #: brick_geometry: flexure: blocks too short for pin holes | 130 |
| finger #: tendon channel # mm too small for tpu_strip (needs # mm) | 95 |
| segment #: brick_geometry: vertebra: tendon channel # mm above the joint axis, needs # (pitch too short for the wedge, or height too low for wall and channel) | 85 |
| finger #: length # mm outside # to # mm | 57 |
| segment #: brick_geometry: rolling_contact: the distal cam's flats reach the band pockets; pitch_mm >= # at this cam_d_mm and range_deg | 36 |

Parameters behind each failing check (median over failing segments or draws, passing in brackets):

- flexure: flexure: blocks too short for pin holes: pitch_mm 9.97 (pass 16), hinge_len_mm 5.37 (pass 4.66), width_mm 16 (pass 16.5)
- flexure: flexure: hinge shortened to # mm to keep # mm blocks: pitch_mm 6.38 (pass 16), hinge_len_mm 6.51 (pass 4.66), width_mm 15.4 (pass 16.5)
- flexure: flexure: channel reaches the hinge: width_mm 6.17 (pass 16.5), channel_mm 4.83 (pass 2.67), hinge_mm 0.64 (pass 0.8)
- log_spiral: log_spiral: tendon channel # mm above the joint axis, needs # (pitch too short for the wedge, or height too low for wall and channel): pitch_mm 10.9 (pass 16), start_mm 10.8 (pass 18.5), index 5 (pass 2)
- rolling_contact: rolling_contact: width # mm leaves # mm per band, under # mm: width_mm 12.7 (pass 19), channel_mm 4.16 (pass 2.8), band_t_mm 1.27 (pass 1.37)
- rolling_contact: rolling_contact: the distal cam's flats reach the band pockets; pitch_mm >= # at this cam_d_mm and range_deg: range_deg 65.3 (pass 52.1), cam_ratio 0.82 (pass 0.87), cam_d_mm 14.4 (pass 12.6)
- rolling_contact: rolling_contact: the proximal cam's flats reach the band pockets; pitch_mm >= # at this cam_d_mm and range_deg: cam_d_mm 17.9 (pass 12.6), range_deg 76.2 (pass 52.1), width_mm 19.7 (pass 19)
- vertebra: vertebra: tendon channel # mm above the joint axis, needs # (pitch too short for the wedge, or height too low for wall and channel): height_mm 10.3 (pass 19.6), pitch_mm 9.27 (pass 15.5), wedge_deg 71 (pass 58)
- vertebra: vertebra: no room for the half-round lock boss on the flank: width_mm 9.78 (pass 17), channel_mm 3.51 (pass 2.82), wall_mm 2.12 (pass 1.81)
- palm: palm: root pockets reach r = # mm, past the # mm disc: finger_count 3 (pass 2), spacing_mm 61 (pass 31), diameter_mm 66 (pass 78)
- spool: spool: radius # mm leaves no room for horn screw counterbores; screws run the full # mm: spool_radius_mm 7.27 (pass 11.9)
- wrist_buckle_ring: wrist_buckle_ring: # modules leave # mm per module at the apex: 

First validator error per segment-family run (design level):

- fin_ray: brick_geometry: palm: root pockets reach r = # mm, past the # mm disc (176); brick_geometry: spool: radius # mm leaves no room for horn screw counterbores; screws run the full # mm (99); tendon channel # mm too small for tpu_strip (needs # mm) (43); length # mm outside # to # mm (36)
- flexure: brick_geometry: palm: root pockets reach r = # mm, past the # mm disc (188); brick_geometry: flexure: blocks too short for pin holes (145); brick_geometry: spool: radius # mm leaves no room for horn screw counterbores; screws run the full # mm (24); tendon channel # mm too small for tpu_strip (needs # mm) (8)
- jamming_string: brick_geometry: palm: root pockets reach r = # mm, past the # mm disc (169); brick_geometry: spool: radius # mm leaves no room for horn screw counterbores; screws run the full # mm (121); length # mm outside # to # mm (52); tendon channel # mm too small for tpu_strip (needs # mm) (46)
- log_spiral: brick_geometry: log_spiral: tendon channel # mm above the joint axis, needs # (pitch too short for the wedge, or height too low for wall and channel) (191); brick_geometry: palm: root pockets reach r = # mm, past the # mm disc (174); brick_geometry: spool: radius # mm leaves no room for horn screw counterbores; screws run the full # mm (19); tendon channel # mm too small for tpu_strip (needs # mm) (5)
- rolling_contact: brick_geometry: palm: root pockets reach r = # mm, past the # mm disc (158); brick_geometry: spool: radius # mm leaves no room for horn screw counterbores; screws run the full # mm (60); brick_geometry: rolling_contact: the distal cam's flats reach the band pockets; pitch_mm >= # at this cam_d_mm and range_deg (58); brick_geometry: rolling_contact: the proximal cam's flats reach the band pockets; pitch_mm >= # at this cam_d_mm and range_deg (40)
- vertebra: brick_geometry: palm: root pockets reach r = # mm, past the # mm disc (175); brick_geometry: vertebra: tendon channel # mm above the joint axis, needs # (pitch too short for the wedge, or height too low for wall and channel) (89); brick_geometry: spool: radius # mm leaves no room for horn screw counterbores; screws run the full # mm (50); brick_geometry: vertebra: no room for the half-round lock boss on the flank (47)
## Range validity after (this branch)

Seed 1001; 400 draws per brick (segment families: designs with that family only, counted per finger); blind: 2000 derivations.

| Brick | Kind | Draws | Own check fails | As derived (instances, fails) | Valid designs | First failing check (count) |
|---|---|---|---|---|---|---|
| fin_ray | segment | 924 | 0.2 % | as in Own check | 99.5 % | fin_ray: ribs do not fit between the base block and the closing point (2) |
| flexure | segment | 930 | 0.0 % | as in Own check | 100.0 % | none |
| jamming_string | segment | 918 | 0.0 % | as in Own check | 99.8 % | none |
| log_spiral | segment | 930 | 0.0 % | as in Own check | 100.0 % | none |
| rolling_contact | segment | 931 | 0.0 % | as in Own check | 99.8 % | none |
| vertebra | segment | 913 | 0.0 % | as in Own check | 100.0 % | none |
| finger_root | root | 400 | 0.0 % | 4687, 0.0 % | n/a | none |
| pad_microspine | tip | 400 | 0.0 % | 940, 0.0 % | n/a | none |
| pad_pocket | tip | 400 | 0.0 % | 918, 0.0 % | n/a | none |
| palm | hub | 400 | 46.2 % | 1319, 0.0 % | n/a | palm: root pockets reach r = # mm, past the # mm disc (185) |
| ratchet | lock | 400 | 0.0 % | not drawn | n/a | none |
| return_strip | antagonist | 400 | 0.0 % | 4509, 0.0 % | n/a | none |
| spool | actuator | 400 | 26.5 % | 3891, 0.0 % | n/a | spool: radius # mm leaves no room for horn screw counterbores; screws run the full # mm (106) |
| wrist_buckle_ring | wrist | 400 | 0.2 % | 318, 0.0 % | n/a | wrist_buckle_ring: # modules leave # mm per module at the apex (1) |

Blind overall: 2000 of 2000 valid (100.00 %).

First error of the rejected blind designs:

| Error | Count |
|---|---|

Parameters behind each failing check (median over failing segments or draws, passing in brackets):

- fin_ray: fin_ray: ribs do not fit between the base block and the closing point: rib_count 12 (pass 8), channel_mm 4.48 (pass 2.53), rib_mm 1.95 (pass 1.4)
- palm: palm: root pockets reach r = # mm, past the # mm disc: finger_count 3 (pass 2), spacing_mm 52 (pass 32), diameter_mm 63 (pass 77)
- spool: spool: radius # mm leaves no room for horn screw counterbores; screws run the full # mm: spool_radius_mm 9.44 (pass 12)
- wrist_buckle_ring: wrist_buckle_ring: # modules leave # mm per module at the apex: 

First validator error per segment-family run (design level):

- fin_ray: brick_geometry: fin_ray: ribs do not fit between the base block and the closing point (2)
- flexure: none
- jamming_string: brick_geometry: wrist_buckle_ring: # modules leave # mm per module at the apex (1)
- log_spiral: none
- rolling_contact: brick_geometry: wrist_buckle_ring: # modules leave # mm per module at the apex (1)
- vertebra: none
