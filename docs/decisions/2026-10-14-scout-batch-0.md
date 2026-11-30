# Scouting batch 0: nine curator-written cards promoted (2026-10-14)

Context: plan Task 16 step 6. The cycle-1 bricks cite nine level-1 card ids that the blocks
index listed as placeholders (`status: scouted`, no card file). Batch 0 writes these cards by
hand from the Nijs thesis brief, the Nijs CAD handover (`assets/nijs/`) and the prior-art
scout, with no Qwen worker (`provenance.worker: curator`, `batch: 0`). Card JSON:
`experiments/scout/batch-00/cards/`; published cards: `grammar/blocks/<id>.md`.

Verification: `biogripper scout verify --batch 0` resolved all 17 references (Crossref or
arXiv, title match) for 9 of 9 cards; none dropped, no embedded instructions.
`scout publish --batch 0 --status promoted` wrote the cards and the index;
`scout verify --blocks` reports no index problems. The Nijs thesis is unpublished and is cited
in `notes` only; every card has at least one public resolved reference.

Decision: all nine cards are `promoted`, because the bricks that cite them already exist in
`grammar/bricks/` (cycle 1); no new brick, merge, park or reject in this batch.

| Card | Status | Cited by brick(s) | Anchor reference |
|---|---|---|---|
| blk_brittle_star_ossicle | promoted | vertebra | LeClair 1997, An in vivo comparative study of intersegmental flexibility in the ophiuroid arm, doi:10.2307/1542737 |
| blk_brittle_star_lock | promoted | intervertebral | Tomholt et al. 2020, The structural origins of brittle star arm kinematics, doi:10.1016/j.jsb.2020.107481 |
| blk_brittle_star_disc | promoted | palm | Wakita et al. 2020, A general model of locomotion of brittle stars with a variable number of arms, doi:10.1098/rsif.2019.0374 |
| blk_fin_ray | promoted | fin_ray | Alben, Madden and Lauder 2007, The mechanics of active fin-shape control in ray-finned fishes, doi:10.1098/rsif.2006.0181 |
| blk_log_spiral | promoted | log_spiral, taper | Wang et al. 2023, SpiRobs, arXiv:2303.09861 |
| blk_beaded_string | promoted | jamming_string | Compliant beaded-string jamming for variable stiffness anthropomorphic fingers 2025, arXiv:2502.04190 |
| blk_bird_tendon_lock | promoted | ratchet | Quinn and Baumel 1990, The digital tendon locking mechanism of the avian foot (Aves), doi:10.1007/bf00312195 |
| blk_snake_scale | promoted | pad_scales | Hu et al. 2009, The mechanics of slithering locomotion, doi:10.1073/pnas.0812533106 |
| blk_venus_flytrap | promoted | tip_bistable | Forterre et al. 2005, How the Venus flytrap snaps, doi:10.1038/nature03185 |

FDM evidence, as recorded on the cards: the Nijs P1 to P5 prints (Bambu P1S, TPU 95A, PLA and
PETG hub) for the three brittle-star cards; SpiRobs (Bambu X1C, eTPU-95A) for the log spiral;
Ender 3 TPU 83A and PLA for the beaded string; NinjaFlex/PLA (Crooks et al. 2016) for the fin
ray; a Prusa MK4 TPE print for the flytrap lobe, which was not bistable. No FDM evidence was
found for the bird tendon lock or the snake scales; both carry a mechanical argument in
`notes`, and their coupons (Task 18) are the first FDM test.

Open: `pad_bristle` still has `sources: []` (waits for an insect grooming-comb card); batch 1
should seed it. The `snap_n` parameter of `tip_bistable` is read as a snap force in N on the
card; the template that defines it is not written yet.

Decided by: brick-curator (Claude Opus 5.5) for the Fable orchestrator, 2026-10-14; Francis
reads the list at G0.
