"""Task tracker `docs/tasks.xlsx` (plan Task 4b; conventions in `docs/kit/operations.md`).

Three sheets: Tasks, Gates, Requests. The tracker only writes cell values into the existing
layout (headers, widths, freeze panes stay as they are); new rows copy the style of the row
above them.
"""

import re
from copy import copy
from datetime import date, datetime
from pathlib import Path

import openpyxl
from openpyxl.styles import Alignment, Font

TASK_COLUMNS = ["ID", "Title", "Phase", "Gate", "Due", "Owner", "Agents and jobs", "Status",
                "Progress notes", "Blocked by", "Last update"]
GATE_COLUMNS = ["Gate", "Date", "Needs", "Decision", "Decided by", "Decision file"]
REQUEST_COLUMNS = ["Opened", "Channel", "Request", "Asked of", "Status", "Answer", "Closed"]
SHEETS = {"Tasks": TASK_COLUMNS, "Gates": GATE_COLUMNS, "Requests": REQUEST_COLUMNS}
STATUSES = ("not started", "in progress", "blocked", "review", "done")
GATE_PHASE = {"G0": "1", "G1": "2", "G2": "3", "G3": "4", "G4": "5"}
DEFAULT_README = Path(__file__).resolve().parents[2] / "docs" / "plans" / "README.md"


def _key(header: str) -> str:
    return "task" if header == "ID" else re.sub(r"\W+", "_", header.strip().lower())


def _cell(v):
    if isinstance(v, datetime):
        return v.date().isoformat()
    if isinstance(v, date):
        return v.isoformat()
    if isinstance(v, (int, float)) and not isinstance(v, bool):
        return str(int(v)) if float(v).is_integer() else str(v)
    return v


def _today() -> str:
    return date.today().isoformat()


class Tracker:
    def __init__(self, path: str | Path = "docs/tasks.xlsx"):
        self.path = Path(path)

    # ---- workbook helpers -------------------------------------------------------------
    def _load(self):
        return openpyxl.load_workbook(self.path)

    @staticmethod
    def _headers(ws) -> list[str]:
        return [c.value for c in ws[1] if c.value is not None]

    def _read(self, sheet: str) -> list[dict]:
        ws = self._load()[sheet]
        heads = self._headers(ws)
        out = []
        for row in ws.iter_rows(min_row=2, max_col=len(heads), values_only=True):
            if all(v is None for v in row):
                continue
            out.append({_key(h): _cell(v) for h, v in zip(heads, row)})
        return out

    @staticmethod
    def _col(ws, header: str) -> int:
        for c in ws[1]:
            if c.value == header:
                return c.column
        raise KeyError(f"column {header!r} not in sheet {ws.title}")

    @staticmethod
    def _last_row(ws) -> int:
        r = ws.max_row
        while r > 1 and all(c.value is None for c in ws[r]):
            r -= 1
        return r

    def _append(self, ws, values: dict[str, object]) -> int:
        last = self._last_row(ws)
        r = last + 1
        for c in ws[1]:
            if c.value is None:
                continue
            cell = ws.cell(r, c.column, values.get(c.value))
            if last > 1:
                src = ws.cell(last, c.column)
                if src.has_style:
                    cell._style = copy(src._style)
        return r

    # ---- create -----------------------------------------------------------------------
    def create(self, ids: list[str]) -> None:
        """New workbook with the three sheets and one `not started` row per task ID."""
        if self.path.exists():
            raise FileExistsError(self.path)
        wb = openpyxl.Workbook()
        wb.remove(wb.active)
        for name, heads in SHEETS.items():
            ws = wb.create_sheet(name)
            ws.append(heads)
            for c in ws[1]:
                c.font = Font(bold=True)
                c.alignment = Alignment(wrap_text=True, vertical="top")
            ws.freeze_panes = "B2" if name == "Tasks" else "A2"
        ws = wb["Tasks"]
        for i in ids:
            ws.append([{"ID": str(i), "Status": "not started", "Last update": _today()}.get(h)
                       for h in TASK_COLUMNS])
        self.path.parent.mkdir(parents=True, exist_ok=True)
        wb.save(self.path)

    # ---- tasks ------------------------------------------------------------------------
    def rows(self) -> list[dict]:
        """Tasks sheet as dicts with snake_case keys (`task` is the ID column)."""
        return self._read("Tasks")

    def set_status(self, task: str, status: str, note: str | None = None) -> None:
        """Set Status (and Progress notes when `note` is given) and Last update to today."""
        if status not in STATUSES:
            raise ValueError(f"status {status!r} not in {STATUSES}")
        wb = self._load(); ws = wb["Tasks"]
        cid = self._col(ws, "ID")
        for r in range(2, ws.max_row + 1):
            if _cell(ws.cell(r, cid).value) == str(task):
                ws.cell(r, self._col(ws, "Status"), status)
                if note is not None:
                    ws.cell(r, self._col(ws, "Progress notes"), note)
                ws.cell(r, self._col(ws, "Last update"), _today())
                wb.save(self.path)
                return
        raise KeyError(f"task {task!r} not in {self.path}")

    def sync_from_plan_readme(self, readme: str | Path | None = None) -> list[str]:
        """Add rows for task IDs in the plan README table that the Tasks sheet lacks.
        Existing rows are never touched. Returns the added IDs."""
        readme = Path(readme) if readme else DEFAULT_README
        plan = _parse_plan_table(readme.read_text())
        wb = self._load(); ws = wb["Tasks"]
        cid = self._col(ws, "ID")
        have = {_cell(ws.cell(r, cid).value) for r in range(2, ws.max_row + 1)}
        gate_dates = {}
        if "Gates" in wb.sheetnames:
            for g, d, *_ in wb["Gates"].iter_rows(min_row=2, values_only=True):
                if g:
                    gate_dates[g] = _cell(d)
        added = []
        for t in plan:
            if t["task"] in have:
                continue
            gate_col = t["gate"]
            done = gate_col.startswith("done")
            gate = gate_col if gate_col in GATE_PHASE else None
            due = gate_col.split()[-1] if done and len(gate_col.split()) > 1 else gate_dates.get(gate)
            self._append(ws, {
                "ID": t["task"], "Title": t["title"],
                "Phase": GATE_PHASE.get(gate, "0" if done else None), "Gate": gate, "Due": due,
                "Owner": t["who"], "Agents and jobs": t["agents"],
                "Status": "done" if done else "not started", "Last update": _today(),
            })
            have.add(t["task"]); added.append(t["task"])
        if added:
            wb.save(self.path)
        return added

    # ---- requests ---------------------------------------------------------------------
    def requests(self) -> list[dict]:
        """Requests sheet as dicts: opened, channel, request, asked_of, status, answer, closed."""
        return self._read("Requests")

    def add_request(self, request: str, asked_of: str, channel: str = "#request",
                    status: str = "open") -> int:
        """Append an open request; returns its 1-based number in the sheet."""
        wb = self._load(); ws = wb["Requests"]
        r = self._append(ws, {"Opened": _today(), "Channel": channel, "Request": request,
                              "Asked of": asked_of, "Status": status})
        wb.save(self.path)
        return r - 1

    def close_request(self, key: int | str, answer: str, status: str = "answered") -> None:
        """Record the answer of request `key` (1-based number, or a substring matching
        exactly one request text) and set Closed to today."""
        wb = self._load(); ws = wb["Requests"]
        last = self._last_row(ws)
        if isinstance(key, int):
            if not 1 <= key <= last - 1:
                raise KeyError(f"request {key} not in 1..{last - 1}")
            r = key + 1
        else:
            cr = self._col(ws, "Request")
            hits = [i for i in range(2, last + 1) if key in str(ws.cell(i, cr).value or "")]
            if len(hits) != 1:
                raise KeyError(f"{len(hits)} requests match {key!r}; need exactly one")
            r = hits[0]
        ws.cell(r, self._col(ws, "Status"), status)
        ws.cell(r, self._col(ws, "Answer"), answer)
        ws.cell(r, self._col(ws, "Closed"), _today())
        wb.save(self.path)


def _parse_plan_table(text: str) -> list[dict]:
    """Rows of the `| Task | Title | Gate | Who executes | Agents and jobs inside |` table."""
    out, in_table = [], False
    for line in text.splitlines():
        if not line.startswith("|"):
            in_table = False
            continue
        cells = [c.strip().replace("`", "") for c in line.strip().strip("|").split("|")]
        if cells and cells[0] == "Task":
            in_table = True
            continue
        if not in_table or set("".join(cells)) <= set("-: "):
            continue
        if len(cells) >= 5:
            out.append({"task": cells[0], "title": cells[1], "gate": cells[2], "who": cells[3],
                        "agents": cells[4]})
    return out
