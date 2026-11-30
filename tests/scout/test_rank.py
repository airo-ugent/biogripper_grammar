from biogripper.grammar.bricks import load_registry
from biogripper.scout.cards import Reference
from biogripper.scout.rank import rank_cards

from .helpers import card


def test_rank_prefers_evidence_and_scale():
    strong = card([Reference(doi="10.1/a", title="t", year=2024, resolved=True)], name="a")
    strong.fdm_evidence = ["printed TPU, 2021"]
    strong.actuation = ["tendon"]
    strong.tags = ["conform", "clean"]
    weak = card([Reference(doi="10.1/b", title="t", year=2024, resolved=True)], name="b")
    weak.print_scale_mm = (500, 2000)
    weak.bio_scale_mm = (1, 3)
    weak.id = "blk_b"
    df = rank_cards([weak, strong], load_registry(), task_tags={"conform", "clean", "scrape", "brush"})
    assert df.iloc[0]["id"] == strong.id and list(df["rank"]) == [1, 2]


def test_rank_is_deterministic_and_novelty_counts():
    a = card([Reference(doi="10.1/a", title="t", year=2024, resolved=True)], name="Brittle star ossicle")
    a.id = "blk_brittle_star_ossicle"  # cited by the vertebra brick
    b = card([Reference(doi="10.1/b", title="t", year=2024, resolved=True)], name="Bee pollen comb")
    b.id = "blk_bee_pollen_comb"
    reg = load_registry()
    df1, df2 = rank_cards([a, b], reg), rank_cards([b, a], reg)
    assert df1.equals(df2)
    nov = dict(zip(df1["id"], df1["novelty"]))
    assert nov["blk_brittle_star_ossicle"] == 0.0 and nov["blk_bee_pollen_comb"] == 1.0


def test_rank_empty():
    assert len(rank_cards([], {})) == 0


def test_other_print_evidence_counts_half_of_fdm():
    from biogripper.scout.rank import WEIGHTS

    ref = [Reference(doi="10.1/a", title="t", year=2024, resolved=True)]
    fdm, resin, both, none = (card(ref, name=n) for n in ("f", "r", "b", "n"))
    for c, i in zip((fdm, resin, both, none), "frbn"):
        c.id = f"blk_{i}"
    fdm.fdm_evidence = both.fdm_evidence = ["TPU on a filament printer, 2021"]
    resin.other_print_evidence = both.other_print_evidence = ["resin SLA, 2022"]
    s = {r["id"]: r["score"] for _, r in rank_cards([fdm, resin, both, none], {}).iterrows()}
    assert WEIGHTS["other_print"] <= WEIGHTS["fdm"] / 2
    assert s["blk_f"] == s["blk_b"] > s["blk_r"] > s["blk_n"]
    assert s["blk_r"] - s["blk_n"] <= (s["blk_f"] - s["blk_n"]) / 2


def test_scale_check_uses_print_scale():
    ref = [Reference(doi="10.1/a", title="t", year=2024, resolved=True)]
    tiny_bio = card(ref, name="spine")
    tiny_bio.bio_scale_mm, tiny_bio.print_scale_mm = (0.2, 2.0), (10, 40)
    assert rank_cards([tiny_bio], {}).iloc[0]["scale"] == 1.0
