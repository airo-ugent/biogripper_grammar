# Procurement for the task set (plan Task 19)

Proposed 2026-10-20 by the sim-engineer from `hardware/fixtures/fixtures.yaml`. All prices are
rough estimates in euro incl. VAT, not quotes; no supplier has been contacted. "Lab has?" is to
confirm with Raman: nothing has been checked against the lab's stock. Francis and Remko confirm
the list in `#request` (spec section 14, item 3) before anything is ordered.

Lead-time classes: **in stock** (DIY, household or lab store, same week), **one week** (online
or wholesaler), **longer** (special order).

## To buy

| # | Item | For | Qty | Supplier type | Unit cost (est.) | Lead time | Lab has? |
|---|---|---|---|---|---|---|---|
| 1 | White gloss glazed ceramic wall tile 300 x 300 x 7 to 10 mm (one box, about 11 tiles per m2) | S1 (2), S4 (4), spares | 1 box | DIY store | 25 per box | in stock | to confirm with Raman |
| 2 | Stainless bowl, 24 cm rim, 5 to 7 cm deep, satin inside, flat base about 10 cm | S2 | 2 | household store | 15 | in stock | to confirm with Raman |
| 3 | PVC-U pressure pipe d63 x 3.0 mm (PN10, EN 1452), 1 m length, cut to 2 x 300 mm | S3 | 1 m | plumbing wholesaler or DIY store | 12 per m | one week | to confirm with Raman |
| 4 | Plywood 18 mm, cut to 600 x 800 mm (fixture plate) | all | 1 | DIY store (cut service) | 25 | in stock | to confirm with Raman (an MDF or aluminium plate of the same size would do) |
| 5 | Steel dowel pins 8 x 30 mm | locating pins | 20 | hardware or online | 0.30 | in stock | to confirm with Raman |
| 6 | F-clamps, 300 mm | plate on the lab table | 2 | hardware | 10 | in stock | to confirm with Raman (likely) |
| 7 | Anti-slip mat 1 mm, 300 x 300 mm | S1, S4 floor tile | 4 | DIY store | 3 | in stock | to confirm with Raman |
| 8 | Double-sided acrylic foam tape, 19 mm | S4 wall tile on the holders | 1 roll | DIY store | 10 | in stock | to confirm with Raman |
| 9 | M4 countersunk screws 12 mm and M4 heat-set inserts | S3 saddles, P1 stops | 20 each | hardware or online | 0.10 and 0.20 | in stock | to confirm with Raman (heat-set inserts likely in the kit stock) |
| 10 | Silicone bumper pads 8 mm | S2 ring | 6 | hardware | 0.20 | in stock | to confirm with Raman |
| 11 | Microfibre cloth 20 x 20 cm, 250 to 350 g/m2, hemmed or sealed edge | S1 to S4 wiping, M1, M2 | 24 | online (screen or lens cloths) | 1 | one week | to confirm with Raman |
| 12 | Kitchen sponge, plain polyurethane, about 10 x 7 x 3 cm, no scouring layer | M3 | 8 (one or two packs) | supermarket | 0.50 | in stock | to confirm with Raman |
| 13 | Dish brush with round handle, about 25 mm handle, about 30 cm long, nylon bristles | M4 (2), brush station (1) | 3 | household store or online (30 cm is long for a dish brush) | 4 | in stock to one week | to confirm with Raman |
| 14 | Dry-erase marker, black, bullet tip | dot grids | 10 | office supplies | 1.50 | in stock | to confirm with Raman (likely) |
| 15 | Isopropanol 1 L (or whiteboard cleaner) and lint-free wipes | cleaning the patches between trials | 1 L, 1 box | lab store | 10 | in stock | to confirm with Raman (likely) |
| 16 | 50 mL centrifuge tube, self-standing (skirted), PP, with cap | I1 | 2 (bag of 25) | lab supplier | 20 per bag | one week | to confirm with Raman (lab ware likely on hand; must be the skirted type) |
| 17 | Petri dish 90 x 15 mm, polystyrene, with lid | I2 | 2 (pack of 20) | lab supplier | 8 per pack | one week | to confirm with Raman (likely) |
| 18 | Reagent bottle 250 mL, HDPE or PP, round, about 60 x 140 mm | I3 (ballasted with water to 90 g) | 2 | lab supplier | 5 | one week | to confirm with Raman (a glass 250 mL bottle is 70 mm and over 200 g: not this item) |
| 19 | Laboratory spatula, stainless, flat blade, 200 mm | I4 | 2 | lab supplier | 8 | one week | to confirm with Raman (likely) |
| 20 | USB camera, 1920 x 1080 or more, manual focus and exposure | overhead coverage photos | 1 (+1 if S3/S4 get a side view) | electronics retailer | 80 | in stock | to confirm with Raman (the lab may have one or a RealSense) |
| 21 | Camera boom: articulated arm with a table clamp | camera mount | 1 (+1) | photo or electronics retailer | 30 | in stock | to confirm with Raman |
| 22 | LED panel, diffuse, with stand or clamp | constant light for the photos | 1 | photo or electronics retailer | 40 | in stock | to confirm with Raman |
| 23 | Kitchen scale 0.1 g | weighing the media and instruments (Task 18, Task 26) | 1 | household or lab store | 20 | in stock | to confirm with Raman (likely a lab balance) |

Estimated total if nothing is on hand: about 550 euro (items 1 to 23 at the quantities above,
with one extra camera and boom); most likely well under half of that once the lab ware, camera,
clamps and markers on hand are ticked.

Consumables per session (README, "Trial logistics"): 10 cloths (washed between sessions), 1 sponge,
1 marker (assumption until the pilot), 0.1 L isopropanol.

## Printed fixtures

First-cut envelopes from `scripts/fixtures/printed_fixtures.py` (STLs in `build/fixtures/`,
git-ignored), sliced on 2026-10-20 with `~/tools/bambu-agent/scripts/slice.sh` and the stock H2D
profiles (0.20 mm Standard; Generic PLA on the left nozzle, Generic TPU on the right, no project
overrides). The cad-engineer details them (fillets, insert bosses, the ring seat from the
measured bowl) before printing; the numbers will move. Print class `calibration` (plan Task 19
step 4): each job needs the `#request` approval and goes through the print workflow.

| Part | For | Material | Qty | Per part (slice) | Total |
|---|---|---|---|---|---|
| P1 tile corner stop (L 40 x 40 x 5 mm) | S1 and S4 floor tiles, 4 per tile | PLA | 16 | 2.4 g, 11 min | 38 g, 176 min |
| P2 pipe cradle (bar 300 x 60 x 6 mm, two saddles R 31.5 mm) | S3 | PLA | 2 | 91.2 g, 140 min | 182 g, 280 min |
| P3 corner L-holder (120 x 60 x 120 mm, gusset) | S4 wall, 2 per corner | PLA | 4 | 50.1 g, 121 min | 200 g, 484 min |
| P4 bowl cradle ring (OD 200 mm, 12 mm) | S2 | PLA | 2 | 54.5 g, 86 min | 109 g, 172 min |
| P5 tile stencil 220 x 220 x 1 mm, 10 x 10 holes 5 mm | S1 | PLA | 2 | 56.5 g, 94 min | 113 g, 188 min |
| P6 bowl stencil (shell on the measured profile) | S2 | PETG | 2 | not sliced: designed after the bowl is bought; about 60 g estimated from the shell area | about 120 g |
| P7 pipe stencil 220 x 120 x 0.8 mm, 10 x 5 holes | S3 | TPU 95A | 2 | 25.2 g, 116 min | 50 g, 232 min |
| P8 corner stencil 220 x 120 x 1 mm, 10 x 5 holes (floor and wall) | S4 | PLA | 4 | 30.9 g, 54 min | 124 g, 216 min |
| P9 spatula support block 40 x 20 x 30 mm | I4 | PLA | 4 | 9.1 g, 29 min | 36 g, 116 min |
| P10 brush-station holder 80 x 60 x 40 mm | brush station | PLA | 1 | 39.1 g, 63 min | 39 g, 63 min |

Sliced total (P6 excluded): PLA 841 g, TPU 50 g; 1,927 min (32 h) as single-part jobs, less when
parts share a plate. PLA fits one 1 kg spool; the TPU stencil runs on the TPU already on the
right nozzle (request 6).
