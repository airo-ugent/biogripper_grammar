from biogripper.scout.cards import Card


def card(refs, name="x", **kw):
    return Card(id="blk_x", name=name, organism="o", structure="s", function="f", mechanism="m", bio_scale_mm=(5, 50), print_scale_mm=(5, 50),
                references=refs, status="scouted", provenance={"query": "q", "worker": 0, "batch": 1}, **kw)
