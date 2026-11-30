"""`biogripper ops`: tracker and print-log commands (plan Task 4b)."""

from pathlib import Path

import typer

from biogripper.ops.prints import load_print_log
from biogripper.ops.tracker import Tracker

app = typer.Typer(no_args_is_help=True, help="operations: task tracker and print log")
tracker_app = typer.Typer(no_args_is_help=True, help="docs/tasks.xlsx")
print_log_app = typer.Typer(no_args_is_help=True, help="hardware/prints/<job>.yaml")
app.add_typer(tracker_app, name="tracker")
app.add_typer(print_log_app, name="print-log")

PATH = typer.Option(Path("docs/tasks.xlsx"), "--path", help="tracker workbook")
README = typer.Option(None, "--readme", help="plan overview table (docs/plans/README.md)")


@tracker_app.command("sync")
def tracker_sync(path: Path = PATH,
                 readme: Path = README):
    """Add rows for task IDs in the plan README that the Tasks sheet lacks."""
    added = Tracker(path).sync_from_plan_readme(readme)
    typer.echo(f"added {len(added)}: {', '.join(added)}" if added else "added 0, tracker in sync")


@tracker_app.command("set")
def tracker_set(task: str, status: str, note: str = typer.Option(None, help="progress notes"),
                path: Path = PATH):
    """Set a task's status (not started, in progress, blocked, review, done) and Last update."""
    try:
        Tracker(path).set_status(task, status, note)
    except (ValueError, KeyError) as e:
        typer.echo(f"error: {e}", err=True)
        raise typer.Exit(1)
    typer.echo(f"{task}: {status}")


@tracker_app.command("show")
def tracker_show(path: Path = PATH, status: str = typer.Option(None, help="filter by status")):
    """List tasks: ID, gate, status, progress notes."""
    for r in Tracker(path).rows():
        if status and r["status"] != status:
            continue
        typer.echo(f"{r['task']:<7} {r['gate'] or '':<3} {r['status'] or '':<12} "
                   f"{r['title'] or ''} | {r['progress_notes'] or ''}")


@print_log_app.command("check")
def print_log_check(files: list[Path]):
    """Validate print logs against the PrintLog schema; exit 1 if any fails."""
    bad = 0
    for f in files:
        try:
            log = load_print_log(f)
            typer.echo(f"ok {f} ({log.job}, {log.status})")
            for item in log.pending():
                typer.echo(f"   pending: {item}")
        except (ValueError, TypeError, OSError) as e:
            bad += 1
            typer.echo(f"FAIL {f}: {e}")
    raise typer.Exit(1 if bad else 0)
