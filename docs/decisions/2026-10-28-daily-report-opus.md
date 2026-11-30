# 2026-10-28: the daily report is written by Opus for a reader without context

Asked by Elias Nijs in `#general` on 2026-10-28 (thread 13:57 to 14:08 CET): the Qwen-written
daily reports in `#reports` are "horrible": the charts are unreadable, the language is too
specific, and the reader should be assumed to be missing context. He asked for Opus to write
them and for the token burn to stay in. Decided by the orchestrator the same afternoon; the
reporter's owner (Raman) was asked to switch off the 18:00 cron of the Qwen reporter
(`~/tools/slack-agents/reporter/report.ts`, crontab of the `biobricks` user); the orchestrator
does not edit that tool.

## Diagnosis of the Qwen reports (days 10 to 25)

- The evidence handed to Qwen was the orchestrator's raw transcript, the git log, the Slack
  traffic and two CSVs. It therefore narrated the orchestrator's day (hourly checks, commit
  ticks, an activity timeline) and never received a statement of what the project learned.
- The prompt set no audience beyond "the team" and let internal names through (descriptor
  edges, design hashes, bench names).
- Two TikZ plots were compulsory every day; the token chart's legend collided with itself and
  the activity timeline was mostly idle gaps.
- Four pages against a three-page cap, one weight for everything, and leftovers such as a
  printer table listing another user's job.
- `qwen3.8-flash-next` lists facts well and judges relevance poorly; it was asked to be both
  archivist and editor in one pass.

## Decision

From 2026-10-28 the daily report is produced by the orchestrator's pipeline:

1. `scripts/daily_report.py gather` collects the day's evidence into a work folder: the
   decision entries of the day, the orchestrator's own Slack posts and the humans' messages,
   the commits, the Research Plan's open requests and stage table, a token table per day since
   the project start (same counting as the old reporter, so the series is continuous), and the
   glossary `docs/research/daily/glossary.md`.
2. `scripts/daily_report.py chart` draws the token-burn figure with matplotlib (cumulative
   Claude and Qwen, daily bars, a dashed 14-day forecast from the seven-day average), with
   large labels and the key numbers in the caption; no hand-coded TikZ charts.
3. An Opus `writer` agent writes the text from the evidence and the writer brief
   (`scripts/daily_report/WRITER_BRIEF.md`): a half page for someone who missed the last two
   weeks first (what changed, why it matters, who is blocked on whom, what happens tomorrow),
   then short detail, then a "terms" footnote for any word the glossary has to explain. No
   design hashes, descriptor names or bench names in the body; file paths only in a
   provenance line.
4. `scripts/daily_report.py render` fills the fixed template `scripts/daily_report/template.html`
   (one self-contained HTML page: the house palette and heading block of
   `~/templates/daily-report/report.tex` translated to inline CSS, A4 print rules, the chart
   embedded) and prints `report.pdf` from that same page with headless Chrome, so the HTML and
   the PDF share one layout; it refuses more than two pages. Elias asked for the HTML page plus
   its PDF at 14:13; the first LaTeX plan was dropped before the tool was merged (78ca581).
5. The orchestrator reads the PDF, then posts the HTML and the PDF to `#reports` at about 18:30
   with a three-line headline, and archives both under `~/reports/`.

The same register applies to `#show-and-tell` from 2026-10-28 14:15 (Elias): the picture, one
plain paragraph on what it shows and why it matters, at most two or three numbers that carry the
point, and the file paths folded into one provenance line. The detailed numbers stay in the
decision entries.

Opus cost: one writer dispatch per day, expected 50k to 150k tokens, logged in
`experiments/usage.csv` with phase `daily-report`.

## What remains

- Raman switches off the Qwen cron; until then both reports appear and the new one is marked.
- The first Opus report is the one of 2026-10-28; Elias judges its language and the brief is
  tuned on his sentences.
- The old reporter's `tokens.csv` of 2026-10-27 is the continuity check for the new token
  table (tests in `tests/ops/`).

## Update 2026-11-03: a cron fallback, and the next gate

The orchestrator session was down from the evening of 2026-10-28 to 2026-11-03 15:20 CET, and no
report was posted for 29 October to 2 November (Elias asked on 2026-10-30). The report had depended
on the session's own wake-ups. From 2026-11-03 a system cron runs `scripts/daily_report_cron.py` at
18:45. It does nothing when `~/reports/<date>-biobricks-report.pdf` exists, which is the case when the
session posted. Otherwise it gathers, charts, runs the writer as headless Opus (`claude -p`, Read
and Write only), renders with one retry if the page runs over two pages, posts the HTML and the
PDF to `#reports` with the orchestrator's own bot token, archives, and logs a usage row. If a step
fails it posts a one-line warning in `#reports`, so a missing report is visible. Dry run on
2026-11-02: two pages after the retry, nothing posted.

Two fixes in the same change. The next gate in the facts and on the chart is the first gate without
a gate entry (`docs/decisions/*-gate-G<n>.md`, the name `/gate-review` writes; corrected 2026-11-04), so an overdue G0 shows as overdue instead of
the report naming G1. The chart's legend moved above the plot, where it no longer covers the curves
or the gate label.
