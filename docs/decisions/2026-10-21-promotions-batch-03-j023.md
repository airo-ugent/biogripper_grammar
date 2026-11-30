# Promotions, batch 3, the four j023 escalation cards (2026-10-21)

Machine-readable block for `scout promote --batch 03 --decisions
docs/decisions/2026-10-21-promotions-batch-03-j023.md`. The decisions and their reasons are in
`docs/decisions/2026-10-21-promotions-batch-04.md` (section "The four j023 escalation cards of
batch 3"); they sit here because `scout promote` decides only cards of the batch it runs on, and
these four cards were written by Opus for batch 3 after its promotion pass
(`docs/decisions/2026-10-20-promotions-batch-03.md`, escalated seeds, row j023). The file name
does not match `*promotions-batch-03.md`, so a plain `scout promote --batch 03` still reads the
batch-3 entry. Decided by the brick-curator (Claude Opus 5.5), 2026-10-21.

```yaml
decisions:
  - {card: blk_hummingbird_jaw_thin_sheet_snap_clamp, action: park, reason: "criteria 1 and 3: PVC sheet, abstract only, sheet size and trigger rotation unknown; merge into tip_bistable as a trigger end_rotation variant of the open ribbon_pair form with the full text's sheet dimensions and a PETG sheet coupon with a measured snap force"}
  - {card: blk_sea_anemone_bistable_pin_array_dome, action: park, reason: "criteria 1, 2 and 3: material, size and reset unknown (cached text is the repository landing page); promote as a tip with the full text and a TPU or PETG dome coupon that snaps and resets"}
  - {card: blk_push_triggered_bistable_helical_coiling, action: park, reason: "criterion 1: folded origami sheet, not printed; promote as a wrap tip for the spatula and bottle carry with a printed PETG crease pattern that keeps both stable states"}
  - {card: blk_snap_through_spherical_rim_gripper, action: park, reason: "criteria 1 and 2: drive and manufacture unknown from the abstract; promote with the full text's drive and a printed shell"}
```
