"""Command-line entry point. Each package area registers its own typer sub-app here."""

import typer

from biogripper import __version__
from biogripper.agents.cli import app as _agents_app
from biogripper.agents.round_cli import app as _rounds_app
from biogripper.compiler.cad.cli import app as compile_app
from biogripper.compiler.cad.coupons_cli import app as coupons_app
from biogripper.compiler.mjcf.cli import app as _mjcf_app
from biogripper.compiler.slice.cli import app as slice_app
from biogripper.critics.readiness import app as _readiness_app
from biogripper.grammar.cli import app as _grammar_app
from biogripper.ops.cli import app as ops_app
from biogripper.scout.cli import app as _scout_app
from biogripper.search.brick_qd import app as _bricks_app
from biogripper.sim.cli import app as _sim_app
from biogripper.sim.trials import app as _trials_app
from biogripper.viz.cli import app as _render_app

app = typer.Typer(no_args_is_help=True, help="biogripper grammar tools")
app.add_typer(ops_app, name="ops")
app.add_typer(compile_app, name="compile")
app.add_typer(slice_app, name="slice")
app.add_typer(coupons_app, name="coupons")
app.add_typer(_agents_app)
app.add_typer(_rounds_app)
app.add_typer(_grammar_app)
app.add_typer(_mjcf_app)
app.add_typer(_scout_app, name="scout")
app.add_typer(_bricks_app, name="bricks")
app.add_typer(_readiness_app)
app.add_typer(_sim_app, name="sim")
app.add_typer(_trials_app, name="trials")
app.add_typer(_render_app, name="render")


@app.callback()
def main() -> None:
    """biogripper grammar tools."""


@app.command()
def version() -> None:
    """Print the package version."""
    typer.echo(__version__)


if __name__ == "__main__":
    app()
