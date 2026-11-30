"""The validator checks the return strip with the compiler's length, rise and yoke
(`links.antagonist_context`, 2026-10-20): agreement on the fixtures and on a strip that cannot
be built."""

import pathlib

import pytest

from biogripper.compiler.cad import tendon
from biogripper.compiler.cad.assemble import compile_design
from biogripper.grammar.bricks import load_registry
from biogripper.grammar.effective import brick_contexts
from biogripper.grammar.schema import Design
from biogripper.grammar.validate import validate

STRIP_FIXTURES = ["first_finger_cfd08e0de7ef", "vertebral_3finger", "rolling_contact_finger",
                  "microspine_finger", "core_finger", "tread_finger", "blind_long_return_strip"]
KEYS = ("length_mm", "rise_mm", "yoke_in_mm")


@pytest.fixture(scope="module")
def reg():
    return load_registry()


def _design(name: str) -> Design:
    return Design.model_validate_json(pathlib.Path(f"tests/fixtures/{name}.json").read_text())


def _compiled_strip_params(d, reg, tmp_path, monkeypatch) -> dict:
    seen: list[dict] = []
    real = tendon.ReturnStripCAD.build

    def spy(self, p):
        seen.append(dict(p))
        return real(self, p)

    monkeypatch.setattr(tendon.ReturnStripCAD, "build", spy)
    compile_design(d, reg, root=tmp_path, finger=0)
    assert len(seen) == 1
    return seen[0]


@pytest.mark.parametrize("name", STRIP_FIXTURES)
def test_validator_strip_context_equals_compiler(name, reg, tmp_path, monkeypatch):
    d = _design(name)
    f = d.fingers[0]
    assert f.antagonist is not None and f.antagonist.type == "return_strip"
    built = _compiled_strip_params(d, reg, tmp_path, monkeypatch)
    ctx = brick_contexts(d, reg)[id(f.antagonist)]
    for k in KEYS:
        if k in built:
            assert ctx[k] == built[k], (name, k)
    assert ctx["length_mm"] == built["length_mm"]


def test_without_antagonists_no_template_import_needed(reg):
    d = _design("first_finger_cfd08e0de7ef")
    assert id(d.fingers[0].antagonist) not in brick_contexts(d, reg, antagonists=False)


def _tail(msgs: list[str]) -> list[str]:
    return sorted(m.split("brick_geometry: ", 1)[1] for m in msgs if "return_strip:" in m)


def test_unbuildable_strip_same_message_in_validate_and_compile(reg, tmp_path, monkeypatch):
    """A tip whose pin sits 0.5 mm under its dorsal face: the strip's hole would cut into its
    crossbar. Both the validator and the compiler report the template's message."""
    from biogripper.compiler.cad import tips

    real = tips.PadPlainCAD.pin_holes

    def shallow(self, p):
        h = real(self, p)
        return {**h, "pins": [[x, -h["H"] + 0.5] for x, _ in h["pins"]]}

    monkeypatch.setattr(tips.PadPlainCAD, "pin_holes", shallow)
    d = _design("first_finger_cfd08e0de7ef")
    rep = validate(d, reg)
    v = _tail([e for e in rep.errors if e.startswith("finger 0 antagonist:")])
    assert v and "cuts into the crossbar" in v[0] and not rep.ok
    res = compile_design(d, reg, root=tmp_path, finger=0)
    assert _tail(res.geometry) == v


def test_strip_length_in_bed_check(reg):
    """The bed-length check uses the compiled strip length when the validator has it."""
    from biogripper.grammar.validate import bed_length_errors

    d = _design("first_finger_cfd08e0de7ef")
    f = d.fingers[0]
    assert not bed_length_errors(0, f, reg, strip_mm=200.0)
    errs = bed_length_errors(0, f, reg, strip_mm=600.0)
    assert errs and "return strip 600 x 6 mm does not fit" in errs[0]

