"""Tranche-1 TPU 95A coupon plates for the Bambu P1S (docs/decisions/2026-11-17-tranche-1-tpu-on-p1s.md).

Reads the tranche-1 group that `uv run biogripper coupons build --out build/coupons` writes
(`build/coupons/t1/compile.json`), keeps the TPU 95A parts, packs them to `--pack` mm (the P1S bed
less the margins below, not the H2D's 255 mm coupon row) and slices them with
`coupons_cli.slice_group` (the `biogripper slice` wrapper around
`~/tools/bambu-agent/scripts/slice.sh`, then the DfM critic without Qwen) on the P1S mapping
`hardware/print-profiles/materials-p1s.yaml`. Then, per plate: the extrusion bounds of the G-code
against the P1S printable area and its front-left exclusion zone, the slicer's warnings, a
top-view render of the first layer with the part names, and a manifest row. Nothing here talks to
a printer.

    uv run --env-file ~/.config/biogripper/env python scripts/coupons_p1s.py \
        [--build build/coupons] [--pack 225] [--copy-to <dir>]

Outputs: `<build>/t1-p1s/` (compile.json, slice/, slice.json, dfm.json, the sliced plates),
`<build>/tranche-1-p1s/t1-p1s-<nn>-<plate>.gcode.3mf` and `manifest.yaml`, the renders under
`hardware/calibration/coupon-plates/renders/`, and the committed manifest
`hardware/calibration/coupon-plates/tranche-1-p1s.yaml`.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import pathlib
import re
import shutil
import sys
import zipfile

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

DROP = ("mi_plain_reference",)  # Raman, #request 2026-11-17 12:06 (pad_miura retired 2026-11-14)
MATERIALS = "hardware/print-profiles/materials-p1s.yaml"
BED = (256.0, 256.0)
EXCLUDE = ((0.0, 18.0), (0.0, 28.0))  # bed_exclude_area of the P1S machine profile
RENDERS = ROOT / "hardware/calibration/coupon-plates/renders"
COMMITTED = ROOT / "hardware/calibration/coupon-plates/tranche-1-p1s.yaml"
DECISION = "docs/decisions/2026-11-17-tranche-1-tpu-on-p1s.md"


def plate_order(tag: str) -> tuple:
    """Print order: the two mixed plates first (they carry the strips, link loops and tips the
    fixtures and the carrier need), then the infill plates by infill."""
    m = re.fullmatch(r"tpu95a(?:-(\d+))?", tag)
    if m:
        return (0, int(m.group(1) or 1))
    m = re.fullmatch(r"tpu95a-infill(\d+)(?:-(\d+))?", tag)
    return (1, int(m.group(1)), int(m.group(2) or 1)) if m else (2, tag)


def gcode_bounds(gcode: str) -> dict:
    """Extrusion bounds (all layers and the first layer) of the moves between
    `MACHINE_START_GCODE_END` and `MACHINE_END_GCODE_START`; arcs (G2, G3) by their swept extremes.
    Also the extrusion points inside the bed exclusion zone."""
    start = gcode.find("MACHINE_START_GCODE_END")
    end = gcode.find("MACHINE_END_GCODE_START")
    body = gcode[start:end if end > 0 else None]
    absolute = True
    x = y = z = 0.0
    first_z = None
    allb = [math.inf, math.inf, -math.inf, -math.inf]
    firstb = [math.inf, math.inf, -math.inf, -math.inf]
    first_segs: list[tuple[float, float, float, float]] = []
    in_exclusion = 0
    zmax = 0.0

    def grow(b, px, py):
        b[0], b[1], b[2], b[3] = min(b[0], px), min(b[1], py), max(b[2], px), max(b[3], py)

    for line in body.splitlines():
        s = line.split(";", 1)[0].strip()
        if not s:
            continue
        if s.startswith("G90") and not s.startswith("G90."):
            absolute = True
            continue
        if s.startswith("G91") and not s.startswith("G91."):
            absolute = False
            continue
        m = re.match(r"G([0123])\b(.*)", s)
        if not m:
            continue
        code, args = int(m.group(1)), dict(re.findall(r"([XYZEIJ])(-?[\d.]+)", m.group(2)))
        nx = float(args["X"]) if "X" in args else (0.0 if not absolute else x)
        ny = float(args["Y"]) if "Y" in args else (0.0 if not absolute else y)
        if not absolute:
            nx, ny = x + (float(args.get("X", 0))), y + (float(args.get("Y", 0)))
        if "Z" in args:
            z = float(args["Z"]) if absolute else z + float(args["Z"])
        e = float(args.get("E", 0.0))
        if e > 0:
            if first_z is None:
                first_z = z
            pts = [(x, y), (nx, ny)]
            if code in (2, 3):
                cx, cy = x + float(args.get("I", 0)), y + float(args.get("J", 0))
                r = math.hypot(x - cx, y - cy)
                a0, a1 = math.atan2(y - cy, x - cx), math.atan2(ny - cy, nx - cx)
                if code == 3:  # counter-clockwise from a0 to a1
                    sweep = (a1 - a0) % (2 * math.pi) or 2 * math.pi
                    for a in (k * math.pi / 2 for k in range(-4, 9)):
                        if 0 < (a - a0) % (2 * math.pi) < sweep:
                            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
                else:
                    sweep = (a0 - a1) % (2 * math.pi) or 2 * math.pi
                    for a in (k * math.pi / 2 for k in range(-4, 9)):
                        if 0 < (a0 - a) % (2 * math.pi) < sweep:
                            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
            for px, py in pts:
                grow(allb, px, py)
                if EXCLUDE[0][0] <= px < EXCLUDE[0][1] and EXCLUDE[1][0] <= py < EXCLUDE[1][1]:
                    in_exclusion += 1
            zmax = max(zmax, z)
            if abs(z - first_z) < 1e-6:
                for px, py in pts:
                    grow(firstb, px, py)
                first_segs.append((x, y, nx, ny))
        x, y = nx, ny
    r3 = lambda v: round(v, 1)  # noqa: E731
    return {"all": [r3(v) for v in allb], "first_layer": [r3(v) for v in firstb], "z_max": r3(zmax),
            "first_layer_z": first_z, "in_exclusion": in_exclusion, "first_segs": first_segs}


def margins(b: list[float]) -> dict:
    return {"left": round(b[0], 1), "right": round(BED[0] - b[2], 1), "front": round(b[1], 1),
            "back": round(BED[1] - b[3], 1)}


def warnings_of(slice_info: str) -> list[str]:
    out = []
    for tag in re.findall(r"<warning\b[^>]*>", slice_info):
        d = dict(re.findall(r'(\w+)="([^"]*)"', tag))
        out.append(f"{d.get('msg', '?')} (level {d.get('level', '?')}, code {d.get('error_code', '?')})")
    return out


def object_offset(z: zipfile.ZipFile) -> tuple[list[float], list[float]]:
    """(translation, rotation-scale diagonal) of the single build item; the object's vertex bbox
    min after the transform."""
    model = z.read("3D/3dmodel.model").decode()
    t = [float(v) for v in re.search(r'<item [^>]*transform="([^"]+)"', model).group(1).split()]
    obj = z.read("3D/Objects/object_1.model").decode()
    vs = re.findall(r'<vertex x="([-\d.e]+)" y="([-\d.e]+)" z="([-\d.e]+)"', obj)
    xs = [float(a) for a, _, _ in vs]
    ys = [float(b) for _, b, _ in vs]
    lin = t[:9]
    if any(abs(lin[i] - (1.0 if i in (0, 4, 8) else 0.0)) > 1e-6 for i in range(9)):
        raise SystemExit(f"plate object is rotated or scaled by the slicer: {lin}")
    return [min(xs) + t[9], min(ys) + t[10]], [max(xs) + t[9], max(ys) + t[10]]


def render(path: pathlib.Path, title: str, segs, labels, bounds, warn: list[str]) -> None:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.collections import LineCollection
    from matplotlib.patches import Rectangle

    fig, ax = plt.subplots(figsize=(10, 10.6), dpi=130)
    ax.add_patch(Rectangle((0, 0), BED[0], BED[1], fill=False, lw=1.5, ec="k"))
    ax.add_patch(Rectangle((EXCLUDE[0][0], EXCLUDE[1][0]), EXCLUDE[0][1], EXCLUDE[1][1],
                           fc="#f4b6b6", ec="#c00", lw=1, hatch="//", alpha=0.6))
    ax.text(9, 14, "excl.", ha="center", va="center", fontsize=7, color="#900")
    ax.add_collection(LineCollection([((a, b), (c, d)) for a, b, c, d in segs], lw=0.4,
                                     colors="#1f5fa8"))
    b = bounds
    ax.add_patch(Rectangle((b[0], b[1]), b[2] - b[0], b[3] - b[1], fill=False, ls="--", ec="#888",
                           lw=0.8))
    for x, y, text, w, d in labels:
        narrow = w < 16 and d > w  # parts narrower than their label: label turned along the part
        ax.text(x, y, text.replace("\n", " ") if narrow else text, ha="center", va="center",
                fontsize=5.6 if narrow else 6.2, color="#111", rotation=90 if narrow else 0,
                bbox={"boxstyle": "round,pad=0.15", "fc": "white", "ec": "none", "alpha": 0.75})
    m = margins(b)
    ax.set_title(f"{title}\nfirst layer, P1S bed 256 x 256 mm; extrusion margins L {m['left']} "
                 f"R {m['right']} F {m['front']} B {m['back']} mm"
                 + (f"\nslicer warnings: {'; '.join(warn)}" if warn else "\nslicer warnings: none"),
                 fontsize=9)
    ax.set_xlim(-5, BED[0] + 5)
    ax.set_ylim(-5, BED[1] + 5)
    ax.set_aspect("equal")
    ax.set_xlabel("X (mm)")
    ax.set_ylabel("Y (mm, front at the bottom)")
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)


def short_label(name: str) -> str:
    cid, _, part = name.partition("__")
    return f"{cid}\n{part}" if part else cid


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--build", default="build/coupons")
    ap.add_argument("--pack", type=float, default=225.0, help="packing square for the plates, mm")
    ap.add_argument("--copy-to", default="", help="also copy the plates and manifest here")
    ap.add_argument("--reuse", action="store_true", help="do not slice again; use t1-p1s/slice.json")
    a = ap.parse_args()

    from biogripper.compiler.cad import coupons_cli
    from biogripper.compiler.slice.slice_sh import load_materials

    build = pathlib.Path(a.build)
    h2d = load_materials("hardware/print-profiles/materials.yaml")["tpu95a"]["overrides"]
    p1s = load_materials(MATERIALS)["tpu95a"]["overrides"]
    if h2d != p1s:
        raise SystemExit("the P1S tpu95a overrides differ from the H2D entry")
    src = json.loads((build / "t1" / "compile.json").read_text())
    keep = [p for p in src["parts"] if p["material"] == "tpu95a" and p["name"].split("__")[0] not in DROP]
    dropped = [p["name"] for p in src["parts"] if p["name"].split("__")[0] in DROP]
    work = build / "t1-p1s"
    work.mkdir(parents=True, exist_ok=True)
    mass = round(sum(float(p.get("mass_g") or 0.0) for p in keep), 1)
    (work / "compile.json").write_text(json.dumps({**src, "design_id": "coupons-t1-p1s", "parts": keep,
                                                   **({"mass_g": mass} if "mass_g" in src else {})},
                                                  indent=2) + "\n")
    coupons_cli.PLATE_ROW_MM = a.pack  # slice_group and plate_contents read the module global
    if a.reuse:
        sr = json.loads((work / "slice.json").read_text())
        dfm = json.loads((work / "dfm.json").read_text())
    else:
        r = coupons_cli.slice_group(work / "compile.json", MATERIALS)
        sr, dfm = r["slice"], r["dfm"]
    if sr["status"] != "ok":
        raise SystemExit(f"slice {sr['status']}: {sr['reason']}")
    contents = coupons_cli.plate_contents(work / "compile.json", sr)

    man = yaml.safe_load((ROOT / "hardware/calibration/coupon-plates/manifest.yaml").read_text())
    did = {cid: c.get("design_id") for cid, c in man["coupons"].items()}
    did["ll_carrier"] = (man.get("link_carrier") or {}).get("design_id")

    out_dir = build / "tranche-1-p1s"
    out_dir.mkdir(parents=True, exist_ok=True)
    for old in out_dir.glob("t1-p1s-*.gcode.3mf"):
        old.unlink()
    RENDERS.mkdir(parents=True, exist_ok=True)
    rows = []
    plates = sorted(sr["per_plate"], key=lambda p: plate_order(p["plate"]))
    for n, p in enumerate(plates, start=1):
        tag = p["plate"]
        fname = f"t1-p1s-{n:02d}-{tag}.gcode.3mf"
        dst = out_dir / fname
        shutil.copyfile(p["file"], dst)
        z = zipfile.ZipFile(dst)
        info = z.read("Metadata/slice_info.config").decode()
        ps = json.loads(z.read("Metadata/project_settings.config").decode())
        gb = gcode_bounds(z.read("Metadata/plate_1.gcode").decode())
        names = contents[tag]
        if len(names) != p["parts"]:
            raise SystemExit(f"{tag}: packing replay {len(names)} parts, slicer wrapper {p['parts']}")
        # part labels: packed positions moved by the slicer's placement of the combined object
        import trimesh

        from biogripper.compiler.slice.slice_sh import layout_plates

        meshes = []
        for nm in names:
            mm = trimesh.load(work / "slice" / f"{nm}.stl", force="mesh")
            mm.metadata["part"] = nm
            meshes.append(mm)
        placed = next(pl for pl in layout_plates(meshes, xy=(a.pack, a.pack))
                      if [m.metadata.get("part") for m in pl] == names)
        lo_bed, hi_bed = object_offset(z)
        comb = trimesh.util.concatenate(placed)
        dx, dy = lo_bed[0] - comb.bounds[0][0], lo_bed[1] - comb.bounds[0][1]
        if abs((hi_bed[0] - lo_bed[0]) - comb.extents[0]) > 0.05 or abs((hi_bed[1] - lo_bed[1]) - comb.extents[1]) > 0.05:
            raise SystemExit(f"{tag}: slicer object extents differ from the packed plate")
        labels = []
        contact = []
        for m in placed:
            c = m.bounds.mean(axis=0)
            labels.append((c[0] + dx, c[1] + dy, short_label(m.metadata["part"]),
                           float(m.extents[0]), float(m.extents[1])))
            down = (m.face_normals[:, 2] < -0.99) & (m.triangles_center[:, 2] < m.bounds[0][2] + 0.05)
            contact.append((m.metadata["part"], round(float(m.area_faces[down].sum()), 1),
                            round(float(m.extents[2]), 1)))
        warn = warnings_of(info)
        png = RENDERS / f"t1-p1s-{n:02d}-{tag}.png"
        render(png, fname, gb["first_segs"], labels, gb["all"], warn)
        by_coupon: dict[str, list[str]] = {}
        for nm in names:
            cid, _, part = nm.partition("__")
            if not part:
                cid, part = "fixtures", nm
            by_coupon.setdefault(cid, []).append(part)
        secs = round(p["time_s"])
        rows.append({
            "order": n, "file": fname, "plate": tag,
            "sha256": hashlib.sha256(dst.read_bytes()).hexdigest(),
            "material": "TPU 95A (Generic TPU profile, 240 C, 3.2 mm3/s)",
            "printer": ps.get("printer_settings_id"), "process": ps.get("print_settings_id"),
            "filament": (ps.get("filament_settings_id") or [None])[0],
            "bed": ps.get("curr_bed_type"),
            "layer_height_mm": float(ps.get("layer_height")),
            "first_layer_mm": float(ps.get("initial_layer_print_height")),
            "infill": ps.get("sparse_infill_density"),
            "time_s": secs, "time": f"{secs // 3600}:{secs % 3600 // 60:02d}",
            "grams": round(p["grams"], 2), "support_used": bool(p.get("support_used")),
            "parts": len(names),
            "coupons": [{"id": cid, **({"design_id": did[cid]} if did.get(cid) else {}), "parts": v}
                        for cid, v in by_coupon.items()],
            "footprint_mm": {"extrusion_xy": [round(gb["all"][2] - gb["all"][0], 1),
                                              round(gb["all"][3] - gb["all"][1], 1)],
                             "extrusion_bounds": gb["all"], "first_layer_bounds": gb["first_layer"],
                             "packed_parts_xy": [round(float(comb.extents[0]), 1), round(float(comb.extents[1]), 1)],
                             "height": gb["z_max"]},
            "bed_margins_mm": margins(gb["all"]),
            "exclusion_zone_clear": gb["in_exclusion"] == 0,
            "slicer_outside_flag": 'key="outside" value="true"' in info,
            "slicer_warnings": warn,
            "min_first_layer_contact": sorted(contact, key=lambda t: t[1])[:3],
            "render": str(png.relative_to(ROOT)),
        })
        print(f"{n:02d} {tag}: {len(names)} parts, {rows[-1]['time']}, {p['grams']:.2f} g, "
              f"bounds {gb['all']}, margins {margins(gb['all'])}, excl {gb['in_exclusion']}, warn {warn}")
    tot_s = sum(r["time_s"] for r in rows)
    doc = {
        "generated_by": "uv run python scripts/coupons_p1s.py",
        "decision": DECISION,
        "approval": "Raman, #request 2026-11-17 12:06 (thread ts 1794913538.542929): \"approved, P1S, drop\"",
        "print_class": "calibration",
        "printer": "p1s (hand-started from the USB stick by Raman; no camera workflow)",
        "materials": MATERIALS,
        "pack_mm": a.pack,
        "dropped": {"coupon": "mi_plain_reference", "parts": [n.split("__")[1] for n in dropped]},
        "dfm": {"status": dfm.get("status"), "reasons": dfm.get("reasons")},
        "totals": {"plates": len(rows), "time_s": tot_s, "time": f"{tot_s // 3600}:{tot_s % 3600 // 60:02d}",
                   "grams": round(sum(r["grams"] for r in rows), 1), "parts": sum(r["parts"] for r in rows)},
        "plates": rows,
    }
    text = ("# Generated by scripts/coupons_p1s.py; tranche-1 TPU 95A coupon plates for the P1S.\n"
            + yaml.safe_dump(json.loads(json.dumps(doc)), sort_keys=False, width=110))
    (out_dir / "manifest.yaml").write_text(text)
    COMMITTED.write_text(text)
    if a.copy_to:
        dest = pathlib.Path(a.copy_to)
        dest.mkdir(parents=True, exist_ok=True)
        for r in rows:
            shutil.copyfile(out_dir / r["file"], dest / r["file"])
        (dest / "manifest.yaml").write_text(text)
    print(f"total {doc['totals']}")


if __name__ == "__main__":
    main()
