import stat

import pytest
import yaml


def pytest_configure(config):
    config.addinivalue_line("markers", "slow: runs the real slicer (minutes)")


FAKE_SH = """#!/usr/bin/env bash
set -e
out="$2"
[ "${FILAMENT}" = "Bad filament" ] && { echo "slice: failed code -68" >&2; exit 1; }
python3 -I - "$out" "$FILAMENT" "$EXTRUDER" "${PROCESS:-}" <<'PY'
import sys, zipfile
xml = ('<config><plate><metadata key="prediction" value="600"/><metadata key="weight" value="1.50"/>'
       '<metadata key="support_used" value="false"/>'
       '<filament id="1" used_g="1.50" used_for_object="true" used_for_support="false"/></plate></config>')
with zipfile.ZipFile(sys.argv[1], "w") as z:
    z.writestr("Metadata/slice_info.config", xml)
    z.writestr("Metadata/env.txt", "|".join(sys.argv[2:5]))
PY
"""


@pytest.fixture
def fake_slicer(tmp_path, monkeypatch):
    sh = tmp_path / "tools" / "slice.sh"
    sh.parent.mkdir()
    sh.write_text(FAKE_SH)
    sh.chmod(sh.stat().st_mode | stat.S_IEXEC)
    studio = tmp_path / "studio" / "AppRun"
    studio.parent.mkdir()
    studio.write_text("#!/bin/sh\n")
    studio.chmod(0o755)
    monkeypatch.setenv("BIOGRIPPER_SLICE_SH", str(sh))
    monkeypatch.setenv("BAMBU_STUDIO", str(studio))
    mats = tmp_path / "materials.yaml"
    mats.write_text(yaml.safe_dump({
        "machine": {"PRINTER": "Bambu Lab H2D 0.4 nozzle"},
        "pla": {"PRINTER": "Bambu Lab H2D 0.4 nozzle", "FILAMENT": "Generic PLA @BBL H2D", "EXTRUDER": 2},
        "tpu95a": {"PRINTER": "Bambu Lab H2D 0.4 nozzle", "FILAMENT": "Bad filament", "EXTRUDER": 1},
    }))
    return tmp_path, mats
