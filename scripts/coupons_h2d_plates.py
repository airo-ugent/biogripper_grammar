"""Per-plate checks, top views and manifests of the H2D coupon plates of tranches 2 and 3
(docs/decisions/2026-11-17-coupon-tranches-2-3-reslice-prebend.md).

Reads what `coupons_cli.slice_group` left in `<build>/<tranche>/` (slice.json, compile.json, the
oriented part STLs in `slice/` and the `plate-*.gcode.3mf`), and per plate: the extrusion bounds of
the G-code (moves after `MACHINE_START_GCODE_END`, arcs by their swept extremes; the helpers of
`scripts/coupons_p1s.py`) against the printable area of the plate's nozzle and the bed exclusion
area, both read from the 3mf's own `project_settings.config`; the slicer's warnings
(`slice_info.config`); a first-layer top view with the part names; and a manifest row with the
sha256. Nothing is sliced here and nothing talks to a printer.

    uv run python scripts/coupons_h2d_plates.py [--build build/coupons] [--tranches t2,t3] \
        [--copy-to <main checkout>/build/coupons]

Outputs: `<build>/<tranche>/manifest.yaml`, the renders
`hardware/calibration/coupon-plates/renders/<tranche>-h2d-<plate>.png` and the committed
`hardware/calibration/coupon-plates/tranches-2-3-h2d.yaml`. `--copy-to` copies each tranche's
plate files and manifest into `<dir>/<tranche>/` (only those files).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import re
import shutil
import sys
import zipfile

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import coupons_p1s as p1s  # gcode_bounds, warnings_of, short_label

MATERIALS = "hardware/print-profiles/materials.yaml"
RENDERS = ROOT / "hardware/calibration/coupon-plates/renders"
COMMITTED = ROOT / "hardware/calibration/coupon-plates/tranches-2-3-h2d.yaml"
DECISION = "docs/decisions/2026-11-17-coupon-tranches-2-3-reslice-prebend.md"
MAT_TEXT = {"pla": "PLA", "tpu95a": "TPU 95A", "petg": "PETG"}


def _pts(s: str) -> list[tuple[float, float]]:
    return [tuple(float(v) for v in p.split("x")) for p in s.split(",") if "x" in p]


def nozzle_area(ps: dict, extruder: int) -> tuple[float, float, float, float]:
    """(x0, y0, x1, y1) of the nozzle's printable area from `extruder_printable_area`
    (one polygon string per extruder), else `printable_area`."""
    areas = ps.get("extruder_printable_area") or []
    poly = _pts(areas[extruder - 1]) if len(areas) >= extruder else _pts(",".join(ps["printable_area"]))
    xs, ys = [p[0] for p in poly], [p[1] for p in poly]
    return min(xs), min(ys), max(xs), max(ys)


def exclusion_rect(ps: dict) -> tuple[tuple[float, float], tuple[float, float]] | None:
    pts = _pts(",".join(ps.get("bed_exclude_area") or []))
    if not pts:
        return None
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    return (min(xs), max(xs)), (min(ys), max(ys))


def object_transform(z: zipfile.ZipFile):
    """The single build item's 3MF transform as a function of object-local (x, y) to bed (x, y)
    (row-vector convention: x' = x m00 + y m10 + m30), the local vertex bbox, and the rotation in
    degrees. The slicer's arrange may turn a plate object by 90 deg (t2 plate-tpu95a-2 on 2026-11-17)."""
    import math

    model = z.read("3D/3dmodel.model").decode()
    t = [float(v) for v in re.search(r'<item [^>]*transform="([^"]+)"', model).group(1).split()]
    obj = z.read("3D/Objects/object_1.model").decode()
    vs = re.findall(r'<vertex x="([-\d.e]+)" y="([-\d.e]+)" z="([-\d.e]+)"', obj)
    xs = [float(a) for a, _, _ in vs]
    ys = [float(b) for _, b, _ in vs]
    if abs(t[8] - 1.0) > 1e-6 or abs(math.hypot(t[0], t[1]) - 1.0) > 1e-6:
        raise SystemExit(f"plate object is tilted or scaled by the slicer: {t[:9]}")

    def f(x: float, y: float) -> tuple[float, float]:
        return x * t[0] + y * t[3] + t[9], x * t[1] + y * t[4] + t[10]

    return f, (min(xs), min(ys), max(xs), max(ys)), round(math.degrees(math.atan2(t[1], t[0])), 3)


def render(path: pathlib.Path, title: str, bed: tuple, area: tuple, excl, segs, labels, b, warn,
           margins: dict) -> None:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.collections import LineCollection
    from matplotlib.patches import Rectangle

    fig, ax = plt.subplots(figsize=(11, 10.6), dpi=130)
    ax.add_patch(Rectangle((0, 0), bed[0], bed[1], fill=False, lw=1.5, ec="k"))
    ax.add_patch(Rectangle((area[0], area[1]), area[2] - area[0], area[3] - area[1], fill=False,
                           lw=1.0, ec="#2a8a2a", ls="-."))
    if excl:
        (x0, x1), (y0, y1) = excl
        ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fc="#f4b6b6", ec="#c00", lw=1, hatch="//",
                               alpha=0.6))
        ax.text((x0 + x1) / 2, (y0 + y1) / 2, "excl.", ha="center", va="center", fontsize=7, color="#900")
    ax.add_collection(LineCollection([((a, c), (d, e)) for a, c, d, e in segs], lw=0.4, colors="#1f5fa8"))
    ax.add_patch(Rectangle((b[0], b[1]), b[2] - b[0], b[3] - b[1], fill=False, ls="--", ec="#888", lw=0.8))
    for x, y, text, w, d in labels:
        narrow = w < 16 and d > w
        ax.text(x, y, text.replace("\n", " ") if narrow else text, ha="center", va="center",
                fontsize=4.6 if narrow else 5.2, color="#111", rotation=90 if narrow else 0,
                bbox={"boxstyle": "round,pad=0.12", "fc": "white", "ec": "none", "alpha": 0.7})
    ax.set_title(f"{title}\nfirst layer, H2D bed {bed[0]:.0f} x {bed[1]:.0f} mm, nozzle area (green) "
                 f"X {area[0]:.0f} to {area[2]:.0f}; extrusion margins to it L {margins['left']} "
                 f"R {margins['right']} F {margins['front']} B {margins['back']} mm"
                 + (f"\nslicer warnings: {'; '.join(warn)}" if warn else "\nslicer warnings: none"),
                 fontsize=8.5)
    ax.set_xlim(-5, bed[0] + 5)
    ax.set_ylim(-5, bed[1] + 5)
    ax.set_aspect("equal")
    ax.set_xlabel("X (mm)")
    ax.set_ylabel("Y (mm, front at the bottom)")
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--build", default="build/coupons")
    ap.add_argument("--tranches", default="t2,t3")
    ap.add_argument("--copy-to", default="")
    a = ap.parse_args()

    import trimesh

    from biogripper.compiler.cad import coupons_cli
    from biogripper.compiler.slice.slice_sh import layout_plates, load_materials

    mats = load_materials(MATERIALS)
    man = yaml.safe_load((ROOT / "hardware/calibration/coupon-plates/manifest.yaml").read_text())
    did = {cid: c.get("design_id") for cid, c in man["coupons"].items()}
    did["nail_carrier"] = (man.get("carrier") or {}).get("design_id")
    build = pathlib.Path(a.build)
    RENDERS.mkdir(parents=True, exist_ok=True)
    committed = {"generated_by": "uv run python scripts/coupons_h2d_plates.py", "decision": DECISION,
                 "print_class": "calibration", "status": "draft: print approval not yet asked",
                 "printer": "h2d", "materials": MATERIALS, "pack_mm": coupons_cli.PLATE_ROW_MM,
                 "tranches": {}}
    for t in a.tranches.split(","):
        g = build / t
        sr = json.loads((g / "slice.json").read_text())
        dfm = json.loads((g / "dfm.json").read_text())
        contents = coupons_cli.plate_contents(g / "compile.json", sr)
        rows = []
        for p in sorted(sr["per_plate"], key=lambda p: ({"pla": 0, "tpu95a": 1, "petg": 2}[p["material"]], p["plate"])):
            tag = p["plate"]
            f = pathlib.Path(p["file"])
            z = zipfile.ZipFile(f)
            info = z.read("Metadata/slice_info.config").decode()
            ps = json.loads(z.read("Metadata/project_settings.config").decode())
            ext = int(mats[p["material"]]["EXTRUDER"])
            area = nozzle_area(ps, ext)
            excl = exclusion_rect(ps)
            p1s.EXCLUDE = excl if excl else ((0.0, 0.0), (0.0, 0.0))
            gb = p1s.gcode_bounds(z.read("Metadata/plate_1.gcode").decode())
            b = gb["all"]
            bed_poly = _pts(",".join(ps["printable_area"]))
            bed = (max(x for x, _ in bed_poly), max(y for _, y in bed_poly))
            margins = {"left": round(b[0] - area[0], 1), "right": round(area[2] - b[2], 1),
                       "front": round(b[1] - area[1], 1), "back": round(area[3] - b[3], 1)}
            names = contents[tag]
            if len(names) != p["parts"]:
                raise SystemExit(f"{t} {tag}: packing replay {len(names)} parts, slicer wrapper {p['parts']}")
            meshes = []
            for nm in names:
                mm = trimesh.load(g / "slice" / f"{nm}.stl", force="mesh")
                mm.metadata["part"] = nm
                meshes.append(mm)
            row_mm = coupons_cli.PLATE_ROW_MM
            placed = next(pl for pl in layout_plates(meshes, xy=(row_mm, row_mm))
                          if [m.metadata.get("part") for m in pl] == names)
            to_bed, lb, rot = object_transform(z)
            comb = trimesh.util.concatenate(placed)
            # object-local = packed - shift (the slicer keeps the packed layout, recentred)
            if abs((lb[2] - lb[0]) - comb.extents[0]) > 0.05 or abs((lb[3] - lb[1]) - comb.extents[1]) > 0.05:
                raise SystemExit(f"{t} {tag}: slicer object extents differ from the packed plate")
            sx, sy = comb.bounds[0][0] - lb[0], comb.bounds[0][1] - lb[1]
            turned = abs(abs(rot) - 90.0) < 1e-3
            labels, overlaps = [], []
            for m in placed:
                c = m.bounds.mean(axis=0)
                bx, by = to_bed(c[0] - sx, c[1] - sy)
                w, d = float(m.extents[0]), float(m.extents[1])
                labels.append((bx, by, p1s.short_label(m.metadata["part"]), *((d, w) if turned else (w, d))))
            boxes = [(m.metadata["part"], m.bounds[0][:2], m.bounds[1][:2]) for m in placed]
            for i in range(len(boxes)):
                for j in range(i + 1, len(boxes)):
                    (na, la, ha), (nb, lb, hb) = boxes[i], boxes[j]
                    if (la < hb - 1e-6).all() and (lb < ha - 1e-6).all():
                        overlaps.append([na, nb])
            warn = p1s.warnings_of(info)
            png = RENDERS / f"{t}-h2d-{tag}.png"
            render(png, f"{t}/{f.name} ({MAT_TEXT[p['material']]})", bed, area, excl, gb["first_segs"],
                   labels, b, warn, margins)
            by_coupon: dict[str, list[str]] = {}
            for nm in names:
                cid, _, part = nm.partition("__")
                if not part:
                    cid, part = "fixtures", nm
                by_coupon.setdefault(cid, []).append(part)
            secs = round(p["time_s"])
            rows.append({
                "file": f"{t}/{f.name}", "plate": tag, "sha256": hashlib.sha256(f.read_bytes()).hexdigest(),
                "material": MAT_TEXT[p["material"]], "nozzle": "left" if ext == 1 else "right",
                "printer": ps.get("printer_settings_id"), "process": ps.get("print_settings_id"),
                "filament": (ps.get("filament_settings_id") or [None])[0], "bed": ps.get("curr_bed_type"),
                "layer_height_mm": float(ps.get("layer_height")),
                "infill": ps.get("sparse_infill_density"),
                "time_s": secs, "time": f"{secs // 3600}:{secs % 3600 // 60:02d}",
                "grams": round(p["grams"], 2), "support_used": bool(p.get("support_used")),
                "parts": len(names),
                "coupons": [{"id": cid, **({"design_id": did[cid]} if did.get(cid) else {}), "parts": v}
                            for cid, v in by_coupon.items()],
                "footprint_mm": {"extrusion_xy": [round(b[2] - b[0], 1), round(b[3] - b[1], 1)],
                                 "extrusion_bounds": b, "first_layer_bounds": gb["first_layer"],
                                 "height": gb["z_max"]},
                "slicer_rotation_deg": rot,
                "nozzle_area_mm": list(area),
                "margins_to_nozzle_area_mm": margins,
                "exclusion_area": [list(excl[0]), list(excl[1])] if excl else None,
                "exclusion_zone_clear": gb["in_exclusion"] == 0,
                "slicer_outside_flag": 'key="outside" value="true"' in info,
                "slicer_warnings": warn,
                "packed_bbox_overlaps": overlaps,
                "render": str(png.relative_to(ROOT)),
            })
            print(f"{t} {tag}: {len(names)} parts, {rows[-1]['time']}, {p['grams']:.2f} g, bounds {b}, "
                  f"area {area}, margins {margins}, excl {excl} pts {gb['in_exclusion']}, overlaps "
                  f"{len(overlaps)}, warn {warn}", flush=True)
        tot = sum(r["time_s"] for r in rows)
        doc = {"tranche": t, "plates": rows, "dfm": {"status": dfm.get("status"), "reasons": dfm.get("reasons")},
               "totals": {"plates": len(rows), "time_s": tot, "time": f"{tot // 3600}:{tot % 3600 // 60:02d}",
                          "grams": round(sum(r["grams"] for r in rows), 1),
                          "parts": sum(r["parts"] for r in rows)}}
        committed["tranches"][t] = doc
        text = (f"# Generated by scripts/coupons_h2d_plates.py; tranche {t} H2D coupon plates (draft).\n"
                + yaml.safe_dump(json.loads(json.dumps({k: committed[k] for k in committed if k != "tranches"}
                                                       | doc)), sort_keys=False, width=110))
        (g / "manifest.yaml").write_text(text)
        if a.copy_to:
            dest = pathlib.Path(a.copy_to) / t
            dest.mkdir(parents=True, exist_ok=True)
            for r in rows:
                shutil.copyfile(build / r["file"], dest / pathlib.Path(r["file"]).name)
            (dest / "manifest.yaml").write_text(text)
        print(t, doc["totals"], flush=True)
    COMMITTED.write_text("# Generated by scripts/coupons_h2d_plates.py; tranches 2 and 3, H2D coupon plates "
                         "(draft, not yet approved).\n"
                         + yaml.safe_dump(json.loads(json.dumps(committed)), sort_keys=False, width=110))


if __name__ == "__main__":
    main()
