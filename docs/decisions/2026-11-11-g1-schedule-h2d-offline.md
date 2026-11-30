# G1 schedule with the H2D offline

Date: 2026-11-11 13:42. Author: the orchestrator. Status: proposal; the G1 scope choice below is
Francis's (gate), the printer choices are Raman's. Promised in `#general` on 2026-11-09 for the
case that the H2D was still offline on Wednesday.

## Situation

- The H2D has sent no status (LAN or cloud) since 2026-11-10 about 11:29; checked hourly through
  2026-11-11 13:41.
- G1 is 2026-11-30, 19 days out. From the freeze, the search uses only `printed_ok` bricks (spec
  lines 146 to 150, 366): a brick becomes `printed_ok` when its calibration coupons are printed,
  measured and fitted. A brick without that waits for cycle 2.
- Coupon printing (`hardware/calibration/coupon-plates/README.md`, slicer times):

| Tranche | Plates | Printer time | PLA | TPU 95A | PETG | Families it covers |
|---|---|---|---|---|---|---|
| t1 | 9 | 27:21 | 4:48 | 22:34 | none | vertebra, flexure, fin_ray (fit only), pad_plain, link_loop, return strip; every design so far |
| t2 | 8 | 86:27 | 11:49 | 74:38 | none | the other tips, log_spiral, jamming_string, wrist_cross_flexure, fin_ray check |
| t3 | 6 | 30:03 | none | none | 30:03 | rolling_contact, buckle-ring and waterbomb wrists, tip_corner_scraper |
| hold | 4 | 18:37 | | | | Dynamixel housings, after the inventory |

- Tranche 1's approval has been asked in `#request` since 2026-11-10 09:49, unanswered.
- The P1S has TPU 95A loaded and runs hand-started from the USB stick, without a camera
  (`docs/decisions/2026-11-09-first-finger-tpu-on-p1s.md`). The tranche-1 TPU plates can be
  re-sliced for it with the finger's P1S mapping; `plate-tpu95a` leaves 3.7 mm in X and may need
  a split (`docs/decisions/2026-11-10-coupon-plate-pass-v9.md`, section "P1S").

## Working dates (one plate start per printer per working day, long plates overnight)

Measurement (UR press, hanging scale, gravity curl) needs Raman or Remko, about one day per tranche;
the fit and the archive re-run take about one more day on the CPUs.

| Step | If t1 is approved and TPU goes to the P1S this week | If nothing moves before Mon 11-16 |
|---|---|---|
| t1 TPU on the P1S (22:34, 7 plates) | 11-12 to 11-16 | 11-16 to 11-19 |
| t1 PLA on the H2D (4:48) | the day the H2D is back | the day the H2D is back |
| t1 measured, fitted, archives re-run | 11-17 to 11-19 | 11-20 to 11-24 |
| t2 (TPU split P1S and H2D right nozzle, PLA on the H2D) | 11-17 to 11-21 | 11-20 to 11-25 |
| t3 PETG on the H2D after the spool swap | 11-21 to 11-24 | 11-25 to 11-27 |
| t2 and t3 measured, fitted | 11-24 to 11-26 | after G1 |
| `library-v1` freeze, `prereg-v1` | 11-27 to 11-30 | 11-27 to 11-30 |

The left column holds G1 with the full library only if the H2D is back by about 11-17 and both
printers run TPU in tranche 2 (74 h on the P1S alone is about a week of hand starts). The right
column freezes `library-v1` with the tranche-1 bricks only.

## Proposal

1. Raman: approve tranche 1 and choose option B for its TPU plates (P1S, hand-started) now, so
   the TPU does not wait for the H2D. The PLA plates wait for the H2D.
2. Francis, at the G0 review: if tranche 2 is not measured by 11-26, freeze `library-v1` on time
   with the tranche-1 bricks (vertebra, flexure, pad_plain, link_loop and the return strip, enough
   for every design so far) and let the tranche-2 and tranche-3 bricks join in cycle 2 as the spec
   says, rather than moving G1.
3. Not proposed: printing without approval, or moving G1. Moving G1 eats into G2 (2026-12-20),
   whose ten rounds and three arms need about three weeks.

## Alternatives

- Wait for the H2D for everything: keeps the camera workflow, loses about a day per day offline.
- All TPU on the P1S, including tranche 2: about a week of hand starts without a camera; possible
  if Raman prefers it.
