"""Print log schema for `hardware/prints/<job>.yaml` (plan Task 4b, example in
`hardware/prints/README.md`). A part counts as printed only when a human confirmed it."""

import re
from pathlib import Path
from typing import Literal

import yaml
from pydantic import BaseModel, ConfigDict, model_validator

APPROVERS = {"raman", "francis", "elias"}   # ops spec: print approval and confirmation
_LAYER = re.compile(r"layer-(\d+)")


def snapshot_roles(paths: list[str]) -> set[str]:
    """Which of the three required shots a snapshot list holds, read from the file names the
    bambu workflow writes: `plate-clear`, `layer-<n>` with n >= 3, and `final`
    (docs/decisions/2026-11-04-print-log-snapshot-roles.md)."""
    roles = set()
    for p in paths:
        name = Path(p).stem
        if "plate-clear" in name:
            roles.add("plate_clear")
        m = _LAYER.search(name)
        if m and int(m.group(1)) >= 3:
            roles.add("layer_3")
        if name.startswith("final"):
            roles.add("final")
    return roles


REQUIRED_ROLES = {"plate_clear", "layer_3", "final"}


class Inspection(BaseModel):
    model_config = ConfigDict(extra="forbid")
    feature: str; nominal_mm: float; measured_mm: float; tool: str = "callipers"


class PrintLog(BaseModel):
    model_config = ConfigDict(extra="forbid")
    job: str; design_id: str; parts: list[str] = []
    print_class: Literal["calibration", "finger_proof", "first_print", "trial"]
    printer: Literal["h2d"]; file: str; material: str = ""; nozzle: Literal["left", "right"] = "right"
    approved_by: str; approved_at: str = ""
    snapshots: list[str] = []              # plate clear, layer >= 3, final
    status: Literal["approved", "printing", "paused", "failed", "finished", "confirmed_ok", "rejected"] = "approved"
    confirmed_by: str | None = None; removed: bool = False
    inspection: list[Inspection] = []; defects: list[str] = []; notes: str = ""

    @model_validator(mode="after")
    def _human(self):
        if self.status in ("confirmed_ok", "rejected"):
            if not self.confirmed_by:
                raise ValueError("confirmed_by: a human must confirm the print in #request")
            if self.confirmed_by.split()[0].lower() not in APPROVERS:
                raise ValueError(f"confirmed_by: {self.confirmed_by!r} is not one of the approvers {sorted(APPROVERS)}")
        if self.status in ("finished", "confirmed_ok", "rejected"):
            missing = REQUIRED_ROLES - snapshot_roles(self.snapshots)
            if missing:
                raise ValueError(f"snapshots: missing {sorted(missing)} (plate-clear, layer-<n> with n >= 3, final)")
        if self.print_class == "trial" and self.status != "approved" and not self.design_id:
            raise ValueError("trial prints need a design_id")
        return self


    def pending(self) -> list[str]:
        """What a confirmed log still lacks: a calliper inspection and the design_id (the three
        snapshots are enforced by the validator since 2026-11-04); reported by `biogripper ops print-log check`,
        not an error, since the inspection is written after the human's print OK (reviewer,
        docs/research/2026-10-19-g0-prereview.md)."""
        out = []
        if self.status == "confirmed_ok":
            if not self.inspection:
                out.append("inspection: no calliper measurement yet")
            if not self.design_id:
                out.append("design_id missing")
        return out


def load_print_log(path: str | Path) -> PrintLog:
    """Read and validate one print log; raises ValueError (pydantic ValidationError) on a bad
    log and TypeError when the file is not a YAML mapping."""
    data = yaml.safe_load(Path(path).read_text())
    if not isinstance(data, dict):
        raise TypeError(f"{path}: expected a YAML mapping")
    return PrintLog.model_validate(data)
