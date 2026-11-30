# Bio-block cards (level 1 of the library)

One markdown card per biological mechanism, indexed in `index.yaml` (`id, name, organism,
status, restricted, card`). Cards are written by the Qwen scout workers (plan Task 16), kept
only when `biogripper scout verify` resolves every reference to a DOI or arXiv id, ranked by
`scout rank`, and given their status by the brick-curator's promotion decisions in
`docs/decisions/`: `scouted`, `verified`, `promoted` (into a level-2 brick that cites the card
in `sources:`), `merged` (a variant of an existing brick), `parked` or `rejected` with the
reason. Batch 0 holds the cards the Nijs brief and the prior-art scout already support.
Cards carry our own summary and the reference, never copied text beyond a 30-word quote.

## Card format

`<id>.md` is YAML front matter with the `Card` fields of `biogripper/scout/cards.py`, then a
short prose body generated from them. The front matter is the record; `scout promote` and
`scout publish` write both parts, nobody edits the front matter by hand.

```yaml
---
id: blk_cat_tongue_hollow_papillae        # blk_<slug>, unique
name: Cat tongue hollow papillae
organism: Felis catus (domestic cat)
structure: ...                            # our own words, at most two sentences
function: ...
mechanism: ...
bio_scale_mm: [10.0, 63.0]                # the organism's functional unit
print_scale_mm: [15.0, 40.0]              # the proposed printed brick; rank checks 5 to 150 mm here
fdm_evidence: []                          # FDM (filament) prints only
other_print_evidence: ["TIGR brush, printed spines in silicone, process not stated, Noel and Hu 2018"]
actuation: [passive, host_jaw]            # tendon, passive, host_jaw, servo, pneumatic, vacuum, hydraulic, sma, other
parameters: [{name: spine_pitch_mm, min: 1.0, max: 4.0, unit: mm, note: null}]
references:
- {doi: 10.1073/pnas.1809544115, arxiv: null, title: Cats use hollow papillae to wick saliva into fur, year: 2018, resolved: true}
tags: [brush, clean]                      # grasp, wrap, lock, stiffen, conform, scrape, brush, wipe, adhere, clean, reach, capture
confidence: 0.6
status: verified
restricted: false
notes: ''
provenance: {query: ..., seed: s001, source: openalex, worker: s001, batch: 1}
---
```

Batch 0: the index lists the cycle-1 cards before their files exist; `biogripper scout verify
--blocks` reports each missing file. Write them as card JSON into
`experiments/scout/batch-00/cards/<id>.json` with the ids of the index, run
`scout verify --batch 0`, then `scout publish --batch 0 --status promoted`, which writes the
`.md` files.
