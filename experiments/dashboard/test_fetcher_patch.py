"""Offline test of fetcher-patch-2026-10-20.diff against Raman's dashboard fetcher.

Copies ~/tools/dashboard/fetch_inspiration.py and build_dashboard.py into a temp directory, applies
the diff there with `git apply`, and checks the new search terms on the image audit's twenty worst
examples (experiments/dashboard/image-audit-2026-10-17.md). The HTTP call is stubbed: nothing
leaves the machine and the dashboard checkout is only read. Skipped when the dashboard files are
absent. Run: uv run pytest experiments/dashboard/test_fetcher_patch.py
"""

from __future__ import annotations

import importlib.util
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
DIFF = HERE / "fetcher-patch-2026-10-20.diff"
CORRECTIONS = HERE / "image-corrections-2026-10-17.json"
DASHBOARD = Path(os.environ.get("BIOGRIPPER_DASHBOARD", Path.home() / "tools" / "dashboard"))
SOURCES = ("fetch_inspiration.py", "build_dashboard.py", "README.md")

pytestmark = pytest.mark.skipif(
    not all((DASHBOARD / name).is_file() for name in SOURCES) or shutil.which("git") is None,
    reason="dashboard fetcher or git not available",
)

# (key, organism text from the card, query_for() after the patch, corrected term from the audit)
WORST = [
    ("block:blk_half_cycle_carpal_ligament_straps",
     "Homo sapiens (fresh cadaver wrist joints, n = 5)", "Wrist", "Wrist"),
    ("block:blk_biofilm_lodges_in_print_corrugation",
     "Streptococcus mutans UA159 (oral bacterium) colonising thermoplastic appliance skins",
     "Streptococcus mutans", "Streptococcus mutans"),
    ("block:blk_intertransversarii_oblique_flexion_roll",
     "Ateles geoffroyi (live stimulation), Ateles paniscus and Lagothrix lagotricha (dissections), "
     "plus Alouatta, Cebus apella and nonprehensile comparators", "Ateles geoffroyi", "Ateles geoffroyi"),
    ("block:blk_segmental_pressure_latch_behind_the_tip",
     "Maturing plant axes and sclerotizing arthropod cuticle (shape fixation just behind a growing front)",
     "shape fixation just behind growing front", "Arthropod cuticle"),
    ("block:blk_oil_retaining_mushroom_microstructure",
     "Chrysomelidae leaf-beetle setae (artificial mushroom array tested in oil)",
     "Chrysomelidae leaf-beetle setae", "Chrysomelidae"),
    ("brick:vertebra", "brittle-star arm ossicle (Nijs 2026, pp. 30-31, 60-64)",
     "brittle-star arm ossicle", "Brittle star"),
    ("brick:jamming_string", "beaded-string jamming joint (arXiv 2502.04190)",
     "beaded-string jamming joint", None),
    ("brick:pad_scales", "snake ventral scales (anisotropic friction)", "anisotropic friction", "Snake scale"),
    ("brick:dxl_joint", "intersegmental muscle (abstracted); decision D7 2026-10-14",
     "intersegmental muscle", "Skeletal muscle"),
    ("block:blk_thumb_index_snap_pinch_fabric_cusp_grasp", "Homo sapiens (thumb-index finger pinch)",
     "Thumb", "Human hand"),
    ("block:blk_slip_on_soft_fingertip_sleeve", "Homo sapiens (fingertip pulp pad beneath a stiff skin layer)",
     "Finger", "Fingertip"),
    ("block:blk_series_double_rocker_four_bar_finger",
     "Homo sapiens (adult finger chain: metacarpophalangeal, proximal and distal interphalangeal joints; "
     "the thumb has no intermediate phalanx)", "Finger", "Interphalangeal joints"),
    ("block:blk_curved_beam_instrumented_compliant",
     "Homo sapiens (fingertip pulp in series with a joint as the analogue; the source is an engineered "
     "hand with no organism)", "Finger", "Finger"),
    ("block:blk_electrically_gated_active_hook_seam",
     "Unnamed 'micro active hooks found in some species of plants and animals' in the source wording; "
     "the built device uses no organism", None, None),
    ("block:blk_locust_ovipositor_digging_valve_pair",
     "Acrididae locust, female (genus/species not named in the abstract I read)", "Acrididae locust", "Acrididae"),
    ("block:blk_bend_and_shorten_cable_joint_column",
     "Octopoda and Elephantidae hydrostatic arm (analogy proposed by this scout; Tang 2025 attributes its "
     "inspiration to origami, not to an animal)", "Octopoda and Elephantidae hydrostatic arm", "Octopus"),
    ("block:blk_twisted_string_tendon_muscle", "Vertebrata skeletal muscle-tendon unit (abstracted)",
     "Tendon", "Tendon"),
    ("block:blk_figure_eight_tendon_three_joint_finger", "Homo sapiens (human long finger, MCP-PIP-DIP chain)",
     "Finger", "Human finger"),
    ("block:blk_duo_gland_switchable_adhesive_footprint", "Asterias rubens and Leptasterias hexactis (sea stars)",
     "Asterias rubens", "Asterias rubens"),
    ("block:blk_annular_pulley_tendon_trochlea", "Homo sapiens (finger flexor sheath, A1 and A3 bands)",
     "Tendon sheath", "Tendon sheath"),
]

# What Wikipedia returned on 2026-10-16 for the old terms (the audit's "Wikipedia returned" column).
OLD_TERMS = {
    "fresh cadaver wrist joints, n = 5": "Bucha massacre",
    "Nijs 2026, pp. 30-31, 60-64": "2026 in international kart racing",
    "arXiv 2502.04190": "Multi-service tactical brevity code",
    "anisotropic friction": "Physical vapor deposition",
    "live stimulation": "Sexual stimulation",
    "sea stars": "Sea the Stars",
}


@pytest.fixture(scope="module")
def fetcher(tmp_path_factory):
    work = tmp_path_factory.mktemp("dashboard")
    for name in SOURCES:
        shutil.copy2(DASHBOARD / name, work / name)
    result = subprocess.run(["git", "apply", str(DIFF)], cwd=work, capture_output=True, text=True)
    assert result.returncode == 0, f"diff does not apply to the current dashboard: {result.stderr}"
    sys.path.insert(0, str(work))
    try:
        spec = importlib.util.spec_from_file_location("fetch_inspiration_patched", work / "fetch_inspiration.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
    finally:
        sys.path.remove(str(work))
    return module


class FakeWiki:
    """Stands in for lookup() and get(): answers from a table, records every term searched."""

    def __init__(self, table=None):
        self.table = table or {}
        self.searched = []

    def lookup(self, term):
        self.searched.append(term)
        title = self.table.get(term, term)
        if title is None:
            return None
        if isinstance(title, dict):
            return dict(title)
        return {"title": title, "page": f"https://en.wikipedia.org/wiki/{title.replace(' ', '_')}",
                "thumb": f"https://upload.wikimedia.org/{title.replace(' ', '_')}.jpg", "disambiguation": False}

    def get(self, url, *args, **kwargs):
        return b"\xff\xd8 fake jpeg"


def run(fetcher, monkeypatch, tmp_path, cards, wiki, *argv):
    def no_network(*args, **kwargs):
        raise AssertionError("network access in an offline test")

    monkeypatch.setattr(fetcher.urllib.request, "urlopen", no_network)
    monkeypatch.setattr(fetcher, "cards", lambda repo: iter(cards))
    monkeypatch.setattr(fetcher, "lookup", wiki.lookup)
    monkeypatch.setattr(fetcher, "get", wiki.get)
    monkeypatch.setattr(fetcher.time, "sleep", lambda seconds: None)
    cache = tmp_path / "cache"
    assert fetcher.main(["--repo", str(tmp_path), "--cache", str(cache), "--delay", "0", *argv]) == 0
    return json.loads((cache / "index.json").read_text(encoding="utf-8"))


@pytest.mark.parametrize("key,raw,term,corrected", WORST, ids=[row[0] for row in WORST])
def test_query_for_worst_examples(fetcher, key, raw, term, corrected):
    assert fetcher.query_for(raw) == term


def test_corrections_drive_the_worst_examples(fetcher, monkeypatch, tmp_path):
    wiki = FakeWiki()
    index = run(fetcher, monkeypatch, tmp_path, [(k, raw) for k, raw, _, _ in WORST], wiki,
                "--corrections", str(CORRECTIONS))
    for key, raw, term, corrected in WORST:
        entry = index[key]
        assert entry["query"] == corrected, key
        assert entry["correction"] == CORRECTIONS.name, key
        if corrected is None:
            assert entry["file"] is None and entry["title"] is None, key
        else:
            assert entry["title"] == corrected and entry["file"], key
    # Null corrections never reach the search; every other key is searched with its corrected term first.
    assert sorted(set(wiki.searched)) == sorted({c for _, _, _, c in WORST if c})


def test_refresh_corrected_is_idempotent(fetcher, monkeypatch, tmp_path):
    cards = [(k, raw) for k, raw, _, _ in WORST]
    run(fetcher, monkeypatch, tmp_path, cards, FakeWiki(), "--corrections", str(CORRECTIONS))
    again = FakeWiki()
    run(fetcher, monkeypatch, tmp_path, cards, again, "--corrections", str(CORRECTIONS), "--refresh-corrected")
    assert again.searched == []


def test_refresh_corrected_redoes_entries_without_the_marker(fetcher, monkeypatch, tmp_path):
    cache = tmp_path / "cache"
    cache.mkdir()
    old = {"brick:pad_scales": {"query": "Snake scale", "title": "Snake scale", "page": None,
                                "file": "brick_pad_scales.jpg", "fetched": "2026-10-16T16:00:00+02:00"}}
    (cache / "index.json").write_text(json.dumps(old), encoding="utf-8")
    plain = FakeWiki()
    run(fetcher, monkeypatch, tmp_path, [("brick:pad_scales", WORST[7][1])], plain, "--corrections", str(CORRECTIONS))
    assert plain.searched == []  # same query, no flag: cached as before
    forced = FakeWiki()
    index = run(fetcher, monkeypatch, tmp_path, [("brick:pad_scales", WORST[7][1])], forced,
                "--corrections", str(CORRECTIONS), "--refresh-corrected")
    assert forced.searched == ["Snake scale"] and index["brick:pad_scales"]["correction"] == CORRECTIONS.name


def test_without_corrections_the_rules_retry(fetcher, monkeypatch, tmp_path):
    """Old wrong titles from the audit come back from the stub; the stem and page checks retry."""
    table = dict(OLD_TERMS)
    table.update({
        "snake ventral scales": "Snake scale",
        "intersegmental muscle": "Standing",
        "brittle-star arm ossicle": "List of echinoderm anatomy terms",
        "Chrysomelidae leaf-beetle setae": {"title": "Seta (disambiguation)", "page": None,
                                            "thumb": None, "disambiguation": True},
    })
    wiki = FakeWiki(table)
    keys = {"brick:pad_scales", "brick:dxl_joint", "brick:vertebra", "block:blk_oil_retaining_mushroom_microstructure",
            "block:blk_half_cycle_carpal_ligament_straps", "brick:jamming_string"}
    cards = [(k, raw) for k, raw, _, _ in WORST if k in keys]
    index = run(fetcher, monkeypatch, tmp_path, cards, wiki, "--corrections", "none")
    assert index["brick:pad_scales"]["title"] == "Snake scale"  # implausible hit, taxon retry wins
    assert index["brick:dxl_joint"]["title"] == "Standing"  # nothing better: kept, not dropped
    assert index["brick:vertebra"]["title"] is None  # a list page is never used
    assert index["block:blk_oil_retaining_mushroom_microstructure"]["title"] is None  # disambiguation
    assert index["block:blk_half_cycle_carpal_ligament_straps"]["title"] == "Wrist"
    assert index["brick:jamming_string"]["query"] == "beaded-string jamming joint"
    assert all("correction" not in entry for entry in index.values())
    # The old citation and metadata terms are never sent; "anisotropic friction" still is (then retried).
    assert not (set(OLD_TERMS) - {"anisotropic friction"}) & set(wiki.searched)
    assert wiki.searched[wiki.searched.index("anisotropic friction") + 1] == "snake ventral scales"


def test_organism_none_ignores_analogue_corrections(fetcher, monkeypatch, tmp_path):
    corrections = tmp_path / "image-corrections-2099-01-01.json"
    corrections.write_text(json.dumps({"block:x": {"query": "Cephalopod", "reason": "analogue"},
                                       "block:y": {"query": None, "reason": "no image"}}), encoding="utf-8")
    wiki = FakeWiki()
    index = run(fetcher, monkeypatch, tmp_path,
                [("block:x", "none (design rule for a bending finger; the biological analogue is a wrapping arm)"),
                 ("block:y", "Homo sapiens (thumb)")], wiki, "--corrections", str(corrections))
    assert wiki.searched == []
    assert index["block:x"]["query"] is None and "correction" not in index["block:x"]
    assert index["block:y"] == {**index["block:y"], "query": None, "file": None, "correction": corrections.name}


def test_default_corrections_file_is_the_newest(fetcher, tmp_path):
    folder = tmp_path / "experiments" / "dashboard"
    folder.mkdir(parents=True)
    for day in ("2026-10-17", "2026-11-02"):
        (folder / f"image-corrections-{day}.json").write_text("{}", encoding="utf-8")
    assert fetcher.newest_corrections(tmp_path).name == "image-corrections-2026-11-02.json"
    assert fetcher.newest_corrections(tmp_path / "nowhere") is None
