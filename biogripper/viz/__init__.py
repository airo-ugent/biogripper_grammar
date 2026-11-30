"""Rendering: ray-traced stills and simulation videos with Mitsuba 3 on the CPUs.

Decision: `docs/decisions/2026-10-15-render-pipeline.md`. MuJoCo supplies the geometry and the
poses (`geoms.py`), the rollouts are scripted in `rollout.py`, Mitsuba renders
(`mitsuba_render.py`, imported only when rendering: it is the optional `render` extra).
"""
