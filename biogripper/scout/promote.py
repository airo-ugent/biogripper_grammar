"""Apply the brick-curator's promotion decisions (plan Task 16, Step 9).

The decisions file (`docs/decisions/<date>-promotions-batch-<nn>.md`) carries, besides its
prose, one fenced ```yaml block:

    decisions:
      - card: blk_cat_tongue_papillae
        action: promote            # promote | merge | park | reject
        brick: pad_papillae        # promote: the new brick; merge: the existing brick
        family: tip                # promote only
        params: {pitch_mm: {min: 1.0, max: 4.0, default: 2.0}}
        printability: {min_wall_mm: {tpu95a: 0.8}}
        variant: ""                # merge: which parameter or variant
        reason: "criteria 1, 2, 4, 6 ..."

`apply_decisions` writes every verified card of the batch to `grammar/blocks/<id>.md` with its
new status (`verified` when undecided), updates `index.yaml`, creates a YAML stub with status
`template` for each promoted brick (never overwriting an existing one) and adds the card id to
the `sources` of a merge target. It never changes a card's references.
"""
from __future__ import annotations

import pathlib
import re

import yaml

from .cards import Card, load_cards, upsert_index, write_card_md

STATUS = {"promote": "promoted", "merge": "merged", "park": "parked", "reject": "rejected"}


def parse_decisions(path: pathlib.Path) -> list[dict]:
    text = pathlib.Path(path).read_text()
    for block in re.findall(r"```ya?ml\s*\n(.*?)\n```", text, re.DOTALL):
        data = yaml.safe_load(block)
        if isinstance(data, dict) and "decisions" in data:
            out = data["decisions"] or []
            for d in out:
                if d.get("action") not in STATUS:
                    raise ValueError(f"{d.get('card')}: action must be one of {', '.join(STATUS)}")
                if d.get("action") in ("promote", "merge") and not d.get("brick"):
                    raise ValueError(f"{d.get('card')}: {d['action']} needs `brick`")
            return out
    raise ValueError(f"{path}: no ```yaml block with `decisions:`")


def _stub(d: dict, card: Card) -> dict:
    return {"name": d["brick"], "family": d.get("family", "segment"), "restricted": card.restricted,
            "status": "template", "sources": [card.id], "biology": f"{card.name} ({card.organism})",
            "ports": d.get("ports", {}), "params": d.get("params", {}), "printability": d.get("printability", {}),
            "cad": None, "mjcf": None}


def _add_source(path: pathlib.Path, card_id: str) -> bool:
    """Add `card_id` to the `sources` list, flow style (`sources: [a, b]`) or block style
    (`sources:` followed by `- a` lines, as the stubs are written), keeping the file's comments."""
    text = path.read_text()
    m = re.search(r"^sources:\s*\[([^\]]*)\]", text, re.MULTILINE)
    if m:
        items = [s.strip() for s in m.group(1).split(",") if s.strip()]
        if card_id in items:
            return True
        new = f"sources: [{', '.join(items + [card_id])}]"
        path.write_text(text[: m.start()] + new + text[m.end():])
        return True
    m = re.search(r"^sources:[ \t]*\n((?:[ \t]*- .*\n)*)", text, re.MULTILINE)
    if not m:
        return False
    items = [ln.strip()[2:].strip() for ln in m.group(1).splitlines() if ln.strip()]
    if card_id in items:
        return True
    block = m.group(0) + f"- {card_id}\n"
    path.write_text(text[: m.start()] + block + text[m.end():])
    return True


def apply_decisions(batch_cards: pathlib.Path, decisions: list[dict], repo: pathlib.Path) -> dict:
    cards = {c.id: c for c in load_cards(batch_cards)}
    blocks, bricks = repo / "grammar" / "blocks", repo / "grammar" / "bricks"
    report = {"promoted": [], "merged": [], "parked": [], "rejected": [], "stubs": [], "problems": []}
    decided = {}
    for d in decisions:
        c = cards.get(d["card"])
        if c is None:
            report["problems"].append(f"{d['card']}: not a card of this batch")
            continue
        if c.status not in ("verified", *STATUS.values()):
            report["problems"].append(f"{c.id}: status {c.status}; only verified cards can be decided")
            continue
        decided[c.id] = d
    out = []
    # promotions first, so a merge into a brick this batch creates finds its stub
    order = sorted(cards, key=lambda cid: decided.get(cid, {}).get("action") != "promote")
    for cid in order:
        c = cards[cid]
        if c.status == "scouted":
            continue  # not verified: stays in the batch
        d = decided.get(cid)
        if d:
            c.status = STATUS[d["action"]]
            report[c.status].append(cid)
            if d["action"] == "promote":
                p = bricks / f"{d['brick']}.yaml"
                if p.exists():
                    if not _add_source(p, cid):
                        report["problems"].append(f"{p.name} exists and its sources are not a flow list; add {cid}")
                else:
                    from biogripper.grammar.bricks import BrickSpec

                    try:
                        BrickSpec.model_validate(_stub(d, c))
                    except ValueError as e:
                        report["problems"].append(f"{cid}: stub for {d['brick']} invalid: {str(e)[:200]}")
                        c.status = "verified"
                        report["promoted"].remove(cid)
                        write_card_md(c, blocks)
                        out.append(c)
                        continue
                    p.write_text(f"# Stub from the promotion of {cid} (plan Task 16); the cad-engineer implements it.\n"
                                 + yaml.safe_dump(_stub(d, c), sort_keys=False))
                    report["stubs"].append(p.name)
            elif d["action"] == "merge":
                p = bricks / f"{d['brick']}.yaml"
                if not p.exists():
                    report["problems"].append(f"{cid}: merge target {d['brick']} does not exist")
                elif not _add_source(p, cid):
                    report["problems"].append(f"{p.name}: sources are not a flow list; add {cid} by hand")
        write_card_md(c, blocks)
        (batch_cards / f"{cid}.json").write_text(c.model_dump_json(indent=2) + "\n")
        out.append(c)
    upsert_index(out, blocks)
    return report


def publish_cards(batch_cards: pathlib.Path, repo: pathlib.Path, status: str = "verified") -> list[str]:
    """Write a batch's verified cards to `grammar/blocks/` with `status` and update the index,
    without promotion decisions. For batch 0, whose cards the cycle-1 bricks already cite
    (status `promoted`). A card whose index entry is restricted stays restricted."""
    from .cards import load_index

    blocks = repo / "grammar" / "blocks"
    restricted = {e["id"] for e in load_index(blocks) if e.get("restricted")}
    out = []
    for c in load_cards(batch_cards):
        if c.status == "scouted":
            continue
        c.status = status
        c.restricted = c.restricted or c.id in restricted
        write_card_md(c, blocks)
        (batch_cards / f"{c.id}.json").write_text(c.model_dump_json(indent=2) + "\n")
        out.append(c)
    upsert_index(out, blocks)
    return [c.id for c in out]
