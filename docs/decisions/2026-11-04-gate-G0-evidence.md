# 2026-11-04: gate G0, evidence before the review (draft, no decision)

Orchestrator, Wednesday 2026-11-04 morning, per `/gate-review G0` steps 1 and 2. This file is the
evidence list and what is missing. It is not the gate entry: the go/no-go is Francis's and goes
into `docs/decisions/<date>-gate-G0.md` after his answer in `#request` (skill step 4). The gate was
due 2026-10-31; the review did not happen because the orchestrator session was down from
2026-10-28 19:42 to 2026-11-03 15:20. A new date was asked of Francis on 2026-11-03
(`#request` ts 1793715955.531089; Thursday 5 or Friday 6 November proposed), no answer yet.

## Evidence per G0 need (CLAUDE.md gate table, skill evidence list)

| G0 need | Evidence | Status |
|---|---|---|
| vLLM, qwen-task, throughput figure | `docs/decisions/2026-10-14-qwen-serving.md` (121.5 tok/s single stream, 1,303.2 tok/s at 32 streams); `experiments/usage.csv` qwen-task rows; `tests/test_qwen_api.py` | met with a caveat: one bench per level; second bench 92.8 / 750.0 at 24 streams; both predate the 2026-10-20 container restart and the 8084 to 8085 admission proxy. Rerun through the proxy on 2026-11-04 14:01 at the daytime cap of 3 streams (`biogripper qwen bench --streams 1,3`, row in `experiments/usage.csv`): 82.2 tok/s single stream, 144.1 tok/s aggregate at 3 streams, with the Slack bots and other users live; the 24-stream figure needs a night run (attempted 2026-11-04 20:11: the proxy returned 502 "upstream: All connection attempts failed", GPUs near empty; asked in `#request`). Qwen was back by 21:11; night rerun through the proxy (`biogripper qwen bench --streams 1,8,24`, 256 output tokens per stream, row in `experiments/usage.csv`): 126.5 tok/s single stream, 350.3 aggregate at 8, 967.0 aggregate at 24 streams, against 1,303.2 at 32 and 750.0 at 24 before the proxy |
| Operations: Slack bots, Research Plan, tracker | `docs/kit/operations.md`, `biogripper/ops/`, `tests/ops/`; `docs/research-plan.md` and `docs/tasks.xlsx` updated 2026-11-03; daily report by Opus from 2026-10-28 (`docs/decisions/2026-10-28-daily-report-opus.md`) with the 18:45 cron fallback `scripts/daily_report_cron.py` | met with a caveat: five daily reports and all loop work missed during the outage. The Qwen reporter's 18:00 cron line is commented out (`crontab -l`, comment "disabled 2026-10-28 (Elias, #general)"), but `docs/kit/operations.md` still describes it as running. The fallback has skipped once in its real slot (2026-11-03 18:45, `~/.cache/daily-report/cron.log`) and passed one dry run; its posting path has not run live. The investigator bot was down after the outage (no `inv` tmux session) and was restarted on 2026-11-04 14:01 with `~/tools/slack-agents/start-bots.sh` (socket mode connected) |
| Sim back-end decision with the arm scene | `docs/decisions/2026-10-14-sim-backend.md` (MuJoCo, four scenes, UR5e scene 1.32 s per candidate, Raman confirmed) | met |
| Grammar v0 with the wrist and Dynamixel bricks | `grammar/bricks/wrist.yaml` (available), `dxl_joint.yaml`, `dxl_wrist.yaml` (pending_drawing); `tests/cad/test_templates.py`, `tests/mjcf/test_build_mjcf.py` | met with a caveat: Dynamixel dimensions are datasheet values. The bench finger now uses an AX-12A (`hardware/servos.yaml`, added 2026-11-03), a departure from the XL330 fixed in `docs/decisions/2026-10-14-servo-choice.md` and named in plan Task 17; the 2026-11-03 entry argues availability only (the lab's servo), so Francis is asked to accept the AX-12A for the bench finger. The centre-screw head and `horn_proud_mm` are ESTIMATES pending Raman's calliper checks. The spec's four segment families are not shown here |
| Compiler to STL and MJCF | `tests/fixtures/first_finger_cfd08e0de7ef.json`, `tests/cad/data/first_finger_v3_ac1f4f7a1a4c.json`, v3 numbers in `docs/decisions/2026-11-03-vertebra-chain-integrity.md` (the `build/` folders are git-ignored); `tests/cad/`, `tests/mjcf/`; full suite at merge ebd182f: 2,447 passed, 7 skipped, 2 xfailed (`docs/research/2026-11-03-pytest-full.txt`); at cb01373 (2026-11-04): 2,458 passed, 7 skipped, 2 xfailed (`docs/research/2026-11-04-pytest-full.txt`), without `BIOGRIPPER_REQUIRE_KEYS=1`, so the live vLLM tests were among the skips | met with a caveat: the one-piece chain's bridge stiffness is not yet in the MJCF; `chain: one_piece` is `drawn: false`, so the search does not sample it |
| Grammar-compiled vertebral finger printed through the bambu workflow, confirmed and curling | v2 printed and confirmed: `hardware/prints/2026-10-15-a.yaml` (PLA, Raman 2026-10-16 11:38), `hardware/prints/2026-10-16-a.yaml` (TPU chain, Raman 14:43). Assembly by Raman 2026-10-30 (`#general` ts 1793377534.452129): the segments fell apart, the spool did not fit the AX-12A. Redesign v3 `ac1f4f7a1a4c` (one-piece TPU chain, AX-12A spool) merged ebd182f, print approval asked (`#request` ts 1793718792.114739) | **not met**: no curl on the bench; `inspection: []` in both print logs; `hardware/calibration/first-print.md` does not exist; v3 not printed (approval, Raman's two calliper checks, and the H2D: `bambu status h2d` on 2026-11-04 07:48 gave "LAN MQTT failed" and "sent no status report over cloud"); `hardware/prints/2026-10-16-a.yaml` still reads `confirmed_ok` with `defects: []` and does not record the assembly failure; v3 assembly guide `hardware/assembly/first-finger-ac1f4f7a1a4c.md` (2026-11-04) |
| Scouting batch 1 (at least 40 verified cards) and the promotion list | `experiments/scout/batch-01/ranked.csv` (700 cards), `docs/decisions/2026-10-14-promotions-batch-01.md` (Francis no objection); batches 2 to 4 since | met with a caveat: "verified" means the reference resolves, not that the card matches its paper |

## The eleven pre-review items (`docs/research/2026-10-19-g0-prereview.md`)

| # | Item | Status | Evidence |
|---|---|---|---|
| 1 | Calliper inspection in both print logs | open | `hardware/prints/2026-10-15-a.yaml:18`, `2026-10-16-a.yaml:19` still `inspection: []`; the v2 parts are now superseded by v3, so the inspection moves to the v3 print |
| 2 | `hardware/calibration/first-print.md` | open | waits for the bench curl |
| 3 | Bench-matched sim curl in a committed file | done for v2 and, since 2026-11-04 (merge cb01373), for v3 | `experiments/calibration/first-finger-sim-curl.md` (v2, XL330); `experiments/calibration/first-finger-v3-sim-curl.md` and `.csv` (ac1f4f7a1a4c, AX-12A, 11.5 mm drum, Torque Limit 205 = 26.1 N, bridge stiffness in the MJCF): strip as spring 109.2 deg at 50 %, 216.3 deg at 100 %; strip as tension member stalls at 20 % with one proximal joint bent; figure `docs/decisions/fig/2026-11-04-first-finger-v3-sim-curl.png` |
| 4 | Provenance of cfd08e0de7ef | done | `tests/fixtures/first_finger_cfd08e0de7ef.json` parent `a460bbd39fbb` |
| 5 | Research Plan brought up to date | partly fixed 2026-11-04 (risks, print row, a note under the 2026-10-20 heading); a full refresh of the state section is still open | the G0 row was corrected on 2026-11-04, but the state headings still read 2026-10-20, the print row does not mention the 2026-10-30 assembly or the one-piece chain and calls the 2026-10-16 loop compile "v3", and the risks still give the 2026-10-31 date |
| 6 | `link_loop` curator entry or `template` | done | `grammar/bricks/link_loop.yaml:9` status `template` |
| 7 | `confirmed_by` restricted, snapshots and inspection required | snapshots enforced by role since 2026-11-04 (`docs/decisions/2026-11-04-print-log-snapshot-roles.md`); inspection still reported, not required (reason in that entry); was: half done | `biogripper/ops/prints.py:32-37` enforces the approver; snapshots and inspection are only reported by `pending()` (`:41-54`), not required, and the snapshot check counts paths without checking which shots they are; both v2 logs pass with `inspection: []` |
| 8 | Assembly guide pin contradiction | done (v2); v3 needs its own guide | `hardware/assembly/first-finger-cfd08e0de7ef.md` |
| 9 | Full suite with `BIOGRIPPER_REQUIRE_KEYS=1` | done 2026-10-21, to repeat before the review | `docs/research/2026-10-21-pytest-full.txt` (1,847 passed); last full suite `docs/research/2026-11-03-pytest-full.txt` (2,447 passed) without the key flag |
| 10 | Tracker current, reporter posting | done, changed | tracker 2026-11-03; the reporter is now the Opus daily report plus the cron fallback, whose posting path is untested (see operations above) |
| 11 | Gate entry after Francis's answer | open | this file is its evidence draft |

## Missing before a go

1. The printer: the H2D answers neither on the LAN nor in the cloud (2026-11-04 07:48). This also
   blocks the G1 coupons, whose tranche-1 approval has been open since 2026-10-20.
2. The v3 finger printed (TPU plate on approval; PLA plate after Raman's horn checks), confirmed in
   `#request`, logged with calliper inspection under `hardware/prints/` (assembly guide written 2026-11-04).
3. The bench curl filmed beside the v3 simulated reference curl (done 2026-11-04,
   `experiments/calibration/first-finger-v3-sim-curl.md`) and written to `hardware/calibration/first-print.md`.
4. Francis's acceptance of the AX-12A for the bench finger (departure from the 2026-10-14 servo
   decision).
5. The full suite with `BIOGRIPPER_REQUIRE_KEYS=1` on the current main, and the print-log check
   requiring snapshots and inspection rather than reporting them.

What a v3 curl would and would not show: it tests the compile, print and curl pipeline. It does
not test the brick the search builds with, since `chain: one_piece` is not sampled and the
sampled default `chain: loops` depends on `link_loop`, a `template` the 2026-11-03 entry found to
resist the curl. That is a library-v1 risk whichever way G0 goes.

The spec (section 10) and `/gate-review` know go or no-go, fallbacks and scope cuts. A no-go with
a new date is the plain outcome. If Francis prefers to let G1 work continue, that needs to be
written as a go with a named carried item, a deadline, and the consequence of missing it (no-go
then, scope cuts in the section 10 order). The choice is his.

## Next

- Summary to Francis in `#request`, in the G0 thread.

## Reviewer read (2026-11-04)

Reviewer (Opus, read-only), dispatched 07:46, returned 07:50. Verdict: six of seven G0 needs
met with caveats; the printed, confirmed, curling finger not met. Its nine must-fix items are
applied above: item 7 half done; item 3 open for v3; the test count given a file; the reporter
and fallback claims cited and the untested posting path named; the H2D status re-checked; `build/`
paths replaced with tracked files; item 5 reopened; the AX-12A departure named; the conditional
option reframed against spec section 10, with what a v3 curl proves. Should-fix items folded in:
the throughput rerun through the proxy, the v2 print log's missing defect, the decision-entry
file name (`2026-10-28-daily-report-opus.md`, corrected), the investigator, the caveats on rows 1
and 7. Its summary for Francis, verbatim:

> Six of the seven G0 needs are in place with small caveats. The one that matters is not met.
> The first printed finger came apart when Raman assembled it on 30 October, and its spool did
> not fit the lab's AX-12A servo. A redesign that prints the whole chain as one flexible TPU part
> is ready but not printed. Nobody has confirmed the printer works again since it went offline
> on 20 October. The simulated curl we would compare against was made for the old finger and the
> old servo. The draft marks several items done that are partly done: the print-log check
> reports a missing calliper inspection but does not block it, and the Research Plan still reads
> as of 20 October. A "conditional go" is not a gate outcome the spec defines. If you choose it,
> it needs a deadline and a fallback. A good curl of the new chain would also only show that the
> build pipeline works: the search does not use the one-piece chain, and the chain it does use
> has an assembly problem that is still open.
