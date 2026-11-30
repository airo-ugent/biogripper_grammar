"""`biogripper coupons build|list`: the Task 18 calibration coupons and their plates.

`build` expands `hardware/calibration/coupons.yaml` and the archives' calibration elites,
builds every coupon and fixture (`coupons.build_coupons`), and with `--slice` runs the slicer
wrapper (one plate per material and group, `biogripper slice`) and the DfM critic (no Qwen) on
each plate group. Nothing here talks to a printer.
"""

from __future__ import annotations

import json
import pathlib
from typing import Annotated

import typer

PLATE_ROW_MM = 255.0
MANIFEST = pathlib.Path("hardware/calibration/coupon-plates/manifest.yaml")
PARAMS = pathlib.Path("hardware/calibration/params.yaml")


def write_manifest(m: dict, path: pathlib.Path) -> None:
    """The part of `coupons.json` that the fits and the protocol need, without file paths:
    read by `scripts/fit_coupons.py`."""
    import yaml

    doc = {"generated_by": "uv run biogripper coupons build", "decision": m["decision"],
           "print_class": m["print_class"],
           "coupons": {c["id"]: {k: c[k] for k in ("family", "source", "test", "held_out", "group",
                                                   "design_id", "fits", "params", "prediction", "note")}
                       | {"parts": len(c["parts"])} for c in m["coupons"]},
           "carrier": m.get("carrier") and {**m["carrier"], "parts": len(m["carrier"]["parts"])},
           "link_carrier": m.get("link_carrier") and {**m["link_carrier"],
                                                     "parts": len(m["link_carrier"]["parts"])},
           "fixtures": m["fixtures"], "material_overrides": m.get("material_overrides"),
           "spans": m.get("spans"), "skipped": m["skipped"], "failed": m["failed"]}
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("# Generated; do not edit by hand. Coupon ids, tests, held-out flags and the "
                    "predictions of the current params.yaml.\n"
                    + yaml.safe_dump(json.loads(json.dumps(doc, default=str)), sort_keys=False, width=100))

app = typer.Typer(help="Calibration coupons (plan Task 18): build, slice into plates, DfM.",
                  no_args_is_help=True)


def plate_contents(compile_json: pathlib.Path, slice_res: dict) -> dict[str, list[str]]:
    """Part names per plate tag, by re-running the slicer wrapper's packing on the oriented STLs
    it left in `<group>/slice/` (same order, same row size), so the approval request can list
    what each plate carries."""
    import trimesh

    from biogripper.compiler.slice.slice_sh import group_tag, layout_plates

    data = json.loads(compile_json.read_text())
    ok = {r["part"] for r in slice_res["per_part"] if r.get("status") == "ok"}
    out: dict[str, list[str]] = {}

    def tag_of(p: dict) -> str:  # the wrapper's print group: material plus slicer settings
        return group_tag(p["material"], p.get("slicer"))

    for material in sorted({tag_of(p) for p in data["parts"]}):
        meshes = []
        for p in data["parts"]:
            if tag_of(p) == material and p["name"] in ok:
                m = trimesh.load(compile_json.parent / "slice" / f"{p['name']}.stl", force="mesh")
                m.metadata["part"] = p["name"]
                meshes.append(m)
        for i, placed in enumerate(layout_plates(meshes, xy=(PLATE_ROW_MM, PLATE_ROW_MM)), start=1):
            out[material if i == 1 else f"{material}-{i}"] = [m.metadata.get("part", "?") for m in placed]
    return out


@app.command("list")
def list_cmd() -> None:
    """Print the coupons `build` would make, with the held-out ones and the skipped ones."""
    from .coupons import expand

    cs, skipped = expand()
    for c in cs:
        typer.echo(f"{c.id:28s} {c.family:20s} {c.source:6s} {c.test:18s} {c.group:5s}"
                   f"{' held-out' if c.held_out else ''}")
    for s in skipped:
        typer.echo(f"skipped {s['id']}: {s['reason']}")


def slice_group(compile_json: pathlib.Path, materials: str) -> dict:
    """Slice one plate group and run the DfM critic on it; writes slice.json and dfm.json."""
    import dataclasses
    import functools

    from biogripper.compiler.slice import slice_sh
    from biogripper.compiler.slice.slice_sh import slice_parts
    from biogripper.critics.dfm import dfm_raw, dfm_report
    from biogripper.grammar.bricks import load_registry

    from .base import CompileResult, PartRecord

    data = json.loads(compile_json.read_text())
    keys = {f.name for f in dataclasses.fields(PartRecord)}
    res = CompileResult(design_id=data["design_id"],
                        parts=[PartRecord(**{k: v for k, v in p.items() if k in keys}) for p in data["parts"]])
    # Coupon plates are packed to PLATE_ROW_MM, not slice_sh's 300 mm: a 298 x 284 mm PLA plate
    # of 40 parts was refused with code -50 on 2026-10-20 while the same parts on 258 x 246 mm
    # sliced (decision docs/decisions/2026-10-20-calibration-coupons.md).
    orig = slice_sh.layout_plates
    slice_sh.layout_plates = functools.partial(orig, xy=(PLATE_ROW_MM, PLATE_ROW_MM))
    try:
        sr = slice_parts(res, materials=materials, plates=True, base=compile_json.parent)
    finally:
        slice_sh.layout_plates = orig
    (compile_json.parent / "slice.json").write_text(json.dumps(sr.to_dict(), indent=2) + "\n")
    rep = dfm_report(dfm_raw(res, sr, load_registry(), materials=materials))
    (compile_json.parent / "dfm.json").write_text(json.dumps(rep, indent=2) + "\n")
    return {"slice": sr.to_dict(), "dfm": rep}


SHOW = ("tip_stiffness_n_per_mm", "tip_force_n_at_20mm", "method", "joint_stiffness_nmm_per_rad",
        "curl_deg_at_60pct", "patch_area_mm2", "lateral_to_normal_textured", "pad_friction",
        "lateral_compliance_mm_per_n", "tilt_stiffness_nmm_per_rad", "switch_moment_nmm",
        "switch_deg", "plateau_n", "stop_deg", "modulus_mpa", "axial_n_per_mm_over_gauge",
        "loop_n_per_mm", "slot_mm", "kp_nm_per_rad", "stall_torque_nm", "commanded_n")


def _fmt(v) -> str:
    if isinstance(v, float):
        return f"{v:.4g}"
    if isinstance(v, list):
        return ", ".join(_fmt(x) for x in v)
    return str(v)


TRANCHES = ("t1", "t2", "t3", "hold")
TRANCHE_TEXT = {"t1": "Tranche 1: PLA and TPU 95A, no spool swap; the families every design so far uses",
                "t2": "Tranche 2: the other PLA and TPU 95A coupons (other tips and segment families, the wrists)",
                "t3": "Tranche 3: every PETG part, after PETG replaces TPU 95A on the right nozzle",
                "hold": "Held: the Dynamixel housings, after the servo drawings and the inventory"}


def fit_method(c: dict) -> str:
    """How a coupon's measurement becomes a params.yaml value."""
    t = c["test"]
    if t == "press":
        if (c.get("prediction") or {}).get("method") == "tendon_curl":
            return "gravity curl fit (MJCF, biogripper/sim/calibrate.py)"
        return "press slope (scripts/fit_coupons.py)"
    if t in ("moment_angle", "tip_drag", "tensile", "force_compression"):
        return "slope or ratio (scripts/fit_coupons.py)"
    if t in ("servo_torque", "wipe"):
        return "MJCF fit (biogripper/sim/calibrate.py)"
    return "inspection or pick (no params.yaml value)"


def last_tranche(c: dict) -> str:
    return max(str(c.get("group", "t2")).split("+"), key=TRANCHES.index)


def _param_keys(c: dict, params: dict) -> list[str]:
    """The params.yaml leaves (still `source: default*`) a coupon fits."""
    import re

    keys = []
    for k in str(c.get("fits") or "").split(","):
        k = k.strip()
        if not re.fullmatch(r"[A-Za-z0-9_.]+", k) or "." not in k:
            continue
        node = params
        for part in k.split("."):
            node = node.get(part) if isinstance(node, dict) else None
        if isinstance(node, dict) and str(node.get("source", "")).startswith("default"):
            keys.append(k)
    return keys


def tranche_summary(plates: list[dict], m: dict, params: dict) -> list[dict]:
    """Per tranche: plates, grams, minutes, coupons completed by it and the params.yaml values it
    unlocks (a value unlocks with the tranche that completes its first non-held-out coupon)."""
    unlocked: dict[str, str] = {}
    rows = []
    for t in TRANCHES:
        ps = [p for p in plates if p["group"] == t]
        done = {cid: c for cid, c in m["coupons"].items() if last_tranche(c) == t}
        new: dict[str, set[str]] = {}
        held_only = set()
        for c in done.values():
            for k in _param_keys(c, params):
                if c.get("held_out"):
                    held_only.add(k)
                    continue
                if k not in unlocked:
                    new.setdefault(k, set()).add(fit_method(c).split(" (")[0])
        for k in new:
            unlocked[k] = t
        rows.append({"tranche": t, "plates": len(ps), "grams": round(sum(p["grams"] for p in ps), 1),
                     "minutes": round(sum(p["time_s"] for p in ps) / 60),
                     "coupons": sorted(done), "unlocks": {k: sorted(v) for k, v in sorted(new.items())},
                     "held_out_checks": sorted(held_only)})
    return rows


@app.command("tables")
def tables_cmd(
    manifest: Annotated[pathlib.Path, typer.Option(help="coupon manifest")] = MANIFEST,
    plates: Annotated[pathlib.Path | None, typer.Option(help="plates.json of a --slice build")] = None,
    params: Annotated[pathlib.Path, typer.Option(help="params.yaml")] = PARAMS,
) -> None:
    """Print the README tables (Markdown): tranches, plates, and per coupon the expected values."""
    import yaml

    m = yaml.safe_load(manifest.read_text())
    if plates is not None and plates.exists():
        rows = json.loads(plates.read_text())
        summ = tranche_summary(rows, m, yaml.safe_load(params.read_text()))
        typer.echo("| Tranche | Plates | Grams | Printer time | Coupons completed | params.yaml values it unlocks (from `source: default`) | Held-out checks |")
        typer.echo("|---|---|---|---|---|---|---|")
        for s in summ:
            unl = "; ".join(f"`{k}` ({', '.join(v)})" for k, v in s["unlocks"].items()) or "none"
            typer.echo(f"| {s['tranche']} | {s['plates']} | {s['grams']:.0f} | {s['minutes'] // 60}:{s['minutes'] % 60:02d} "
                       f"| {len(s['coupons'])} | {unl} | {', '.join(f'`{k}`' for k in s['held_out_checks']) or '-'} |")
        typer.echo("")
        typer.echo("| Tranche | Plate file | Material | Parts | Grams | Minutes | Support g |")
        typer.echo("|---|---|---|---|---|---|---|")
        for p in sorted(rows, key=lambda p: (TRANCHES.index(p["group"]), p["plate"])):
            typer.echo(f"| {p['group']} | `{p['file']}` | {p['material']} | {p['parts']} | {p['grams']:.1f} "
                       f"| {p['time_s'] / 60:.0f} | {p['support_g']:.1f}{' (est.)' if p['support_estimated'] else ''} |")
        typer.echo("")
    typer.echo("| Coupon | Tranche | Family | Test | Fit method | Held out | Design id | Fits | Expected (current params.yaml) |")
    typer.echo("|---|---|---|---|---|---|---|---|---|")
    for cid, c in sorted(m["coupons"].items(), key=lambda kv: (TRANCHES.index(last_tranche(kv[1])), kv[0])):
        pr = c.get("prediction") or {}
        exp = "; ".join(f"{k} {_fmt(pr[k])}" for k in SHOW if k in pr) or pr.get("text", "")[:160]
        typer.echo(f"| {cid} | {c.get('group')} | {c['family']} | {c['test']} | {fit_method(c)} "
                   f"| {'yes' if c['held_out'] else ''} | {c.get('design_id') or ''} | {c.get('fits') or ''} | {exp} |")


@app.command("build")
def build_cmd(
    out: Annotated[pathlib.Path, typer.Option(help="output folder")] = pathlib.Path("build/coupons"),
    only: Annotated[str, typer.Option(help="comma-separated coupon ids or families")] = "",
    do_slice: Annotated[bool, typer.Option("--slice", help="slice the plates and run the DfM critic")] = False,
    materials: Annotated[str, typer.Option(help="material mapping")] = "hardware/print-profiles/materials.yaml",
    manifest: Annotated[pathlib.Path | None, typer.Option(
        help="committed coupon manifest (ids, tests, held-out, predictions); not written with --only")
    ] = MANIFEST,
) -> None:
    from .coupons import build_coupons

    m = build_coupons(out, only=set(only.split(",")) if only else None)
    if manifest and str(manifest) not in ("", ".") and not only:
        write_manifest(m, manifest)
        typer.echo(f"manifest -> {manifest}")
    typer.echo(f"{len(m['coupons'])} coupons, {sum(g['parts'] for g in m['groups'].values())} parts "
               f"-> {out}/coupons.json")
    for f in m["failed"]:
        typer.echo(f"failed {f['id']}: {f['reason']}", err=True)
    for s in m["skipped"]:
        typer.echo(f"skipped {s['id']}: {s['reason']}")
    if not do_slice:
        return
    for g, info in m["groups"].items():
        r = slice_group(pathlib.Path(info["compile_json"]), materials)
        for p in r["slice"]["per_plate"]:
            typer.echo(f"{g} plate {p['plate']}: {p['parts']} parts, {p['time_s'] / 60:.0f} min, "
                       f"{p['grams']} g -> {p['file']}")
        typer.echo(f"{g}: slice {r['slice']['status']}, DfM {r['dfm']['status']}")
        for reason in r["dfm"]["reasons"]:
            typer.echo(f"  dfm: {reason}")
        if r["slice"]["reason"]:
            typer.echo(f"  slice: {r['slice']['reason']}", err=True)
    plates_cmd(out)


MAT_NAME = {"tpu95a": "TPU 95A", "petg": "PETG", "pla": "PLA"}


def _request_text(p: dict, m: dict, mats: dict) -> list[str]:
    mat = mats[p["material"]]
    nozzle = "left" if str(mat.get("EXTRUDER")) == "1" else "right"
    by_coupon: dict[str, list[str]] = {}
    for name in p["part_names"]:
        cid, _, part = name.partition("__")
        if not part:                       # fixtures carry no coupon prefix
            cid, part = "fixtures", name
        by_coupon.setdefault(cid, []).append(part)
    ids = []
    for cid in by_coupon:
        did = (m["coupons"].get(cid) or {}).get("design_id")
        if cid == "nail_carrier":
            did = (m.get("carrier") or {}).get("design_id")
        if cid == "ll_carrier":
            did = (m.get("link_carrier") or {}).get("design_id")
        ids.append(f"{cid}{' (design_id ' + did + ')' if did else ''}")
    parts = "; ".join(f"{cid}: {', '.join(v)}" for cid, v in by_coupon.items())
    mins = round(p["time_s"] / 60)
    feed = ("external spool on the left nozzle" if p["material"] == "pla" else
            "external spool on the right nozzle" if p["material"] == "tpu95a" else
            "the AMS is off; PETG must replace TPU 95A on the right nozzle (external spool) before this plate")
    tag = {"t1": "tranche 1", "t2": "tranche 2", "t3": "tranche 3"}.get(p["group"], p["group"])
    return [f"### {p['group']}: {p['file'].split('/')[-1]} ({MAT_NAME[p['material']]})", "", "```",
            f"Request: print approval, calibration ({tag})",
            f"Printer: h2d, nozzle {nozzle}, material {MAT_NAME[p['material']]} ({feed})",
            f"File: {p['file']}, coupon ids {', '.join(ids)}, parts {len(p['part_names'])}: {parts}",
            "Print class: calibration",
            (f"Estimate: {mins // 60}:{mins % 60:02d}, {p['grams']:.1f} g, supports "
             f"{'yes' if p.get('support_used') else 'no'} (support {p['support_g']:.1f} g"
             f"{', estimated' if p.get('support_estimated') else ''})"),
            "Plate-clear snapshot: attached",
            'Reply "approved" (Raman, Francis or Elias) or say what to change.', "```", ""]


def _dfm_text(path: pathlib.Path) -> str:
    """The tranche's DfM flags, read from its dfm.json (the thin-feature test parts print as they
    are: whether they print is what they test)."""
    if not path.exists():
        return "No DfM result for this tranche (run `coupons build --slice`)."
    from .coupons import THIN_FEATURE_TESTS

    d = json.loads(path.read_text())
    reasons = d.get("reasons") or []
    if not reasons:
        return f"DfM: {d.get('status', 'pass')}, no flags."
    names = {r.split("__")[0] for r in reasons}
    thin = "; ".join(r.replace("__", " ") for r in reasons)
    one = len(reasons) == 1
    tail = ((" It prints as it is, because finding out whether it prints is its job." if one else
             " They print as they are, because finding out whether they print is their job.")
            if names <= THIN_FEATURE_TESTS else "")
    what = (("one thin-feature test part" if names <= THIN_FEATURE_TESTS else "one part") if one
            else f"{len(reasons)} parts")
    return f"The DfM critic flags {what} on these plates: {thin}.{tail}"


@app.command("requests")
def requests_cmd(
    out: Annotated[pathlib.Path, typer.Option(help="build folder")] = pathlib.Path("build/coupons"),
    manifest: Annotated[pathlib.Path, typer.Option(help="coupon manifest")] = MANIFEST,
    materials: Annotated[str, typer.Option(help="material mapping")] = "hardware/print-profiles/materials.yaml",
    params: Annotated[pathlib.Path, typer.Option(help="params.yaml")] = PARAMS,
    dest: Annotated[pathlib.Path, typer.Option(help="tranche 1 requests (post these)")] = (
        pathlib.Path("hardware/calibration/coupon-plates/approval-requests.md")),
    later: Annotated[pathlib.Path, typer.Option(help="tranche 2 and 3 requests (not yet)")] = (
        pathlib.Path("hardware/calibration/coupon-plates/approval-requests-later.md")),
) -> None:
    """The #request print-approval texts (ops template, docs/kit/operations.md), one per plate:
    tranche 1 in `dest` (ready to post alone), tranches 2 and 3 in `later`; held plates listed."""
    import yaml

    mats = yaml.safe_load(pathlib.Path(materials).read_text())
    m = yaml.safe_load(manifest.read_text())
    plates = json.loads((out / "plates.json").read_text())
    summ = {s["tranche"]: s for s in tranche_summary(plates, m, yaml.safe_load(params.read_text()))}
    order = {"pla": 0, "tpu95a": 1, "petg": 2}

    def plates_of(t):
        return sorted((p for p in plates if p["group"] == t), key=lambda p: (order.get(p["material"], 9), p["plate"]))

    def hm(minutes):
        return f"{minutes // 60}:{minutes % 60:02d}"

    s1 = summ["t1"]
    head = ["# Print-approval requests: calibration coupons, tranche 1 (plan Task 18)", "",
            ("Generated by `uv run biogripper coupons requests` from `build/coupons/plates.json` "
             "(regenerate the plates in the main checkout first: `uv run biogripper coupons build --slice`, "
             "deterministic). Post these messages alone, one per plate, in `#request` (ops template of "
             "`docs/kit/operations.md`), with the plate-clear snapshot. Nothing has been printed. Tranches "
             "2 and 3: `approval-requests-later.md`, not to be posted yet. Tranche plan, protocols and "
             "expected values: `README.md` here; decisions `docs/decisions/2026-10-20-calibration-coupons.md`, "
             "`docs/decisions/2026-11-10-coupon-plate-pass-v9.md` (this selection)."), "",
            (f"Tranche 1: {s1['plates']} plates, {hm(s1['minutes'])} of printer time, {s1['grams']:.0f} g, "
             "PLA on the left nozzle and TPU 95A on the right as loaded (no spool swap); print the PLA "
             "plates first, they carry the fixtures. It completes "
             f"{len(s1['coupons'])} coupons and unlocks {len(s1['unlocks'])} params.yaml values. "
             + _dfm_text(out / "t1" / "dfm.json")), ""]
    body = []
    for p in plates_of("t1"):
        body += _request_text(p, m, mats)
    tail = ["### Later tranches (do not post yet)", ""]
    for t in ("t2", "t3", "hold"):
        s = summ[t]
        tail.append(f"- {TRANCHE_TEXT[t]}: {s['plates']} plates, {hm(s['minutes'])}, {s['grams']:.0f} g.")
    dest.write_text("\n".join(head + body + tail) + "\n")
    lhead = ["# Print-approval requests: calibration coupons, tranches 2 and 3 (not yet)", "",
             ("Generated with `approval-requests.md`. Post after tranche 1 is confirmed and the orchestrator "
              "schedules the next tranche; tranche 3 needs PETG on the right nozzle (the AMS is off)."), ""]
    lbody = []
    for t in ("t2", "t3"):
        s = summ[t]
        lbody += [f"## {TRANCHE_TEXT[t]}", "", f"{s['plates']} plates, {hm(s['minutes'])}, {s['grams']:.0f} g.", ""]
        for p in plates_of(t):
            lbody += _request_text(p, m, mats)
    held = plates_of("hold")
    if held:
        lbody += [f"## {TRANCHE_TEXT['hold']}", ""]
        for p in held:
            lbody.append(f"- `{p['file']}`, {MAT_NAME[p['material']]}, {p['parts']} parts, "
                         f"{hm(round(p['time_s'] / 60))}, {p['grams']:.1f} g")
        lbody.append("")
    later.write_text("\n".join(lhead + lbody) + "\n")
    typer.echo(f"{len(plates_of('t1'))} tranche-1 requests -> {dest}; later -> {later}")


@app.command("plates")
def plates_cmd(out: Annotated[pathlib.Path, typer.Option(help="build folder")] = pathlib.Path("build/coupons")
               ) -> None:
    """Write `<out>/plates.json` (every plate with its file, grams, minutes and part names) from
    the groups' slice.json, without slicing again."""
    plates = []
    for sj in sorted(out.glob("*/slice.json")):
        g = sj.parent.name
        sr = json.loads(sj.read_text())
        contents = plate_contents(sj.parent / "compile.json", sr)
        for p in sr["per_plate"]:
            names = contents.get(p["plate"], [])
            if len(names) != p["parts"]:
                typer.echo(f"{g} plate {p['plate']}: packing replay gave {len(names)} parts, "
                           f"the slicer wrapper {p['parts']}", err=True)
            plates.append({"group": g, **p, "part_names": names})
    (out / "plates.json").write_text(json.dumps(plates, indent=2) + "\n")
    typer.echo(f"{len(plates)} plates -> {out / 'plates.json'}")
