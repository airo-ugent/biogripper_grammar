"""STL export is byte-reproducible (docs/decisions/2026-10-21-stl-export-determinism.md).

`vertebra` (lock boss) and `pad_core` (core cells) fed OCCT booleans whose results held several
disjoint solids or faces; OCCT orders those from pointer-keyed maps, so the face order, and for
`pad_core` the diagonals of rectangular faces, changed between builds of the same parameters.
Both now cut or fuse one piece per boolean. These tests rebuild in one process (where the old
templates already varied) and compile a fixture in two processes.
"""

import hashlib
import json
import pathlib
import subprocess
import sys

import pytest

from biogripper.compiler.cad.base import MissingTemplate, export_part, load_cad
from biogripper.grammar.bricks import load_registry, with_defaults
from biogripper.grammar.schema import Brick

REG = load_registry()
ROOT = pathlib.Path(__file__).resolve().parents[2]
TEMPLATES = sorted(n for n, s in REG.items() if s.cad and not s.restricted)


def _hashes(name: str, p: dict, tmp: pathlib.Path, n: int) -> dict[str, set[str]]:
    cad = load_cad(REG[name])
    out: dict[str, set[str]] = {}
    for i in range(n):
        pieces = cad.parts(p) if hasattr(cad, "parts") else [("", cad.build(p))]
        for sfx, part in pieces:
            stl, _ = export_part(part, f"{name}_{sfx}_{i}", tmp)
            out.setdefault(sfx, set()).add(hashlib.sha256(pathlib.Path(stl).read_bytes()).hexdigest())
    return out


@pytest.mark.parametrize("name", TEMPLATES)
def test_every_template_exports_the_same_bytes_twice(name, tmp_path):
    try:
        load_cad(REG[name])
    except MissingTemplate:
        pytest.skip("no template")
    p = with_defaults(Brick(type=name), REG[name])
    try:
        h = _hashes(name, p, tmp_path, 3)
    except NotImplementedError:
        pytest.skip("template pending")
    assert all(len(v) == 1 for v in h.values()), h


@pytest.mark.parametrize("over", [
    {"joint": "half_round_lock"},
    {"joint": "round", "lock_out": True, "lock_in": False},
    {"joint": "round", "lock_out": False, "lock_in": True},
])
def test_vertebra_lock_is_reproducible(over, tmp_path):
    p = {**with_defaults(Brick(type="vertebra"), REG["vertebra"]), **over}
    assert len(_hashes("vertebra", p, tmp_path, 8)[""]) == 1


@pytest.mark.parametrize("core", ["lamella", "auxetic_rib", "buckling_post"])
def test_pad_core_cells_are_reproducible(core, tmp_path):
    p = {**with_defaults(Brick(type="pad_core"), REG["pad_core"]), "core": core}
    assert len(_hashes("pad_core", p, tmp_path, 8)[""]) == 1


def _compile(fixture: pathlib.Path, root: pathlib.Path) -> dict[str, str]:
    # exit code 1 on brick_geometry messages (the hub's pocket clause); the STLs are written
    cli = pathlib.Path(sys.executable).parent / "biogripper"
    subprocess.run([str(cli), "compile", str(fixture), "--root", str(root)],
                   cwd=ROOT, capture_output=True, check=False)
    files = sorted(root.rglob("*.stl"))
    assert files, f"no STL from {fixture.name}"
    return {str(f.relative_to(root)): hashlib.sha256(f.read_bytes()).hexdigest() for f in files}


@pytest.mark.slow
# the locked vertebrae and the pad_core tips that differed between two runs before the fix
@pytest.mark.parametrize("fixture", ["first_finger_cfd08e0de7ef.json", "core_finger.json"])
def test_fixture_compiles_byte_identical_in_two_processes(fixture, tmp_path):
    fx = ROOT / "tests" / "fixtures" / fixture
    a = _compile(fx, tmp_path / "a")
    b = _compile(fx, tmp_path / "b")
    assert a == b
    ja = json.loads(next((tmp_path / "a").rglob("compile.json")).read_text())
    assert len(a) == len(ja["parts"])
