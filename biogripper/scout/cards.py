"""Bio-block cards (level 1 of the library, spec section 4.0) and the blocks index.

A card lives in two forms: JSON in a scouting batch (`experiments/scout/batch-<nn>/cards/<id>.json`)
and markdown with YAML front matter in the library (`grammar/blocks/<id>.md`), indexed in
`grammar/blocks/index.yaml` (`id, name, organism, status, restricted, card`). The worker's
output schema (`biogripper/agents/schemas/scout_worker.json`) is a card without `id`,
`status`, `provenance` and the `resolved` flags, which the package assigns.
"""
from __future__ import annotations

import json
import pathlib
import re
from typing import Literal

import yaml
from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

from .sources import norm_arxiv, norm_doi

CardStatus = Literal["scouted", "verified", "promoted", "merged", "parked", "rejected"]
TAGS = ("grasp", "wrap", "lock", "stiffen", "conform", "scrape", "brush", "wipe", "adhere", "clean",
        "reach", "capture")
ACTUATION = ("tendon", "passive", "host_jaw", "servo", "pneumatic", "vacuum", "hydraulic", "sma", "other")
INDEX_HEADER = (
    "# Bio-block index (level 1). One entry per card: id, name, organism, status, restricted, card.\n"
    "# Written by `biogripper scout promote` (plan Task 16); batch-0 entries may name a card file\n"
    "# that is not written yet, which `biogripper scout verify --blocks` reports.\n")


class Reference(BaseModel):
    model_config = ConfigDict(extra="forbid")
    doi: str | None = None
    arxiv: str | None = None
    title: str
    year: int | None = None
    resolved: bool = False

    @field_validator("doi")
    @classmethod
    def _doi(cls, v):
        return norm_doi(v)

    @field_validator("arxiv")
    @classmethod
    def _arxiv(cls, v):
        return norm_arxiv(v)

    @model_validator(mode="after")
    def _one_id(self):
        if not (self.doi or self.arxiv):
            raise ValueError("a reference needs a DOI or an arXiv id")
        return self

    @property
    def key(self) -> str:
        return self.doi or f"arxiv:{self.arxiv}"


class Card(BaseModel):
    model_config = ConfigDict(extra="forbid")
    id: str
    name: str
    organism: str
    structure: str
    function: str
    mechanism: str
    bio_scale_mm: tuple[float, float]
    print_scale_mm: tuple[float, float]
    fdm_evidence: list[str] = Field(default_factory=list)
    other_print_evidence: list[str] = Field(default_factory=list)
    actuation: list[str] = Field(default_factory=list)
    parameters: list[dict] = Field(default_factory=list)
    references: list[Reference] = Field(default_factory=list)
    tags: list[str] = Field(default_factory=list)
    confidence: float = 0.5
    status: CardStatus = "scouted"
    restricted: bool = False
    notes: str = ""
    provenance: dict = Field(default_factory=dict)

    @field_validator("bio_scale_mm", "print_scale_mm")
    @classmethod
    def _scale(cls, v):
        lo, hi = v
        return (min(lo, hi), max(lo, hi))


def slug(name: str) -> str:
    words = [w for w in re.split(r"[^a-z0-9]+", name.lower()) if w]
    out = ""
    for w in words:
        if out and len(out) + 1 + len(w) > 40:
            break
        out = f"{out}_{w}" if out else w
    return out[:40] or "card"


def norm_name(name: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", name.lower())).strip()


def card_from_worker(item: dict, *, provenance: dict, taken: set[str]) -> Card:
    """A card from one item of the worker's `cards` list; assigns a unique `blk_<slug>` id."""
    base = f"blk_{slug(item.get('name', ''))}"
    cid, k = base, 2
    while cid in taken:
        cid, k = f"{base}_{k}", k + 1
    taken.add(cid)
    data = {k: v for k, v in item.items() if k in Card.model_fields and k not in ("id", "status", "provenance")}
    return Card(id=cid, status="scouted", provenance=provenance, **data)


# --- files --------------------------------------------------------------------------------------

def write_card_json(card: Card, folder: pathlib.Path) -> pathlib.Path:
    folder.mkdir(parents=True, exist_ok=True)
    p = folder / f"{card.id}.json"
    p.write_text(card.model_dump_json(indent=2) + "\n")
    return p


def card_markdown(card: Card) -> str:
    front = card.model_dump(mode="json")
    body = [f"# {card.name}", "", f"Organism: {card.organism}.", "",
            f"Structure. {card.structure}", "", f"Function. {card.function}", "",
            f"Mechanism. {card.mechanism}", "",
            (f"Scale: organism {card.bio_scale_mm[0]:g} to {card.bio_scale_mm[1]:g} mm; "
             f"proposed brick {card.print_scale_mm[0]:g} to {card.print_scale_mm[1]:g} mm."), ""]
    if card.fdm_evidence:
        body += ["FDM evidence:", *[f"- {e}" for e in card.fdm_evidence], ""]
    if card.other_print_evidence:
        body += ["Other print evidence (not FDM):", *[f"- {e}" for e in card.other_print_evidence], ""]
    body += ["References:"]
    for r in card.references:
        rid = f"doi:{r.doi}" if r.doi else f"arXiv:{r.arxiv}"
        body.append(f"- {r.title} ({r.year}), {rid}{'' if r.resolved else ' (unresolved)'}")
    if card.notes:
        body += ["", f"Notes. {card.notes}"]
    return "---\n" + yaml.safe_dump(front, sort_keys=False, allow_unicode=True) + "---\n\n" + "\n".join(body) + "\n"


def write_card_md(card: Card, root: pathlib.Path) -> pathlib.Path:
    root.mkdir(parents=True, exist_ok=True)
    p = root / f"{card.id}.md"
    p.write_text(card_markdown(card))
    return p


def read_card(path: pathlib.Path) -> Card:
    """A card from its JSON file or from the YAML front matter of its markdown file."""
    text = pathlib.Path(path).read_text()
    if pathlib.Path(path).suffix == ".json":
        return Card.model_validate_json(text)
    m = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not m:
        raise ValueError(f"{path}: no YAML front matter")
    return Card.model_validate(yaml.safe_load(m.group(1)))


def load_cards(folder: pathlib.Path) -> list[Card]:
    return [read_card(p) for p in sorted(pathlib.Path(folder).glob("*.json"))]


# --- index --------------------------------------------------------------------------------------

def load_index(root: pathlib.Path) -> list[dict]:
    p = pathlib.Path(root) / "index.yaml"
    return (yaml.safe_load(p.read_text()) or []) if p.exists() else []


def write_index(entries: list[dict], root: pathlib.Path) -> pathlib.Path:
    p = pathlib.Path(root) / "index.yaml"
    p.write_text(INDEX_HEADER + yaml.safe_dump(entries, sort_keys=False, allow_unicode=True))
    return p


def index_entry(card: Card, root: pathlib.Path) -> dict:
    return {"id": card.id, "name": card.name, "organism": card.organism, "status": card.status,
            "restricted": card.restricted, "card": f"{pathlib.Path(root).as_posix().rstrip('/')}/{card.id}.md"}


def upsert_index(cards: list[Card], root: pathlib.Path, rel_root: str = "grammar/blocks") -> list[dict]:
    """Add or update entries by id; existing entries (batch-0 placeholders included) keep their
    place, and a restricted entry never loses its flag."""
    entries = load_index(root)
    pos = {e["id"]: i for i, e in enumerate(entries)}
    for c in cards:
        e = index_entry(c, pathlib.Path(rel_root))
        if c.id in pos:
            old = entries[pos[c.id]]
            e["restricted"] = bool(old.get("restricted")) or e["restricted"]
            entries[pos[c.id]] = {**old, **e}
        else:
            pos[c.id] = len(entries)
            entries.append(e)
    write_index(entries, root)
    return entries


# --- worker schema -------------------------------------------------------------------------------

def worker_schema() -> dict:
    """JSON schema of the worker's output file: `{cards: [card without id, status, provenance]}`."""
    ref = {"type": "object", "additionalProperties": False,
           "properties": {"doi": {"type": ["string", "null"]}, "arxiv": {"type": ["string", "null"]},
                          "title": {"type": "string", "minLength": 3}, "year": {"type": ["integer", "null"]}},
           "required": ["title", "year"],
           "anyOf": [{"properties": {"doi": {"type": "string", "pattern": "^(https?://(dx\\.)?doi\\.org/)?10\\."}},
                      "required": ["doi"]},
                     {"properties": {"arxiv": {"type": "string", "minLength": 5}}, "required": ["arxiv"]}]}
    pair = {"type": "array", "items": {"type": "number", "minimum": 0}, "minItems": 2, "maxItems": 2}
    card = {"type": "object", "additionalProperties": False,
            "properties": {
                "name": {"type": "string", "minLength": 3, "maxLength": 80},
                "organism": {"type": "string"},
                "structure": {"type": "string"},
                "function": {"type": "string"},
                "mechanism": {"type": "string"},
                "bio_scale_mm": pair,
                "print_scale_mm": pair,
                "fdm_evidence": {"type": "array", "items": {"type": "string"}},
                "other_print_evidence": {"type": "array", "items": {"type": "string"}},
                "actuation": {"type": "array", "items": {"enum": list(ACTUATION)}},
                "parameters": {"type": "array", "maxItems": 12, "items": {
                    "type": "object", "required": ["name"],
                    "properties": {"name": {"type": "string"}, "min": {"type": ["number", "null"]},
                                   "max": {"type": ["number", "null"]}, "unit": {"type": ["string", "null"]},
                                   "note": {"type": ["string", "null"]}}}},
                "references": {"type": "array", "minItems": 1, "items": ref},
                "tags": {"type": "array", "items": {"enum": list(TAGS)}},
                "confidence": {"type": "number", "minimum": 0, "maximum": 1},
                "restricted": {"type": "boolean"},
                "notes": {"type": "string"}},
            "required": ["name", "organism", "structure", "function", "mechanism", "bio_scale_mm", "print_scale_mm",
                         "fdm_evidence", "other_print_evidence",
                         "actuation", "parameters", "references", "tags", "confidence", "notes"]}
    return {"$schema": "https://json-schema.org/draft/2020-12/schema", "title": "scout-worker",
            "type": "object", "additionalProperties": False, "required": ["cards"],
            "properties": {"cards": {"type": "array", "maxItems": 8, "items": card},
                           "notes": {"type": "string"}}}


def normalize_worker_output(obj):
    """The worker output boundary, applied before schema validation (decision
    2026-10-21-scout-pipeline-fixes): a card without `restricted` gets false (the Card model's
    default; `scout promote` keeps an index entry's true flag, and a worker's own true stays),
    and card-level keys outside the schema are dropped and named in the card's `notes`. In batch
    4, 9 of the 19 first answers that failed the schema missed `restricted` and 10 carried a stray
    card key (`confidence_note_unused`, `extra_note`, ...). Required content keys
    (`fdm_evidence`, `other_print_evidence`, `references`, ...) get no default."""
    if not isinstance(obj, dict) or not isinstance(obj.get("cards"), list):
        return obj
    allowed = set(worker_schema()["properties"]["cards"]["items"]["properties"])
    cards = []
    for item in obj["cards"]:
        if isinstance(item, dict):
            item = dict(item)
            item.setdefault("restricted", False)
            extra = sorted(k for k in item if k not in allowed)
            if extra:
                for k in extra:
                    item.pop(k)
                note = f"[launcher dropped keys outside the schema: {', '.join(extra)}]"
                item["notes"] = f"{item['notes']} {note}".strip() if isinstance(item.get("notes"), str) else note
        cards.append(item)
    return {**obj, "cards": cards}


def card_folder_for(batch_dir: pathlib.Path) -> pathlib.Path:
    return pathlib.Path(batch_dir) / "cards"


def dump(obj) -> str:
    return json.dumps(obj, indent=2, ensure_ascii=False)
