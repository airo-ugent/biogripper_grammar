"""Generate the brick catalogue of the kit documentation (plan Task 28, steps 1 and 2).

Usage:
    uv run python scripts/make_catalogue.py                      # writes into the repo
    uv run python scripts/make_catalogue.py --out <dir>          # writes <dir>/catalogue/*.md and <dir>/blocks.md
    uv run python scripts/make_catalogue.py --qwen               # also the optional catalogue-tables Qwen job

Writes `docs/kit/catalogue/<brick>.md` for every brick of `grammar/bricks/`,
`docs/kit/catalogue/README.md` (the index) and `docs/kit/blocks.md` (every level-1 card by
status). The section order of a brick page is that of `docs/kit/catalogue/_template.md`.

Inputs, all committed files (nothing under `state/`, `build/` or `scratchpad/` is read, so the
output is the same in every checkout): the brick YAMLs, `grammar/blocks/index.yaml` and the
cards' front matter, the promotion decisions' YAML blocks (`docs/decisions/*promotions*.md`),
`hardware/calibration/params.yaml`, `coupons.yaml`, `coupon-plates/manifest.yaml` and the plate
estimates in `coupon-plates/approval-requests*.md`, `hardware/print-profiles/materials.yaml`,
`hardware/servos.yaml`, `hardware/interfaces/*.md`, `hardware/prints/*.yaml`,
`experiments/bricks/bench.yaml` and the per-brick archives (`elites.yaml`, `evals.csv`,
`heatmap.png`), the design JSONs under `tests/fixtures/`, `tests/sim/data/` and
`experiments/bricks/_candidates/`, and the decision file names and first headings.

The output is deterministic: sorted inputs, no timestamps. `tests/kit/test_kit_catalogue.py`
regenerates into a temporary folder and compares byte for byte.

Restricted bricks (`restricted: true`): the page names the brick, its family, status and
parameter names only. Restricted cards (`restricted: true` in the index) appear by id only.

Prose comes from the hand-written `docs/kit/prose/<brick>.md` (optional; level-2 sections
Purpose, Biological source notes, Assembly notes, Known failure modes, Worked example notes),
inserted under the matching place of the generated page; a missing section reads "to be written
(writer pass at G1)". Restricted bricks ignore prose files.
The `catalogue-tables` Qwen job (`biogripper/agents/jobs.py`) is optional behind `--qwen`; it
writes its tables to `state/catalogue-qwen/<brick>.json` for comparison and never changes the
committed pages.
"""

from __future__ import annotations

import argparse
import collections
import csv
import glob
import json
import pathlib
import re

import yaml

try:
    _Loader = yaml.CSafeLoader
except AttributeError:  # pragma: no cover
    _Loader = yaml.SafeLoader

ROOT = pathlib.Path(__file__).resolve().parents[1]
KIT = "docs/kit"
CAT = "docs/kit/catalogue"
NOR = "not on record"
WRITER = "to be written (writer pass at G1)"
TEMPLATE = "docs/kit/catalogue/_template.md"
PROSE = "docs/kit/prose"   # hand-written prose per brick, optional; read, never written
PROSE_SECTIONS = ("Purpose", "Biological source notes", "Assembly notes", "Known failure modes",
                  "Worked example notes")
BATCH0 ="docs/decisions/2026-10-14-scout-batch-0.md"   # the curator-written batch-0 promotions (prose, no YAML block)

SECTIONS = ["Purpose", "Biological source", "Parameters", "Printing", "Assembly", "Calibration",
            "Elite archive", "Worked example", "Known failure modes", "Decision entries"]

UNITS = [("_mm2", "mm^2"), ("_mm", "mm"), ("_deg", "deg"), ("_pct", "%"), ("_mpa", "MPa"),
         ("_n", "N"), ("_g", "g"), ("_s", "s"), ("_frac", "fraction"), ("_ratio", "ratio")]

PORTS = {
    "pin2": "2 mm pin",
    "m3insert": "M3 bolt into an M3 heat-set insert",
    "tendon": "tendon (nylon 0.7 mm or TPU strip, `route`)",
    "passthrough": "tendon passes through the part's channel",
    "dxl3": "Dynamixel 3-pin TTL cable",
    "taxel": "taxel cable (Hall taxel, Halberd header)",
    "iso50": "ISO 9409-1-50 robot flange",
    "rm49": "rm49 flange",
    "rq85pad": "Robotiq 2F-85 finger pad seat",
    "dg2f_tip": "TESOLLO DG-2F fingertip seat",
}

FAIL_WORDS = re.compile(
    r"\b(fail\w*|unbuildable|crack\w*|warp\w*|broke|broken|invalid|too thin|stall(?:s|ed|ing)?(?!\s+torque)|sags?|"
    r"torn|delaminat\w*|does not snap|cannot build)\b", re.IGNORECASE)


# ---------------------------------------------------------------------------- helpers

def rd(rel: str) -> str:
    return (ROOT / rel).read_text()


def yload(rel: str):
    return yaml.load(rd(rel), Loader=_Loader)


def exists(rel: str) -> bool:
    return (ROOT / rel).exists()


def fmt(v) -> str:
    if v is None:
        return "-"
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, int):
        return str(v)
    if isinstance(v, float):
        if v == int(v) and abs(v) < 1e6:
            return f"{v:.1f}"
        return f"{v:.6g}"
    if isinstance(v, (list, tuple)):
        return ", ".join(fmt(x) for x in v)
    return str(v)


def cell(v) -> str:
    """A markdown table cell: pipes escaped, newlines folded."""
    return " ".join(str(v).split()).replace("|", "\\|")


def table(head: list[str], rows: list[list]) -> list[str]:
    out = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    out += ["| " + " | ".join(cell(c) for c in r) + " |" for r in rows]
    return out


def unit(name: str) -> str:
    for suf, u in UNITS:
        if name.endswith(suf):
            return u
    return "-"


def link(rel: str, text: str | None = None) -> str:
    """Link from a page in docs/kit/catalogue/ to a repo path."""
    return f"[{text or rel}](../../../{rel})"


def link_kit(rel: str, text: str | None = None) -> str:
    """Link from docs/kit/blocks.md to a repo path."""
    return f"[{text or rel}](../../{rel})"


def para(text: str) -> str:
    return " ".join(str(text).split())


# ---------------------------------------------------------------------------- data

class Data:
    def __init__(self):
        self.bricks = self._bricks()
        self.names = sorted(self.bricks)
        self._name_re = re.compile(
            r"(?<![a-z0-9])(" + "|".join(re.escape(n) for n in sorted(self.names, key=len, reverse=True))
            + r")(?![a-z0-9])")
        self.index = yload("grammar/blocks/index.yaml")
        self.cards = self._cards()
        self.decisions_by_card, self.promo_files = self._promotions()
        self.params = yload("hardware/calibration/params.yaml")
        self.coupons = yload("hardware/calibration/coupons.yaml")
        self.manifest = yload("hardware/calibration/coupon-plates/manifest.yaml")
        self.plates = self._plates()
        self.materials = yload("hardware/print-profiles/materials.yaml")
        self.servos = yload("hardware/servos.yaml").get("servos", {})
        self.bench = yload("experiments/bricks/bench.yaml")
        self.prints = [yload(str(p.relative_to(ROOT))) | {"_file": str(p.relative_to(ROOT))}
                       for p in sorted((ROOT / "hardware/prints").glob("*.yaml"))]
        self.designs = self._designs()
        self.decisions = self._decision_files()

    # bricks: the parsed YAML plus the raw text (inline comments, cited decision files)
    def _bricks(self) -> dict:
        out = {}
        for p in sorted((ROOT / "grammar/bricks").glob("*.yaml")):
            text = p.read_text()
            d = yaml.load(text, Loader=_Loader)
            d["_file"] = str(p.relative_to(ROOT))
            d["_text"] = text
            out[d["name"]] = d
        return out

    def _cards(self) -> dict:
        out = {}
        for e in self.index:
            rel = e.get("card") or f"grammar/blocks/{e['id']}.md"
            fm = {}
            if exists(rel):
                parts = rd(rel).split("---", 2)
                if len(parts) == 3:
                    fm = yaml.load(parts[1], Loader=_Loader) or {}
            out[e["id"]] = {"index": e, "fm": fm, "file": rel if exists(rel) else None}
        return out

    def _promotions(self):
        by_card: dict[str, dict] = {}
        files = []
        for p in sorted((ROOT / "docs/decisions").glob("*promotions*.md")):
            rel = str(p.relative_to(ROOT))
            files.append(rel)
            for m in re.finditer(r"```yaml\n(.*?)```", p.read_text(), re.DOTALL):
                d = yaml.load(m.group(1), Loader=_Loader)
                if not isinstance(d, dict):
                    continue
                for x in d.get("decisions") or []:
                    if isinstance(x, dict) and x.get("card"):
                        by_card[x["card"]] = x | {"_file": rel}   # the latest file wins
        return by_card, files

    def _plates(self) -> list[dict]:
        """Plate estimates from the coupon approval texts: tranche, file, grams, support g, coupon ids."""
        out = []
        for rel in ("hardware/calibration/coupon-plates/approval-requests.md",
                    "hardware/calibration/coupon-plates/approval-requests-later.md"):
            if not exists(rel):
                continue
            for block in re.findall(r"```\n(Request:.*?)```", rd(rel), re.DOTALL):
                f = re.search(r"^File: (\S+), coupon ids (.*?), parts \d+:", block, re.MULTILINE)
                e = re.search(r"^Estimate: ([\d:]+), ([\d.]+) g, supports \w+(?: \(support ([\d.]+) g)?",
                              block, re.MULTILINE)
                if not f or not e:
                    continue
                ids = [re.sub(r" \(design_id \w+\)", "", s).strip() for s in f.group(2).split(", ")]
                out.append({"file": f.group(1), "ids": ids, "time": e.group(1), "grams": float(e.group(2)),
                            "support": float(e.group(3)) if e.group(3) else None, "src": rel})
        return out

    def _designs(self) -> list[dict]:
        out = []
        pats = ["tests/fixtures/*.json", "tests/sim/data/*.json", "experiments/bricks/_candidates/**/*.json"]
        for pat in pats:
            for p in sorted(glob.glob(str(ROOT / pat), recursive=True)):
                try:
                    d = json.loads(pathlib.Path(p).read_text())
                except (ValueError, OSError):
                    continue
                if not isinstance(d, dict) or "fingers" not in d:
                    continue
                types: set[str] = set()
                _walk_types(d, types)
                out.append({"file": str(pathlib.Path(p).relative_to(ROOT)), "types": types,
                            "design_id": d.get("design_id")})
        return out

    def _decision_files(self) -> list[dict]:
        out = []
        for p in sorted((ROOT / "docs/decisions").glob("*.md")):
            text = p.read_text()
            head = text.splitlines()[0] if text else ""
            out.append({"file": str(p.relative_to(ROOT)), "name": p.name, "head": head, "text": text})
        return out

    # matching brick names in free text: longest name first, `_` and `-` as one
    def names_in(self, text: str) -> set[str]:
        norm = text.lower().replace("-", "_")
        return {m.group(1) for m in self._name_re.finditer(norm)}

    def decisions_for(self, name: str) -> list[tuple[str, str]]:
        """(decision file, why linked) for one brick, sorted by file name."""
        why: dict[str, list[str]] = collections.defaultdict(list)
        for d in self.decisions:
            if "promotions" in d["name"]:
                continue
            ticks = {t for t in re.findall(r"`([a-z0-9_]+)`", d["head"]) if t in self.bricks}
            named = ticks if ticks else self.names_in(d["name"][11:-3] + " " + d["head"])
            if name in named:
                why[d["file"]].append("named in the file name or heading")
        b = self.bricks[name]
        for m in re.findall(r"(\d{4}-\d{2}-\d{2}-[A-Za-z0-9_.-]+?\.md)", b["_text"]):
            rel = f"docs/decisions/{m}"
            if exists(rel):
                why[rel].append("cited in the brick YAML")
        cy = self.coupons.get(name) or (self.coupons.get("coupons") or {}).get(name) or {}
        if isinstance(cy, dict) and cy.get("decision") and exists(cy["decision"]):
            why[cy["decision"]].append("coupon decision (coupons.yaml)")
        for card, x in self.decisions_by_card.items():
            if x.get("action") == "promote" and name in (x.get("brick"), x.get("name")):
                why[x["_file"]].append(f"promotion of {card}")
        for cid in b.get("sources") or []:
            c = self.cards.get(cid)
            if c and exists(BATCH0) and c["index"].get("status") == "promoted" \
                    and str((c["fm"].get("provenance") or {}).get("batch")) == "0":
                why[BATCH0].append(f"batch-0 card {cid}")
        merges = collections.Counter(x["_file"] for x in self.decisions_by_card.values()
                                     if x.get("action") == "merge" and x.get("brick") == name)
        for f, n in merges.items():
            why[f].append(f"merges {n} card{'s' if n != 1 else ''} into the brick")
        out = []
        for f in sorted(why):
            reasons = list(dict.fromkeys(why[f]))
            out.append((f, "; ".join(reasons)))
        return out

    def archive(self, name: str) -> dict | None:
        rel = f"experiments/bricks/{name}/elites.yaml"
        if not exists(rel):
            return None
        d = yload(rel)
        d["_dir"] = f"experiments/bricks/{name}"
        return d

    def candidate_archives(self, name: str) -> list[str]:
        out = []
        for p in sorted((ROOT / "experiments/bricks/_candidates").glob("**/elites.yaml")):
            rel = str(p.parent.relative_to(ROOT))
            parts = rel.split("/")
            if parts[-1] == name or parts[-1].startswith(name + "-"):
                out.append(rel)
        return out

    def bench_group(self, name: str) -> str | None:
        for g, v in (self.bench.get("groups") or {}).items():
            if name in (v.get("families") or []):
                return g
        return None


def _walk_types(o, s: set):
    if isinstance(o, dict):
        if isinstance(o.get("type"), str):
            s.add(o["type"])
        for v in o.values():
            _walk_types(v, s)
    elif isinstance(o, list):
        for v in o:
            _walk_types(v, s)


def design_id_of(d: dict) -> str | None:
    """design_id of a design JSON: its field, else a 12-hex suffix of the file name."""
    if d.get("design_id"):
        return d["design_id"]
    m = re.search(r"_([0-9a-f]{12})\.json$", d["file"])
    return m.group(1) if m else None


def param_comments(text: str) -> dict[str, str]:
    """Inline comments of the `params:` block of a brick YAML."""
    out, inside = {}, False
    for line in text.splitlines():
        if re.match(r"^params:\s*(#.*)?$", line):
            inside = True
            continue
        if inside and re.match(r"^\S", line):
            break
        m = re.match(r"^\s+([A-Za-z0-9_]+):\s*\{.*\}\s*#\s*(.+)$", line) if inside else None
        if m:
            out[m.group(1)] = m.group(2).strip()
    return out


def materials_of(b: dict) -> list[str]:
    p = (b.get("params") or {}).get("material") or {}
    if p.get("enum"):
        return [str(x) for x in p["enum"]]
    pr = b.get("printability") or {}
    if isinstance(pr.get("min_wall_mm"), dict):
        return sorted(pr["min_wall_mm"])
    return []


def flat(d, prefix="") -> list[tuple[str, object]]:
    out = []
    if isinstance(d, dict):
        for k, v in d.items():
            out += flat(v, f"{prefix}.{k}" if prefix else str(k))
    else:
        out.append((prefix, d))
    return out


def calib_rows(params: dict, name: str, mats: list[str], servos: list[str]) -> list[list]:
    rows = []

    def walk(o, path):
        if isinstance(o, dict) and "value" in o and "source" in o:
            segs = path
            hit = any(s == name or (s.startswith(name + "_") and s.endswith(("_law", "_multiplier")))
                      for s in segs)
            if segs and segs[0] == "servos" and len(segs) > 1 and segs[1] in servos:
                hit = True
            if segs and segs[0] in ("materials", "segment_friction", "material_density_kg_m3") \
                    and len(segs) > 1 and segs[1] in mats:
                hit = True
            if hit:
                rows.append([f"`{'.'.join(segs)}`", fmt(o["value"]), o["source"]])
            return
        if isinstance(o, dict):
            for k, v in o.items():
                walk(v, path + [str(k)])

    walk({k: v for k, v in params.items() if k != "source"}, [])
    return rows


# ---------------------------------------------------------------------------- brick pages

def page_restricted(D: Data, name: str) -> str:
    b = D.bricks[name]
    L = [f"# `{name}`", "",
         "Generated by `scripts/make_catalogue.py` from the committed sources; do not edit by hand.", "",
         f"Family `{b['family']}`, status `{b['status']}`, restricted.", "",
         ("This brick is `restricted: true`. The catalogue names the brick, its family, "
         "status and parameter names only: no ranges, defaults, geometry numbers, calibration values, "
         "archive results or card text. Compiler output and archives stay under "
         "`assets/restricted/out/`."), ""]
    for s in SECTIONS:
        L += [f"## {s}", ""]
        if s == "Parameters":
            L += [", ".join(f"`{p}`" for p in (b.get("params") or {})) or NOR, ""]
        elif s == "Decision entries":
            rows = [[link(f, pathlib.Path(f).name), why] for f, why in D.decisions_for(name)]
            L += (table(["Entry", "Why linked"], rows) if rows else ["Not on record."]) + [""]
        else:
            L += ["Withheld (restricted brick).", ""]
    return "\n".join(L).rstrip() + "\n"


def load_prose(name: str) -> dict[str, str]:
    """The hand-written prose of one brick, `docs/kit/prose/<brick>.md`: {section: markdown}.
    Level-2 headings must be names of PROSE_SECTIONS; anything above the first heading is ignored."""
    rel = f"{PROSE}/{name}.md"
    if not exists(rel):
        return {}
    out: dict[str, list[str]] = {}
    cur = None
    for line in rd(rel).splitlines():
        if line.startswith("## "):
            cur = line[3:].strip()
            if cur not in PROSE_SECTIONS:
                raise ValueError(f"{rel}: unknown section {cur!r}; allowed: {', '.join(PROSE_SECTIONS)}")
            out[cur] = []
        elif cur is not None:
            out[cur].append(line)
    return {k: "\n".join(v).strip() for k, v in out.items() if "\n".join(v).strip()}


def prose_block(prose: dict, name: str, section: str, label: str) -> list[str]:
    """The prose of `section` under `label`, or the writer-pass placeholder."""
    if section in prose:
        return [f"{label} (hand-written, [`{PROSE}/{name}.md`](../prose/{name}.md)):", "", prose[section], ""]
    return [f"{label}: {WRITER}.", ""]


def page(D: Data, name: str) -> str:
    b = D.bricks[name]
    if b.get("restricted"):
        return page_restricted(D, name)   # prose files are ignored for restricted bricks
    prose = load_prose(name)
    params = b.get("params") or {}
    mats = materials_of(b)
    servo_models = [str(x) for x in ((params.get("servo") or {}).get("enum") or [])]
    L = [f"# `{name}`", "",
         ("Generated by `scripts/make_catalogue.py` from the committed sources; do not edit by hand. "
          f"Prose comes from `{PROSE}/{name}.md` where that file has the section, else it waits for "
          "the writer pass at G1."), ""]
    L += table(["Field", "Value"], [
        ["Family", f"`{b['family']}`"],
        ["Status", f"`{b['status']}`"],
        ["Spec", link(b["_file"], f"`{b['_file']}`")],
        ["CAD", f"`{b['cad']}`" if b.get("cad") else (f"rule `{b['rule']}` (no part)" if b.get("rule") else NOR)],
        ["MJCF", ", ".join(f"{k} `{v}`" for k, v in (b.get("mjcf") or {}).items()) or NOR],
    ]) + [""]

    # Purpose
    L += ["## Purpose", ""]
    bio = b.get("biology")
    L += [f"A brick of the family `{b['family']}`. Biology: {para(bio) if bio else NOR}.", ""]
    if b.get("notes"):
        L += [f"YAML note: {para(b['notes'])}", ""]
    L += prose_block(prose, name, "Purpose", "Purpose in the kit")

    # Biological source
    L += ["## Biological source", ""]
    srcs = b.get("sources") or []
    if not srcs:
        L += [f"Level-1 cards: {NOR} (the brick cites no card).", ""]
    for cid in srcs:
        c = D.cards.get(cid)
        if c is None:
            L += [f"- `{cid}`: card {NOR} in `grammar/blocks/index.yaml`.", ""]
            continue
        ix, fm = c["index"], c["fm"]
        if ix.get("restricted"):
            L += [f"- `{cid}` (status `{ix.get('status')}`): restricted card, text withheld."]
            continue
        head = f"- {link(c['file'], f'`{cid}`') if c['file'] else f'`{cid}`'}: {ix.get('name')}; " \
               f"{ix.get('organism')}; status `{ix.get('status')}`"
        L.append(head)
        refs = fm.get("references") or []
        for r in refs:
            ident = f"doi:{r['doi']}" if r.get("doi") else (f"arXiv:{r['arxiv']}" if r.get("arxiv") else NOR)
            L.append(f"  - {para(r.get('title') or NOR)} ({r.get('year') or 'n.d.'}), {ident}")
        if not refs:
            L.append(f"  - references: {NOR}")
    if srcs:
        L.append("")
    L += prose_block(prose, name, "Biological source notes", "Biological source notes")

    # Parameters
    L += ["## Parameters", ""]
    notes = param_comments(b["_text"])
    rows = []
    for p, s in params.items():
        if s.get("enum") is not None:
            rows.append([f"`{p}`", "enum", ", ".join(f"`{x}`" for x in s["enum"]), f"`{s.get('default')}`", unit(p)])
        else:
            rows.append([f"`{p}`", "range", f"{fmt(s.get('min'))} to {fmt(s.get('max'))}", fmt(s.get("default")), unit(p)])
    L += (table(["Parameter", "Kind", "Range or options", "Default", "Unit"], rows) if rows
          else ["No parameters (a fixed part or interface)."]) + [""]
    if notes:
        L += ["Notes from the YAML:", ""]
        L += [f"- `{p}`: {para(n)}" for p, n in notes.items()] + [""]

    # Printing
    L += ["## Printing", ""]
    pr = b.get("printability") or {}
    prow = [[f"`{k}`", fmt(v)] for k, v in flat(pr)]
    L += (table(["Printability key", "Value"], prow) if prow else [f"Printability contract: {NOR}."]) + [""]
    mrows = []
    for m in mats:
        prof = D.materials.get(m) or {}
        if not prof:
            mrows.append([f"`{m}`", NOR, NOR, NOR, NOR])
            continue
        proc = (prof.get("overrides") or {}).get("process") or {}
        nozzle = {1: "left", 2: "right"}.get(prof.get("EXTRUDER"), NOR)
        mrows.append([f"`{m}`", prof.get("PROCESS", NOR), prof.get("FILAMENT", NOR), nozzle,
                      ", ".join(f"{k} {v}" for k, v in proc.items()) or "none"])
    if mrows:
        L += ["Material profiles (`hardware/print-profiles/materials.yaml`):", ""]
        L += table(["Material", "Process", "Filament", "Nozzle", "Process overrides"], mrows) + [""]
    sl = [p for p in ("infill_pct", "wall_loops") if p in params]
    if sl:
        L += [(f"Slicer-side parameters: {', '.join(f'`{p}`' for p in sl)}; a value reaches the slicer when the "
              "design sets it explicitly (`docs/kit/printing.md`)."), ""]
    ids = sorted(k for k, v in (D.manifest.get("coupons") or {}).items() if v.get("family") == name)
    prows = []
    for pl in D.plates:
        mine = sorted(set(ids) & set(pl["ids"]))
        if mine:
            frac = f"{pl['support'] / pl['grams']:.3f}" if pl["support"] is not None and pl["grams"] else NOR
            prows.append([f"`{pl['file']}`", ", ".join(mine), pl["time"], fmt(pl["grams"]),
                          fmt(pl["support"]) if pl["support"] is not None else NOR, frac])
    if prows:
        L += ["Support: per-brick support fraction " + NOR + ". The coupon plates that carry this "
              "brick's coupons (slicer estimates, `hardware/calibration/coupon-plates/approval-requests*.md`; "
              "support grams are the wrapper's overhang estimate, plate-level):", ""]
        L += table(["Plate", "Coupons on it", "Time", "Grams", "Support g", "Support fraction"], prows) + [""]
    else:
        L += [f"Support fraction: {NOR} (no coupon plate carries this brick).", ""]

    # Assembly
    L += ["## Assembly", ""]
    ports = b.get("ports") or {}
    if ports:
        L += table(["Port", "Interface", "Meaning"],
                   [[f"`{k}`", f"`{v}`", PORTS.get(v, NOR)] for k, v in ports.items()]) + [""]
    else:
        L += ["Ports: none (a lock, rule or feature applied to another part).", ""]
    ifaces = [f"hardware/interfaces/{n}.md" for n in (name, "dxl" if (servo_models or "dxl3" in ports.values()) else None)
              if n and exists(f"hardware/interfaces/{n}.md")]
    if ifaces:
        L += ["Interface notes: " + ", ".join(link(f, f"`{f}`") for f in dict.fromkeys(ifaces)) + ".", ""]
    if servo_models:
        srows = []
        for s in servo_models:
            sv = D.servos.get(s) or {}
            st = sv.get("stall_torque_nm") or {}
            v = sv.get("supply_v")
            srows.append([f"`{s}`", sv.get("model", NOR), fmt(sv.get("mass_g")), fmt(st.get(v)) if v in st else NOR,
                          fmt(v), (sv.get("cad") or {}).get("connector", NOR), "pending" if sv.get("in_inventory") is None else fmt(sv.get("in_inventory"))])
        L += ["Servos (`hardware/servos.yaml`, datasheet values):", ""]
        L += table(["Option", "Model", "Mass g", "Stall torque N m at supply", "Supply V", "Connector", "In inventory"],
                   srows) + [""]
    guides = sorted(str(p.relative_to(ROOT)) for p in (ROOT / "hardware/assembly").glob("*.md"))
    ids_using = {design_id_of(d) for d in D.designs if name in d["types"]} - {None}
    used = [g for g in guides if any(i in g for i in ids_using)]
    if used:
        L += ["Assembly guides of designs that use the brick: " + ", ".join(link(g, f"`{g}`") for g in dict.fromkeys(used)) + ".", ""]
    L += prose_block(prose, name, "Assembly notes", "Assembly notes")

    # Calibration
    L += ["## Calibration", ""]
    crow = calib_rows(D.params, name, mats, servo_models)
    if crow:
        L += [(f"Simulation parameters (`hardware/calibration/params.yaml`, file-level source "
              f"`{D.params.get('source')}`):"), ""]
        L += table(["Key", "Value", "Source"], crow) + [""]
    else:
        L += [f"Simulation parameters: {NOR} in `hardware/calibration/params.yaml`.", ""]
    if ids:
        rows = []
        for k in ids:
            v = D.manifest["coupons"][k]
            rows.append([f"`{k}`", v.get("source", NOR), v.get("test", NOR), "yes" if v.get("held_out") else "no",
                         (f"`{v['fits']}`" if " " not in str(v["fits"]) else str(v["fits"])) if v.get("fits") else "-",
v.get("design_id") or "-"])
        L += ["Calibration coupons (`hardware/calibration/coupon-plates/manifest.yaml`):", ""]
        L += table(["Coupon", "Source", "Test", "Held out", "Fits", "design_id"], rows) + [""]
    else:
        L += [f"Calibration coupons: {NOR}.", ""]
    cy = (D.coupons.get("coupons") or {}).get(name) or D.coupons.get(name)
    if isinstance(cy, dict):
        for key in ("fits", "accept"):
            if cy.get(key):
                L += [f"coupons.yaml `{key}`: {para(cy[key])}", ""]
    rep = "hardware/calibration/report.md"
    L += [(f"Measured numbers: {NOR} (no coupon has been measured; `{rep}` "
          f"{'exists' if exists(rep) else 'does not exist yet'})."), ""]

    # Elite archive
    L += ["## Elite archive", ""]
    a = D.archive(name)
    if a is None:
        g = D.bench_group(name)
        L += [(f"Per-brick archive: {NOR} (no `experiments/bricks/{name}/`"
              f"{'; bench group ' + repr(g) if g else '; the brick has no bench in `experiments/bricks/bench.yaml`'})."), ""]
    else:
        desc = a.get("descriptors") or {}
        d1, d2 = desc.get("d1") or {}, desc.get("d2") or {}
        L += table(["Field", "Value"], [
            ["Folder", link(a["_dir"], f"`{a['_dir']}/`")],
            ["Bench group", a.get("group", NOR)],
            ["Evaluations (invalid)", f"{a.get('evals')} ({a.get('invalid')})"],
            ["Seed", a.get("seed")],
            ["Elites, coverage of 64 cells", f"{a.get('n_elites')}, {fmt(a.get('coverage'))}"],
            ["QD score", fmt(a.get("qd_score"))],
            ["Best fitness", fmt(a.get("best_fitness"))],
            ["d1", f"`{d1.get('name')}`, {fmt(d1.get('range'))}, {d1.get('scale')}"],
            ["d2", f"`{d2.get('name')}`, {fmt(d2.get('range'))}, {d2.get('scale')}"],
        ]) + [""]
        if exists(f"{a['_dir']}/heatmap.png"):
            L += [f"![{name} archive heat map](../../../{a['_dir']}/heatmap.png)", ""]

        def prm(e):
            return ", ".join(f"{k} {fmt(v)}" for k, v in (e.get("params") or {}).items())

        cal = a.get("calibration_elites") or []
        if cal:
            L += ["Calibration elites (`calibration_elites`, red circles on the heat map):", ""]
            L += table(["Cell", "Fitness", "d1", "d2", "Parameters"],
                       [[fmt(e.get("cell")), fmt(e.get("fitness")), fmt(e.get("d1")), fmt(e.get("d2")), prm(e)]
                        for e in cal]) + [""]
        best: dict[int, dict] = {}
        for e in a.get("elites") or []:
            r = (e.get("cell") or [None, None])[1]
            if r is not None and (r not in best or e["fitness"] > best[r]["fitness"]):
                best[r] = e
        if best:
            L += ["Best elite per descriptor row (row = d2 bin):", ""]
            L += table(["d2 bin", "Cell", "Fitness", "d1", "d2", "Parameters"],
                       [[r, fmt(best[r].get("cell")), fmt(best[r].get("fitness")), fmt(best[r].get("d1")),
                         fmt(best[r].get("d2")), prm(best[r])] for r in sorted(best)]) + [""]
    cands = D.candidate_archives(name)
    if cands:
        L += ["Candidate archives (not the family's archive): " + ", ".join(link(c, f"`{c}/`") for c in cands) + ".", ""]

    # Worked example
    L += ["## Worked example", ""]
    using = [d for d in D.designs if name in d["types"]]
    printed_ids = {p.get("design_id"): p for p in D.prints}

    did = design_id_of
    if not using:
        L += [(f"Design JSON: {NOR} (no design under `tests/fixtures/`, `tests/sim/data/` or "
              "`experiments/bricks/_candidates/` uses the brick)."), ""]
    else:
        def rank(d):
            return (did(d) not in printed_ids, name not in pathlib.Path(d["file"]).stem, d["file"])
        using.sort(key=rank)
        ex = using[0]
        ex_file = ex["file"]
        L += [f"Design JSON: {link(ex_file, f'`{ex_file}`')}.", "",
              "```",
              f"uv run biogripper validate {ex['file']}",
              f"uv run biogripper compile {ex['file']} --root build/example",
              "```", ""]
        jobs = [p for p in D.prints if p.get("design_id") and p.get("design_id") == did(ex)]
        if jobs:
            L += ["Printed example (print log; snapshots live under `state/`, git-ignored, on the lab machine):", ""]
            L += table(["Print log", "design_id", "Material", "Status", "Final snapshot"],
                       [[link(p["_file"], f"`{p['_file']}`"), p.get("design_id"), p.get("material", NOR),
                         p.get("status", NOR),
                         next((f"`{s}`" for s in (p.get("snapshots") or []) if "final" in s), NOR)]
                        for p in jobs]) + [""]
        else:
            L += [f"Photo of a printed example: {NOR}.", ""]
        if len(using) > 1:
            L += ["Other designs that use the brick: " + ", ".join(f"`{d['file']}`" for d in using[1:]) + ".", ""]
    L += prose_block(prose, name, "Worked example notes", "Worked example notes")

    # Known failure modes
    L += ["## Known failure modes", ""]
    ev = f"experiments/bricks/{name}/evals.csv"
    if exists(ev):
        cnt: collections.Counter = collections.Counter()
        n_all = 0
        with open(ROOT / ev, newline="") as fh:
            for r in csv.DictReader(fh):
                n_all += 1
                if str(r.get("valid")) in ("0", "False", "false") and r.get("reason"):
                    cnt[re.sub(r"-?\d+(\.\d+)?", "#", r["reason"])] += 1
        if cnt:
            L += [(f"Bench rejections ({link(ev, f'`{ev}`')}, {sum(cnt.values())} invalid of {n_all}; "
                  "numbers replaced by `#`; the five most frequent):"), ""]
            L += table(["Count", "Reason"], [[n, f"`{r}`"] for r, n in
                                             sorted(cnt.items(), key=lambda x: (-x[1], x[0]))[:5]]) + [""]
        else:
            L += [f"Bench rejections: none in `{ev}`.", ""]
    else:
        L += [f"Bench rejections: {NOR} (no archive).", ""]
    sents = []
    for f, _ in D.decisions_for(name):
        if "promotions" in f:
            continue
        text = rd(f)
        for blk in re.split(r"\n\s*\n|\n(?=\s*[-*] |\s*\d+\. |#)", text):
            blk = para(blk)
            if blk.startswith(("#", "|", "```")):
                continue
            for s in re.split(r"(?<=\.)\s+(?=[A-Z`(])", blk):
                if s.lstrip("-* ").startswith("Tests") or "tests/" in s:
                    continue   # test listings name failures on purpose
                if FAIL_WORDS.search(s) and name in D.names_in(s):
                    s = s.lstrip("-* ").strip()
                    if len(s) > 400:
                        s = s[:397].rstrip() + "..."
                    sents.append((f, s))
    seen, keep = set(), []
    for f, s in sents:
        if s not in seen:
            seen.add(s)
            keep.append((f, s))
    if keep:
        L += [("Sentences from the linked decision entries that name the brick and a failure word "
              "(extracted, not edited; at most six):"), ""]
        L += [f"- {s} ({link(f, pathlib.Path(f).name)})" for f, s in keep[:6]] + [""]
    else:
        L += [f"Failure notes in the decision entries: {NOR}.", ""]
    L += prose_block(prose, name, "Known failure modes", "Known failure modes, summary")

    # Decision entries
    L += ["## Decision entries", ""]
    rows = [[link(f, pathlib.Path(f).name), why] for f, why in D.decisions_for(name)]
    L += (table(["Entry", "Why linked"], rows) if rows else ["Not on record."]) + [""]
    return "\n".join(L).rstrip() + "\n"


# ---------------------------------------------------------------------------- index and blocks

def readme(D: Data) -> str:
    L = ["# Brick catalogue", "",
         ("One page per brick of `grammar/bricks/`, generated by `scripts/make_catalogue.py` from the "
         "brick YAMLs, the level-1 cards, the calibration files, the per-brick archives and the decision "
         "entries; do not edit the pages by hand. The page layout is `_template.md`. Fields without data "
         "say \"not on record\". Prose is written by hand in `docs/kit/prose/<brick>.md` (sections Purpose, "
         "Biological source notes, Assembly notes, Known failure modes, Worked example notes) and inserted "
         "on regeneration; a section without prose waits for the writer pass at G1. Restricted bricks show their "
         "name, family, status and parameter names only. The bio-block cards by status: "
         "[`docs/kit/blocks.md`](../blocks.md). Decision: "
         "[`docs/decisions/2026-10-22-kit-catalogue.md`](../../decisions/2026-10-22-kit-catalogue.md)."), "",
         ("Regenerate after any change to the inputs (the test `tests/kit/test_kit_catalogue.py` fails on a "
         "stale catalogue):"), "",
         "```",
         "uv run python scripts/make_catalogue.py",
         "uv run pytest -q tests/kit",
         "```", "",
         "Counts: " + ", ".join(f"{n} `{s}`" for s, n in sorted(collections.Counter(
             b["status"] for b in D.bricks.values()).items())) + f"; {len(D.bricks)} bricks.", ""]
    rows = []
    for n in D.names:
        b = D.bricks[n]
        a = D.archive(n)
        arch = f"{fmt(a.get('coverage'))} ({a.get('n_elites')} elites)" if a else "-"
        best = fmt(a.get("best_fitness")) if a else "-"
        if b.get("restricted"):
            arch, best = "withheld", "withheld"
        dec = D.decisions_for(n)
        last = pathlib.Path(dec[-1][0]).name if dec else "-"
        rows.append([f"[`{n}`]({n}.md)", f"`{b['family']}`", f"`{b['status']}`" + (" (restricted)" if b.get("restricted") else ""),
                     len(b.get("params") or {}), len(b.get("sources") or []), arch, best, last])
    L += table(["Brick", "Family", "Status", "Parameters", "Sources", "Archive coverage", "Best fitness",
                "Last decision entry"], rows)
    return "\n".join(L).rstrip() + "\n"


def blocks_md(D: Data) -> str:
    cards = D.cards
    st = collections.Counter(c["index"].get("status") for c in cards.values())

    def batch(c):
        b = ((c["fm"].get("provenance") or {}).get("batch"))
        return str(b) if b is not None else "?"

    L = ["# Bio-block catalogue", "",
         ("Every level-1 card of `grammar/blocks/index.yaml` by status, generated by "
         "`scripts/make_catalogue.py`; do not edit by hand. Status from the index; target brick and "
         "reason from the brick-curator's promotion entries (the YAML block of each "
         "`docs/decisions/*promotions*.md`, the latest entry per card); batch from the card's "
         "`provenance.batch`. Restricted cards appear by id only. The next scouting cycle starts from "
         "the parked cards (`docs/kit/scouting.md`, Task 28 step 3). Regenerate with "
         "`uv run python scripts/make_catalogue.py`."), "",
         f"Cards: {len(cards)}. " + ", ".join(f"{st[s]} {s}" for s in sorted(st)) + ".", "",
         "## Counts per batch", ""]
    statuses = ["promoted", "merged", "parked", "rejected", "verified"]
    statuses += sorted(set(st) - set(statuses))
    per = collections.Counter((batch(c), c["index"].get("status")) for c in cards.values())
    batches = sorted({batch(c) for c in cards.values()})
    rows = [[b] + [per[(b, s)] for s in statuses] + [sum(per[(b, s)] for s in statuses)] for b in batches]
    rows.append(["all"] + [st[s] for s in statuses] + [len(cards)])
    L += table(["Batch"] + statuses + ["Total"], rows) + [""]

    def name_of(cid, c):
        if c["index"].get("restricted"):
            return f"`{cid}` (restricted)", "withheld"
        nm = link_kit(c["file"], f"`{cid}`") if c["file"] else f"`{cid}`"
        return nm, c["index"].get("name") or NOR

    mismatch = 0
    for s, title in (("promoted", "Promoted"), ("merged", "Merged"), ("parked", "Parked"),
                     ("rejected", "Rejected")):
        ids = sorted(cid for cid, c in cards.items() if c["index"].get("status") == s)
        L += [f"## {title} ({len(ids)})", ""]
        rows = []
        for cid in ids:
            c = cards[cid]
            nm, title_ = name_of(cid, c)
            dec = D.decisions_by_card.get(cid) or {}
            want = {"promoted": "promote", "merged": "merge", "parked": "park", "rejected": "reject"}[s]
            if dec and dec.get("action") != want:
                mismatch += 1
            if dec:
                src = link_kit(dec["_file"], pathlib.Path(dec["_file"]).name)
            elif batch(c) == "0" and exists(BATCH0):
                src = link_kit(BATCH0, pathlib.Path(BATCH0).name)
            else:
                src = NOR
            if s == "promoted":
                bricks = sorted(n for n, b in D.bricks.items() if cid in (b.get("sources") or []))
                rows.append([nm, title_, batch(c), ", ".join(f"`{x}`" for x in bricks) or NOR, src])
            elif s == "merged":
                tgt = dec.get("brick") if dec.get("action") == "merge" else None
                if not tgt:
                    bricks = sorted(n for n, b in D.bricks.items() if cid in (b.get("sources") or []))
                    tgt = ", ".join(bricks) if bricks else None
                var = para(dec.get("variant") or "-") if not c["index"].get("restricted") else "withheld"
                rows.append([nm, title_, batch(c), f"`{tgt}`" if tgt else NOR, var, src])
            else:
                why = para(dec.get("reason") or NOR) if not c["index"].get("restricted") else "withheld"
                rows.append([nm, title_, batch(c), why, src])
        head = {"promoted": ["Card", "Name", "Batch", "Cited by brick", "Decision"],
                "merged": ["Card", "Name", "Batch", "Target brick", "Variant", "Decision"],
                "parked": ["Card", "Name", "Batch", "Reason", "Decision"],
                "rejected": ["Card", "Name", "Batch", "Reason", "Decision"]}[s]
        L += (table(head, rows) if rows else ["None."]) + [""]
    ids = sorted(cid for cid, c in cards.items() if c["index"].get("status") not in
                 ("promoted", "merged", "parked", "rejected"))
    L += [f"## Verified without a decision ({len(ids)})", "",
          ("Cards that passed `scout verify` and were not decided by the curator (below the decision cut "
          "of their batch). Ranks: `experiments/scout/batch-<nn>/ranked.csv`."), ""]
    for b in batches:
        sub = [cid for cid in ids if batch(cards[cid]) == b]
        if not sub:
            continue
        L += [f"<details><summary>Batch {b}: {len(sub)} cards</summary>", ""]
        L += table(["Card", "Name", "Status"], [[*name_of(cid, cards[cid]), cards[cid]["index"].get("status")]
                                                 for cid in sub]) + ["", "</details>", ""]
    if mismatch:
        L += [f"Cards whose index status differs from their latest decision's action: {mismatch}.", ""]
    return "\n".join(L).rstrip() + "\n"


# ---------------------------------------------------------------------------- main

def generate(out: pathlib.Path) -> dict[str, str]:
    """Write the catalogue under `out` (catalogue/<brick>.md, catalogue/README.md, blocks.md).
    Returns {relative path under out: text}."""
    D = Data()
    files = {f"catalogue/{n}.md": page(D, n) for n in D.names}
    files["catalogue/README.md"] = readme(D)
    files["blocks.md"] = blocks_md(D)
    for rel, text in files.items():
        p = out / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)
    return files


def run_qwen(names: list[str]) -> None:  # pragma: no cover - optional, needs the Qwen server
    from biogripper.agents.jobs import run_job_text
    from biogripper.agents.qwen import QwenClient
    D = Data()
    q = QwenClient()
    outdir = ROOT / "state/catalogue-qwen"
    outdir.mkdir(parents=True, exist_ok=True)
    for n in names:
        b = D.bricks[n]
        if b.get("restricted"):
            continue
        rows = calib_rows(D.params, n, materials_of(b), [str(x) for x in ((b.get("params") or {}).get("servo") or {}).get("enum") or []])
        text = b["_text"] + "\n# calibration rows (key, value, source)\n" + "\n".join(" | ".join(map(str, r)) for r in rows)
        res = run_job_text("catalogue-tables", text, q, note=f"brick={n}")
        if isinstance(res, dict):
            (outdir / f"{n}.json").write_text(json.dumps(res, indent=1))


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", default=KIT, help="output folder (default docs/kit)")
    ap.add_argument("--qwen", action="store_true", help="also run the catalogue-tables Qwen job into state/")
    a = ap.parse_args()
    out = pathlib.Path(a.out)
    if not out.is_absolute():
        out = ROOT / out
    files = generate(out)
    print(f"wrote {len(files)} files under {out}")
    if a.qwen:
        run_qwen(sorted(Data().names))


if __name__ == "__main__":
    main()
