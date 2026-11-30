"""Design schema: a gripper design as a typed tree of bricks (spec section 4).

A design is rooted at a mount, optionally carries a wrist (any brick of family `wrist` in
the registry: tendon `wrist`, servo `dxl_wrist`, passive `wrist_cross_flexure`, ...) and a hub, and has one or more fingers. A finger is a root, a taper rule, a
chain of segments (any segment family, including the servo segment `dxl_joint`), locks
placed after given segments, a tip, tendons and an optional antagonist.

`Design.design_id` is a 12-hex-char hash of the canonical JSON of everything except the
provenance, so the same design proposed twice gets the same id.
"""

from __future__ import annotations

import hashlib
import json
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

Scalar = float | int | str | bool


class Brick(BaseModel):
    model_config = ConfigDict(extra="forbid")
    type: str
    params: dict[str, Scalar] = Field(default_factory=dict)


class Lock(Brick):
    after: int = Field(ge=0, description="index of the segment this lock follows")


class Tendon(BaseModel):
    model_config = ConfigDict(extra="forbid")
    actuator: Brick = Field(description='type "spool" or "host_jaw"')
    anchor_segment: int = Field(ge=0)
    route: Brick = Field(description='type "route"')


class Finger(BaseModel):
    model_config = ConfigDict(extra="forbid")
    root: Brick
    taper: Brick = Field(description='type "taper": kind sequence|log_spiral, ratio')
    segments: list[Brick] = Field(
        min_length=1,
        description="segment bricks; a dxl_joint segment carries its servo and needs no tendon",
    )
    locks: list[Lock] = Field(default_factory=list)
    tip: Brick
    tendons: list[Tendon] = Field(default_factory=list)
    antagonist: Brick | None = None


class Provenance(BaseModel):
    model_config = ConfigDict(extra="forbid")
    agent: Literal["team", "blind", "map_elites", "workers", "library", "human"]
    worker: str | None = Field(default=None, description="worker id for team and workers")
    round: int = Field(default=0, ge=0)
    parent: str | None = Field(default=None, description="design_id of the parent")


class Design(BaseModel):
    model_config = ConfigDict(extra="forbid")
    grammar_version: str = "0.1"
    mount: Brick
    hub: Brick | None = None
    wrist: Brick | None = Field(default=None, description="a brick of family wrist")
    fingers: list[Finger] = Field(min_length=1)
    provenance: Provenance

    @property
    def design_id(self) -> str:
        body = self.model_dump(mode="json", exclude={"provenance"})
        canon = json.dumps(body, sort_keys=True, separators=(",", ":"))
        return hashlib.sha1(canon.encode()).hexdigest()[:12]


def export_schema(path: str = "grammar/schema.json") -> None:
    with open(path, "w") as f:
        json.dump(Design.model_json_schema(), f, indent=2, sort_keys=True)
        f.write("\n")
