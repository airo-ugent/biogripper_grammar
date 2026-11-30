# Scouting brief, batch NN

Written by the brick-curator (plan Task 16, Step 7). `uv run biogripper scout brief --batch NN`
checks this file; `uv run biogripper scout run --brief <this file> --batch NN --workers 16`
runs one Qwen scout worker per seed.

## Scope

What the batch looks for and why, against the task set (`assets/tasks/`), the registry
(`grammar/bricks/`) and the gaps the previous batch left. Breadth per the project brief:
robotics, biology, biomechanics, soft robotics, compliant mechanisms, prosthetics,
origami-inspired design, tendon-driven systems, FDM printing; mechanisms that reach into
narrow or occluded spaces; Dynamixel-integrated actuation.

## Mechanism classes

One paragraph per class: grasp and wrap; lock and hold; stiffness switching; conforming pads
and skins; scraping and wiping organs; bristle and comb arrays; debris capture; adhesion
without vacuum; reach into narrow spaces; any gap from the previous batch.

## Promotion criteria

The six criteria of `.claude/agents/brick-curator.md` (printable at 5 to 150 mm in TPU 95A,
PETG or PLA; tendon, servo, passive or host-jaw actuation; at most eight parameters; a
resolved reference for the mechanism; not a duplicate; relevance to the task set).

## Yield target

At least 40 verified cards.

## Query seeds

150 to 250 seeds. `source` is one of `openalex`, `s2`, `crossref`, `arxiv` or `all` (all four).
The ids must be unique; the launcher writes `batch-NN/raw/<id>.json` per seed. The parser
reads this yaml block (a markdown table `| id | class | source | query |` also works).

```yaml
classes:
  - grasp and wrap
  - lock and hold
  - stiffness switching
  - conforming pads and skins
  - scraping and wiping organs
  - bristle and comb arrays
  - debris capture
  - adhesion without vacuum
  - reach into narrow spaces
# Card rules for this batch, copied into every worker prompt (optional; one line each).
rules:
  - "Classes needing FDM evidence: only a source that says FDM or filament fills fdm_evidence."
seeds:
  - {id: s001, class: scraping and wiping organs, source: openalex, query: "cat tongue papillae grooming mechanics"}
  - {id: s002, class: bristle and comb arrays, source: s2, query: "insect antenna cleaning comb mechanics"}
  - {id: s003, class: reach into narrow spaces, source: arxiv, query: "tapered tendon-driven continuum robot 3D printed"}
  # one paper read in full by the PDF route (open access only; a paywalled DOI yields no cards):
  - {id: d001, class: lock and hold, source: doi, doi: 10.1109/robosoft51838.2021.9479209, query: "two-way snap gripper: snap force, print process"}
```
