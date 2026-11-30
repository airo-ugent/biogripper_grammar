"""The brick catalogue (plan Task 28): the committed pages are what `scripts/make_catalogue.py`
writes today (a stale catalogue fails here), every brick has a page, the page sections follow
`_template.md`, and a restricted brick's page carries no numbers."""

import importlib.util
import pathlib
import re

import pytest

from biogripper.grammar.bricks import load_registry

ROOT = pathlib.Path(__file__).resolve().parents[2]
KIT = ROOT / "docs" / "kit"
_spec = importlib.util.spec_from_file_location("make_catalogue", ROOT / "scripts" / "make_catalogue.py")
mc = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(mc)


@pytest.fixture(scope="module")
def generated(tmp_path_factory):
    out = tmp_path_factory.mktemp("kit")
    return out, mc.generate(out)


def test_regeneration_matches_committed(generated):
    out, files = generated
    stale = [rel for rel in sorted(files)
             if not (KIT / rel).exists() or (KIT / rel).read_bytes() != (out / rel).read_bytes()]
    assert not stale, ("catalogue is stale; run `uv run python scripts/make_catalogue.py` and commit: "
                       + ", ".join(stale))
    committed = {p.name for p in (KIT / "catalogue").glob("*.md")} - {"_template.md"}
    assert committed == {pathlib.Path(r).name for r in files if r.startswith("catalogue/")}


def test_every_brick_has_a_page(generated):
    out, _ = generated
    reg = load_registry(str(ROOT / "grammar" / "bricks"))
    assert reg
    for name in reg:
        assert (out / "catalogue" / f"{name}.md").exists(), name
        assert f"[`{name}`]({name}.md)" in (out / "catalogue" / "README.md").read_text()


def test_sections_follow_template(generated):
    out, _ = generated
    tmpl = [ln[3:] for ln in (KIT / "catalogue" / "_template.md").read_text().splitlines() if ln.startswith("## ")]
    assert tmpl == mc.SECTIONS
    for p in sorted((out / "catalogue").glob("*.md")):
        if p.name == "README.md":
            continue
        heads = [ln[3:] for ln in p.read_text().splitlines() if ln.startswith("## ")]
        assert heads == tmpl, p.name


def test_restricted_page_has_no_numbers(generated):
    out, _ = generated
    reg = load_registry(str(ROOT / "grammar" / "bricks"))
    restricted = [n for n, s in reg.items() if s.restricted]
    for name in restricted:
        body = (out / "catalogue" / f"{name}.md").read_text()
        body = body.split("## Decision entries")[0]
        assert not re.search(r"\d", body.replace("blk_", "")), name
        for p in reg[name].params:
            assert f"`{p}`" in body


def test_restricted_cards_by_id_only(generated):
    out, _ = generated
    import yaml
    index = yaml.safe_load((ROOT / "grammar" / "blocks" / "index.yaml").read_text())
    blocks = (out / "blocks.md").read_text()
    for e in index:
        if e.get("restricted"):
            assert e["name"] not in blocks, e["id"]
            assert f"`{e['id']}` (restricted)" in blocks


def test_prose_files_are_inserted(generated):
    """Every section of every committed prose file appears verbatim on its generated page (the
    byte-identity test above then pins the page), and the placeholder appears only where the
    prose file has no such section. Restricted bricks ignore prose."""
    out, _ = generated
    reg = load_registry(str(ROOT / "grammar" / "bricks"))
    files = sorted((ROOT / mc.PROSE).glob("*.md"))
    assert (ROOT / mc.PROSE / "vertebra.md") in files   # the seeded example
    for p in files:
        assert p.stem in reg, f"prose for an unknown brick: {p.name}"
        prose = mc.load_prose(p.stem)
        page = (out / "catalogue" / f"{p.stem}.md").read_text()
        if reg[p.stem].restricted:
            assert "hand-written" not in page
            continue
        assert prose
        for section, text in prose.items():
            assert text in page, (p.name, section)
        n_missing = len(set(mc.PROSE_SECTIONS) - set(prose))
        assert page.count(mc.WRITER) == n_missing, p.name


def test_prose_unknown_section_fails(tmp_path, monkeypatch):
    (tmp_path / mc.PROSE).mkdir(parents=True)
    (tmp_path / mc.PROSE / "vertebra.md").write_text("## Purpose\n\ntext\n\n## Geometry\n\nnot allowed\n")
    monkeypatch.setattr(mc, "ROOT", tmp_path)
    with pytest.raises(ValueError, match="unknown section"):
        mc.load_prose("vertebra")


def test_blocks_counts_cover_every_card(generated):
    out, _ = generated
    import yaml
    n = len(yaml.safe_load((ROOT / "grammar" / "blocks" / "index.yaml").read_text()))
    assert f"Cards: {n}." in (out / "blocks.md").read_text()
