# Hardware

`print-profiles/` (the material mapping that `biogripper slice` hands to
`~/tools/bambu-agent/scripts/slice.sh`: printer, process, filament and nozzle per material for
TPU 95A, PETG and PLA on the H2D; all three on the right nozzle from the AMS, TPU 95A
provisionally until request 6 is decided, see `print-profiles/README.md`), `prints/` (one `<job>.yaml` per print: design_id, parts, material,
print class, approver, the human confirmation, measured key dimensions against CAD, defects,
snapshot paths), `interfaces/` (iso50, rm49, rq85_finger, dg2f_tip notes with sources and
"verified on hardware" lines), `calibration/` (coupons, three elites per family from the
per-brick archives plus the fixed coupons, the wiping coupon and the media models, UR press
protocol, measurements, fitted `params.yaml`, fidelity report, first print), `fixtures/`
(`fixtures.yaml`: tile, corner, pipe cradle, bowl ring, brush station, camera mount, the
instruments and media, the fixture plate, with the digital-twin values; `procurement.md`;
trial logistics in `README.md`; as built from Task 26), `servos.yaml` (stall torque, mass, body and horn dimensions per
Dynamixel model, for the readiness servo margin and the `dxl_joint` and `dxl_wrist` bricks),
`bom.md`, `assembly/` (generated guides per design, servo setup, DG-2F power, Realman hand).

Printing goes only through the `bambu` skill and CLI (`~/tools/bambu-agent`) under the print
workflow in `docs/kit/printing.md`; printer configuration lives in
`~/.config/bambu/`, never in this repo.

Starting point for the TPU 95A, PETG and PLA profiles: the settings Seppe Nijs used on the P1S,
extracted from his Bambu Studio projects into `assets/nijs/p5/print-settings/` (plan Task 13
adapts them to the H2D).
