# Bricks must be biologically inspired

Date: 2026-11-14 13:30. Direction from Raman Talwar in `#general` (thread ts 1794658951.496629):
"this engineered approach is not what we want, we want bio inspired. if qwen subagents can not
find something, you can ask an opus 5.5 to do the literature search. Biologically inspired blocks
are key." Recorded by the orchestrator. Open to change by Francis (owner).

## What it means

- A mechanism brick needs at least one source card with a real organism. Design hints from
  engineering papers may stay as secondary sources, never as the only ones.
- Search order for a missing biological source: the existing cards (1,690 of 2,467 carry an
  organism), then Qwen scout workers, then a literature search by an Opus agent.
- Interface adapters (`iso50`, `rm49`, `rq85_finger`, `dg2f_tip`, `host_jaw`) are not mechanisms
  and are out of scope.

## State on 2026-11-14 (from `grammar/bricks/*.yaml` against `grammar/blocks/index.yaml`)

Mechanism bricks with no biological source card:

| Brick | Status | Sources |
|---|---|---|
| `pad_miura` | template | 4 engineering cards (Miura-origami fabric gripper faces, PLA-TPU bonding) |
| `tip_corner_scraper` | template | 2 engineering cards (toilet-cleaning wedge, composites corner tool) |
| `wrist_cross_flexure` | template | 1 engineering card (cross-axis flexural pivot) |
| `wrist_waterbomb` | template | 1 engineering card (waterbomb crease pattern) |

Bricks whose `biology` field says "none" although they cite organism cards, to be re-read:
`flexure`, `pad_plain`, `pad_pocket`, `pad_tread`, `spool`, `finger_root`.

## Next

The brick-curator (Opus) audits these ten bricks: a biological source per brick with resolved
references, or a recommendation to replace or retire the brick. No brick YAML, template or
library status changes before that entry is reviewed. Earlier decisions that admitted engineered
bricks (`2026-10-21-promotions-batch-04.md`, the `tip_corner_scraper` entry of 2026-10-26, the
wrist promotions of 2026-10-14 and 10-15) stand until then.

## Alternatives

- Keep engineered bricks where a cleaning task needs them (the earlier practice): rejected by
  this direction.
- Retire the four bricks at once: not done; two wrists and the corner tip cover tasks no other
  brick covers, so a biological replacement is sought first.
