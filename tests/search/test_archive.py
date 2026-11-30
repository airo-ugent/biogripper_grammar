import json
import pathlib

from biogripper.grammar.schema import Design
from biogripper.search.archive import CompositionArchive

FIX = json.loads(pathlib.Path("tests/fixtures/vertebral_3finger.json").read_text())


def test_insert_only_when_better_and_metrics_recomputable(tmp_path):
    a = CompositionArchive(tmp_path); d = Design.model_validate(FIX)
    assert a.try_insert(d, 0.40, b3=1.0).status == "new"
    assert a.try_insert(d, 0.30, b3=1.0).status == "not_better"
    assert a.try_insert(d, 0.55, b3=1.0).status == "improved"
    a.save(); b = CompositionArchive.load(tmp_path)
    assert b.coverage() == 1 / 150 and abs(b.qd_score() - a.qd_score()) < 1e-9
    assert abs(a.qd_score() - 1.55) < 1e-9          # score plus the 1.0 offset
    best, score = b.best(); assert best.design_id == d.design_id and score == 0.55


def test_other_cell_and_heatmap(tmp_path):
    a = CompositionArchive(tmp_path); d = Design.model_validate(FIX)
    r1 = a.try_insert(d, 0.4, b3=0.05); r2 = a.try_insert(d, 0.2, b3=5.0)
    assert r1.status == r2.status == "new" and r1.cell != r2.cell
    # fixture b2 7.19 (taper of 2026-10-14): bin 3 under the old edges, bin 2 under the
    # prereg-v1 edges of 2026-10-23 (5.94 to 7.41)
    assert r1.cell == (2, 2, 0) and r2.cell == (2, 2, 4)
    a.heatmap(tmp_path / "h.png"); assert (tmp_path / "h.png").stat().st_size > 0


def test_b3_no_grasp_sentinel_enters_bin_zero_without_a_schema_change(tmp_path):
    """prereg item 4 (docs/decisions/2026-10-23-b3-probe.md): "no grasp" carries the lost value
    5 N / 100 mm = 0.05 N/mm; the archive puts it in b3 bin 0 and stores the raw b3, from which
    the sentinel is read back (equal to `protocol.B3_LOST_N_PER_MM`); the parquet columns are
    the same as for a measured value."""
    import pandas as pd

    from biogripper.sim.protocol import B3_LOST_N_PER_MM

    a = CompositionArchive(tmp_path); d = Design.model_validate(FIX)
    r = a.try_insert(d, 0.2, b3=B3_LOST_N_PER_MM)
    assert r.status == "new" and r.cell[2] == 0
    a.save()
    df = pd.read_parquet(tmp_path / "archive.parquet")
    assert float(df.iloc[0]["b3"]) == B3_LOST_N_PER_MM
    b = CompositionArchive(tmp_path / "measured"); b.try_insert(d, 0.2, b3=2.0); b.save()
    assert list(pd.read_parquet(tmp_path / "measured" / "archive.parquet").columns) == list(df.columns)
