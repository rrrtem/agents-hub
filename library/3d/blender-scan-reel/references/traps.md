# Known traps

Each of these was hit in real work. Symptom first, then cause and fix.

## Contents
- Mantaflow liquid
- Rigid bodies (falling petals, debris)
- Blender 5 Python
- Background rendering
- Blender MCP (interactive session)
- Rented GPU (Vast.ai)

## Mantaflow liquid

- **Baked cache disappeared.** Changing any domain setting frees the cache at the current `cache_directory`. Set a new cache folder first; use one folder per bake. Changing only the folder path keeps files and "baked" flags, which is how to relocate a cache copied from another machine.
- **Gray box in the render.** The domain object renders as its cube when it has no fluid mesh: before `cache_frame_start`, after the end, or when all liquid has drained. Keyframe `hide_render` (CONSTANT interpolation) around the visible range.
- **Water vanishes in one frame.** The domain was hidden or the cache ended while liquid was still there. Measure face count on the last visible frame; `preflight.py` fails on this.
- **Hollow blob.** Liquid flow objects emit only a surface shell unless `flow_settings.volume_density = 1.0`.
- **Water is over in a quarter of a second.** At real speed water falls past a 30 cm object in about 6 frames. Use `time_scale` 0.3–0.5 (slow motion) and/or pour for longer. The effective slow-down was about 1.8× stronger than the number suggests, so measure.
- **Shredded, lacy, "crumpled cellophane" water.** Three causes: too little liquid per cell (sheets thinner than a cell lose particles), impact too fast (splash energy grows with speed squared; arrive at 1–1.5 m/s), and a bumpy surface (clear water on a bright set shows every bump as a dark scribble). What helped, in order: surface tension about 1.0 with diffusion on, viscosity around 5e-5, APIC instead of FLIP, particle radius 1.4, and a Smooth modifier after the Fluid modifier. The smoothing needs more iterations at finer mesh resolution (12 at 3 mm cells, 150–200 at 1.6 mm) and can be changed without rebaking.
- **Liquid streams in from the top.** An open top border next to liquid acts as an inflow. Close the top (`use_collision_border_top`), leave the sides open.
- **Water pools around the object.** Open side borders drain slowly. Put Outflow boxes just outside the camera's view; to clear the last film, slide them inward at the end rather than raising a drain plane (a rising plane eats a thin film in one frame).
- **Isolated specks.** Remove small mesh islands with Geometry Nodes (Mesh Island → Accumulate Field → Compare → Delete Geometry) with a keyframed face-count threshold.
- **A falling ball looks like a column.** Check the framing: if the ball is taller than the visible air above the subject, its top is simply out of frame.
- **Dry object after the water.** Simulation does not wet surfaces. Animate a "wet front" in the material (object Z against a keyed value) that lowers roughness, raises coat, and darkens base colour about 20 %.
- Bake from the command line with `bpy.ops.fluid.bake_all()` inside `bpy.context.temp_override(scene=…, active_object=dom, object=dom, selected_objects=[dom])`. Baking is CPU-bound; a GPU does not speed it up. Time grows roughly with resolution to the fourth power.

## Rigid bodies (falling petals, debris)

- **Light objects barely fall.** A Turbulence force field's Flow value acts as air drag; terminal speed is about mass × g / flow. Set flow from the terminal speed you want.
- **Thin objects tunnel or jitter.** 20 substeps per frame, 30 solver iterations, collision margin under 1 mm, convex-hull shapes.
- **Initial spin.** Keep the body kinematic for 3 frames with keyed location and rotation, then release; Bullet takes the velocity from the animation.
- **Nothing stays on the subject.** Friction 1.0 and deactivation thresholds help a little; most thin objects still slide off a glazed, steep form. Say so rather than faking counts.
- Bake the point cache into the file (`bpy.ops.ptcache.bake` with `temp_override(scene=…, point_cache=rbw.point_cache)`), or a background render will not reproduce it.

## Blender 5 Python

- F-curves live in slotted actions: `action.layers[0].strips[0].channelbag(animation_data.action_slot).fcurves`. `action.fcurves` is gone. `scripts/_common.py` has a helper that handles both.
- `image_settings.file_format = 'PNG'` raises "enum not found" if the file was left on video output. Set `image_settings.media_type = 'IMAGE'` first.
- After `bpy.ops.wm.open_mainfile` or `revert_mainfile`, `bpy.context.window` is None for the rest of that script call. Do the open in its own call, then use `bpy.context.window_manager.windows[0]`.
- Create force fields with `bpy.ops.object.effector_add`; an Empty made by hand has `field` set to None.
- Geometry-node sockets with several typed variants (Compare) are picked by name and type, not by index.

## Background rendering

- Lights that look right in the viewport can be several times too bright in Cycles at first; check with a still before anything else.
- `use_persistent_data = True` saves scene re-sync time per frame on static scenes.
- On macOS `timeout` does not exist and a foreground `sleep` may be blocked; wait with an `until … do sleep 5; done` loop on a log line.
- Do not write Blender caches into iCloud or Dropbox folders.

## Blender MCP (interactive session)

- The MCP result variable must be a dict.
- The user may be working in the same Blender. Do not open other files, change output settings or start renders there without restoring state; use `blender -b` for anything heavy.
- If the MCP times out, Blender is busy (rendering, baking, a modal dialog). Use the command line and tell the user.

## Rented GPU (Vast.ai)

- Works well for rendering: an RTX 5090 with OptiX measured about 5× an M1 Pro. It does not help baking. For a bake-heavy job rent a many-core CPU machine, or bake locally and upload the cache.
- Image `nvidia/cuda:*-runtime-ubuntu22.04` with `-e NVIDIA_DRIVER_CAPABILITIES=all`; install the same Blender version from download.blender.org plus `libxi6 libxxf86vm1 libxfixes3 libxrender1 libgl1 libegl1 libxkbcommon0 libsm6`. In the render script try `OPTIX`, fall back to `CUDA`.
- `vastai destroy instance ID` asks for confirmation and aborts when unattended: pipe `echo y |` into it, then verify with `vastai show instances`. An undestroyed machine keeps billing.
- Start remote jobs with `ssh -f … 'nohup cmd > log 2>&1 < /dev/null &'`; a plain ssh call with a background job does not return.
- Before renting: state the offer, the hourly price and a cost cap, and get the user's yes. Uploading the scene sends the scan to a third party; prefer datacenter hosts.
- Pack textures and use a cache path you can re-point on return.
