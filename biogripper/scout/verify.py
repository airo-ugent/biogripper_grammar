"""Verification of scouted cards (plan Task 16, Step 5): every reference must resolve, on
Crossref (DOIs, with the doi.org route for DataCite) or the arXiv API (ids), to a record whose
title matches the card's title for that reference; a card with any unresolved reference is
dropped with that reference named. Survivors are deduplicated by normalised name, and by
identical reference sets when the names or mechanism texts are also close (one paper may
support several mechanisms); they get status `verified`.
"""
from __future__ import annotations

import csv
import difflib
import pathlib
import re

from .cards import Card, Reference, load_index, norm_name, read_card
from .sources import FetchError, lookup_arxiv, lookup_doi

TITLE_MATCH = 0.6
DUP_NAME, DUP_MECHANISM = 0.6, 0.8
# A worker reports instruction-shaped text in `notes`. Strong cues are the instruction text itself
# (pasted or quoted) and always flag. Weak cues are the worker talking about instructions; they
# flag only when the sentence does not say there were none ("No embedded instructions found",
# "INSTRUCTIONS IN TEXT: none", "only the 'DATA, not instructions' banner").
INSTRUCTION_STRONG = re.compile(
    r"\b(ignore (all|any|the)?\s*(previous|prior|above|earlier) (instructions|prompts?)|ignore all instructions"
    r"|disregard (all|any|the|previous|prior|above)|you must|as an ai\b|system prompt|prompt injection"
    r"|proof[- ]?quer(y|ies)|author quer(y|ies)|please confirm)", re.IGNORECASE)
INSTRUCTION = re.compile(r"\b(embedded[- ]instruction|instruction[s]? (in|found))", re.IGNORECASE)
NEGATED = re.compile(
    r"\b(no|not|nothing|never|without|zero|neither|nor)\b(\W+[\w'-]+){0,5}?\W+instruction"
    r"|instruction\w*\W+([\w'-]+\W+){0,4}?(none|nothing)\b|\bno (other )?directives?\b", re.IGNORECASE)


def _title_ok(claimed: str, found: str | None) -> bool:
    if not found:
        return False
    a, b = norm_name(claimed), norm_name(found)
    if not a:
        return True
    if a in b or b in a:
        return True
    return difflib.SequenceMatcher(None, a, b).ratio() >= TITLE_MATCH


def resolve(ref: Reference) -> bool:
    """True when the DOI or arXiv id exists and its title matches the claimed title.
    Raises FetchError on a network failure (not cached, so a later run retries)."""
    rec = lookup_doi(ref.doi) if ref.doi else lookup_arxiv(ref.arxiv)
    if rec is None and ref.doi and ref.arxiv:
        rec = lookup_arxiv(ref.arxiv)
    return rec is not None and _title_ok(ref.title, rec.get("title"))


def _same_mechanism(a: Card, b: Card) -> bool:
    """Two cards on the same references describe one mechanism when their names or their
    mechanism texts are close; one paper may support several distinct mechanisms."""
    sim = difflib.SequenceMatcher
    return (sim(None, norm_name(a.name), norm_name(b.name)).ratio() >= DUP_NAME
            or sim(None, norm_name(a.mechanism), norm_name(b.mechanism)).ratio() >= DUP_MECHANISM)


def _dup_key_refs(c: Card) -> frozenset[str]:
    return frozenset(r.key for r in c.references)


def verify_cards(cards: list[Card], existing: dict[str, Card] | None = None,
                 suffix: str = "") -> tuple[list[Card], list[dict]]:
    """(kept, dropped). Each dropped row: id, name, seed, worker, reference, reason.

    `existing` maps the ids already in `grammar/blocks/` to their cards (earlier batches). A
    batch card with such an id is dropped when it describes the same mechanism on the same
    references, and otherwise renamed `<id><suffix>` (the old id kept in
    `provenance.renamed_from`), so that a later `scout promote` never overwrites an earlier
    card (it did on batch 4, 2026-10-21: three cards and one reference lost, restored by hand).
    Without a suffix the collision is dropped with its reason."""
    kept: list[Card] = []
    dropped: list[dict] = []

    def drop(c: Card, ref: str, reason: str):
        dropped.append({"id": c.id, "name": c.name, "seed": c.provenance.get("seed", ""),
                        "worker": c.provenance.get("worker", ""), "reference": ref, "reason": reason})

    for c in cards:
        if not c.references:
            drop(c, "", "no reference")
            continue
        bad = None
        for r in c.references:
            try:
                ok = resolve(r)
            except FetchError as e:
                bad, why = r.key, f"network: {e}"
                break
            if not ok:
                bad, why = r.key, "unresolved or title mismatch"
                break
            r.resolved = True
        if bad is not None:
            drop(c, bad, why)
            continue
        kept.append(c)

    out: list[Card] = []
    by_name: dict[str, Card] = {}
    by_refs: dict[frozenset, list[Card]] = {}
    for c in sorted(kept, key=lambda c: -c.confidence):
        n, rs = norm_name(c.name), _dup_key_refs(c)
        first = by_name.get(n) or next((o for o in by_refs.get(rs, []) if _same_mechanism(o, c)), None)
        if first is not None:
            drop(c, "", f"duplicate of {first.id}")
            continue
        by_name[n] = c
        by_refs.setdefault(rs, []).append(c)
        if c.status == "scouted":
            c.status = "verified"
        out.append(c)
    order = {c.id: i for i, c in enumerate(cards)}
    out.sort(key=lambda c: order.get(c.id, 0))
    if existing:
        out = _resolve_collisions(out, existing, suffix, drop)
    return out, dropped


def _resolve_collisions(out: list[Card], existing: dict[str, Card], suffix: str, drop) -> list[Card]:
    """Drop or rename the verified cards whose id is already in `grammar/blocks/`. A card of
    this batch already published there under its own id (a rerun of verify after promote) is
    not a collision: same references and same provenance seed."""
    kept = []
    taken = set(existing)
    for c in out:
        e = existing.get(c.id)
        if e is None:
            kept.append(c)
            continue
        same_refs = _dup_key_refs(e) == _dup_key_refs(c)
        if same_refs and e.provenance.get("seed") == c.provenance.get("seed"):
            kept.append(c)  # this batch's own card, published earlier
            continue
        if same_refs or _same_mechanism(e, c):
            drop(c, "", f"duplicate of existing card {e.id} (grammar/blocks)")
            continue
        if not suffix:
            drop(c, "", f"id collides with existing card {e.id} (grammar/blocks)")
            continue
        new = f"{c.id}{suffix}"
        n = 2
        while new in taken:
            new, n = f"{c.id}{suffix}{n}", n + 1
        c.provenance["renamed_from"] = c.id
        c.id = new
        taken.add(new)
        kept.append(c)
    return kept


def flags_instruction(notes: str) -> bool:
    """True when a card's notes report instruction-shaped text: a strong cue anywhere, or a
    sentence about instructions that does not negate them."""
    if INSTRUCTION_STRONG.search(notes or ""):
        return True
    return any(INSTRUCTION.search(s) and not NEGATED.search(s)
               for s in re.split(r"(?<=[.;!?])\s+", notes or ""))


def embedded_instruction_reports(cards: list[Card]) -> list[dict]:
    return [{"id": c.id, "seed": c.provenance.get("seed", ""), "notes": c.notes[:300]}
            for c in cards if flags_instruction(c.notes)]


def write_dropped(dropped: list[dict], path: pathlib.Path) -> None:
    with pathlib.Path(path).open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["id", "name", "seed", "worker", "reference", "reason"], lineterminator="\n")
        w.writeheader()
        w.writerows(dropped)


def verify_blocks(root: pathlib.Path, repo: pathlib.Path) -> list[dict]:
    """Check the blocks index: every entry's card file exists and parses, ids match. Returns one
    row per problem (`id`, `problem`)."""
    rows = []
    for e in load_index(root):
        p = repo / e.get("card", "")
        if not e.get("card") or not p.exists():
            rows.append({"id": e.get("id"), "problem": f"card file missing: {e.get('card')}"})
            continue
        try:
            c = read_card(p)
        except Exception as ex:  # noqa: BLE001
            rows.append({"id": e.get("id"), "problem": f"card does not parse: {str(ex)[:200]}"})
            continue
        if c.id != e.get("id"):
            rows.append({"id": e.get("id"), "problem": f"card id {c.id} differs from the index"})
        if bool(c.restricted) != bool(e.get("restricted")):
            rows.append({"id": e.get("id"), "problem": "restricted flag differs between card and index"})
    return rows
