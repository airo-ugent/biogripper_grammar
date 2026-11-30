---
name: print-queue
description: "Turn the approved shortlist into print jobs, assembly guides and a queue table, and print it through the bambu tools under the print workflow (approval, camera monitoring, removal notice and human confirmation in #request, inspection log). Refuses to run without experiments/shortlist-approved.md, a readiness pass and a finger proof per design. Usage /print-queue experiments/shortlist-approved.md"
---
# Print queue

Preconditions: `experiments/shortlist-approved.md` exists, written by Francis, listing the
design_ids; every listed design has `readiness: pass` in `agent-results.csv` and an entry in
`experiments/finger-proofs.md`. Without any of the three, stop and say which is missing.
Calibration, finger-proof and first-print jobs do not use this skill; they follow the print
workflow below (step 3 onward) with the `#request` approval only and their print class in the
log.

Printer: the H2D (LAN Only and Developer Mode; AMS feeds the right nozzle, the external spool
the left). The P1S is status only. Read `~/.config/bambu/NOTES.md` and run `bambu list` first
every time; follow the `bambu` skill's safety rules. Never print, copy or post the printer
credentials.

1. For each approved design_id: `uv run biogripper compile <design.json> --root build/print`
   (restricted designs land in `assets/restricted/out/` automatically), then
   `uv run biogripper slice build/print/<id>/compile.json` (wraps
   `~/tools/bambu-agent/scripts/slice.sh` with the material mapping in
   `hardware/print-profiles/`; writes one `plate-<material>.gcode.3mf` per material), then
   `uv run biogripper readiness build/print/<id>/compile.json --slice --dfm --sim --guide`
   again on the print build; a `fail` here stops that design and goes to Francis in `#request`.
2. Qwen job `assembly-guide` from the BOM and part list writes
   `hardware/assembly/<design_id>.md` (parts, pins, inserts, tendon routing, pretension,
   servos and cable routing, wrist tendons if present, an "as built" section left empty). A
   guide with an `unknown` step fails readiness rule 7; fix the template data, not the guide
   text.
3. Print workflow, one plate at a time:
   1. Approval: post in `#request` the printer, plate file, design_id, material and nozzle
      (TPU from the external spool on the left nozzle; PLA and PETG from the AMS), slicer time
      and grams, and the print class (trial, calibration, finger proof, first print). Wait for
      Raman, Francis or Elias to approve. No restricted render goes with the request.
   2. `bambu status h2d --json`: pick the AMS slot whose `type` matches the sliced filament.
   3. `bambu snapshot h2d`, read the image: the plate must be empty. Say so in the thread.
   4. `bambu print h2d <plate.gcode.3mf> --ams-map <slot> --confirm-plate-clear` (or
      `--no-ams` for the external spool). Never `--calibrate` unless asked: it is the
      printer's vibration and flow calibration, not a print class.
   5. At `layer_num` 3 or later: `bambu snapshot h2d`; a part must be visible under the
      nozzle. An empty plate means printing in the air: `bambu pause h2d` and post to
      `#request`.
   6. `bambu wait h2d --interval 30 --snapshot` in the background; judge the snapshots it
      returns (spaghetti, detachment, layer shift, stringing on TPU). On a failure:
      `bambu pause h2d`, post the snapshot and the reason to `#request`, wait for a human.
   7. On `FINISH`: post the final snapshot to `#request` with a removal notice and a request to
      confirm the print as successful. The part counts as printed only after that
      confirmation.
   8. Inspection: ask the person who removes it for the key dimensions with callipers (pin
      holes, tendon channels, walls, servo pocket) and visible defects; write
      `hardware/prints/<job>.yaml` (job id, date, printer, plate file, design_id, part names,
      material, print class, slicer time and grams, actual time and grams, approver,
      confirmer, measured dimensions against CAD, defects, snapshot paths).
4. Maintain `experiments/print-queue.csv`: part, design_id, material, predicted time, grams
   and support, actual time and grams, status (queued, approved, printing, done, confirmed,
   failed, reprinted), print-log path. Print one spare segment set per design.
5. After every plate, commit the queue file and the print log. Non-restricted snapshots of
   finished parts may go to `#show-and-tell`.

Rules: one plate per material; soft and hard parts stay separate plates (bolted kit
convention); never print unattended overnight unless a human agreed in `#request`; GPU jobs
are not part of this skill.
