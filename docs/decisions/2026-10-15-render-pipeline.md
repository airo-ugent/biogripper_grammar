# 2026-10-15: Render pipeline: Mitsuba 3 on the CPUs (stills and simulation videos)

Asked by Raman (operations) on 2026-10-15 through the orchestrator: ray-traced renders and
qualitative simulation videos for `#show-and-tell`. Built by the sim-engineer. Raman's
follow-up the same day: the two simulation videos come first, the still is optional, spp
stays low and materials and lighting are not tuned past legibility.

## Decision

- Renderer: Mitsuba 3 (PyPI wheel `mitsuba` 3.9.1, Python 3.12), variant `llvm_ad_rgb`, falling
  back to `scalar_rgb`. Path tracer, max depth 8. It is the optional extra `render`
  (`uv sync --extra render`); the default sync does not install it.
- CPU only. The GPUs belong to Qwen (CLAUDE.md); a render needs no `#request`. The code clears
  `CUDA_VISIBLE_DEVICES` before importing Mitsuba and never selects a `cuda_*` variant. A video
  runs one Mitsuba render per process (`--processes`, default 8) with `--threads` Dr.Jit
  threads each (default 8); processes x threads is capped at 64.
- Not `mujoco.Renderer`: no EGL and no OSMesa on the machine, so MuJoCo's OpenGL path is
  unavailable headless. MuJoCo supplies geometry and poses only.
- Geometry: every visible geom (groups 0 to 2) with its world pose from `mjData` (meshes,
  boxes, spheres, ellipsoids, cylinders with caps, capsules, planes) and every flex surface
  (3D flex: shell triangles; 2D: elements). A gripper body that carries a compiled STL
  (`--mesh-dir`, the `build_mjcf` visual geom) is drawn by the STL; its collision primitive is
  hidden. Meshes are smoothed for shading only (crease angle 0.5 rad).
- Materials (render choices): TPU 95A black, slightly rough; PLA white; PETG translucent grey;
  arm grey; platform dark; table, sponge and other objects in the model's colour, matte. The
  still stands on a dark grey textured plane in place of the PEI plate.
- Still: `compile.json` holds no assembly transforms, so the parts with an MJCF body take that
  body's pose at qpos0 (fingers straight, standing on the plate); parts without a body (return
  strip, spool) lie flat beside the assembly.
- Videos: rollouts on `sim/backend.MujocoBackend` with the protocol's helpers, so the model,
  the actuation and the arm controller are the ones the search scores with. `curl` ramps the
  grip level; `grasp` is pair M3 (sponge) pose 0 with the protocol's placement, or with
  `--press-mm` a scripted variant that puts the fingers into the sponge top without the contact
  guard. Neither is a protocol trial; nothing is scored from a video.
- Restricted content: `render still` and `render sim` refuse any design with a restricted
  brick, any compile output marked restricted and any path under `assets/restricted/` (exit 2).
- Every output gets a JSON sidecar (design id, script, grip level, spp, resolution, timings).

## Outputs and how to run

Outputs go to `scratchpad/render/` (git-ignored) or `build/` (git-ignored); nothing rendered
is committed. Posting to `#show-and-tell` is the orchestrator's, with the provenance lines.

```
uv sync --extra dev --extra render
uv run biogripper render still build/<run>/<id>/compile.json --out scratchpad/render/still.png --spp 128
uv run biogripper render sim build/<run>/design.json --out scratchpad/render/curl.mp4 \
    --scene none --task curl --mesh-dir build/<run>/<id> --finger 0 --grip 0.3 --spp 64
uv run biogripper render sim tests/fixtures/vertebral_3finger.json --out scratchpad/render/grasp.mp4 \
    --scene ur5e --task grasp --mesh-dir <compile folder> [--press-mm 15] --seconds 7 --spp 32
```

Measured on 2026-10-15 (64 cores, load about 8 from other jobs): still 1280 x 960 at 128 spp
in 1.0 s render (4.5 s with the mesh export); 1280 x 720 video frames 1.4 s (finger alone, 64
spp) and 1.8 s (UR5e, three fingers, sponge, 32 spp) per frame per 8-thread process, so 144 to
168 frames take 29 to 42 s of render wall time on 8 processes. Frames are written synchronously
(`write_async=False`); the asynchronous default truncated the last frame of a pool run.
