---
name: blender-scan-reel
description: Workflow for Blender work on a scanned 3D model (photogrammetry / RealityCapture / Polycam .obj with baked textures) that ends in a rendered animation such as a product turntable, an Instagram Reel, or a clip with water, petals or other simulation. Use this skill whenever the user asks to set up, animate, simulate, preview or render a scan in Blender (through the Blender MCP or the command line), asks why a render came out wrong or took too long, wants to watch an animation in the Blender viewport without rendering, wants cheaper or faster previews, or wants the project folders put in order. Also use it before starting any Blender render or simulation bake that will run longer than about five minutes, even if the user only says "render it" or "queue it".
---

# Blender scan reel

A scan-to-video job fails in one expensive way: a long render or bake finishes and only then shows a mistake that a ten-second check would have caught. Every rule here exists to move the discovery of mistakes to the cheapest possible step. Renders are the last thing to run, not the way to find out.

Scripts are in `scripts/` next to this file. They take arguments after `--` and print greppable lines. Blender on macOS is `/Applications/Blender.app/Contents/MacOS/Blender`.

## 1. The check ladder

Climb one rung at a time. Do not start a rung until the one below passes. State the cost of the next rung to the user before running it if it is over ten minutes.

| Rung | What | Cost | Catches |
|---|---|---|---|
| 0 | Numbers: `preflight.py` | 10–30 s | missing caches, sim shorter than its visible range, subject cropped, unbaked physics, wrong frame range or resolution |
| 1 | Eyes in the viewport: timeline playback or a playblast | seconds | timing, pacing, camera moves, objects popping in or out |
| 2 | Still sheet: `stills_sheet.py` at 25–50 %, 8–24 samples | 1–3 min | lighting, materials, look of a simulation, per-frame render time |
| 3 | Draft video at 50 %, 16–32 samples | about a quarter of the final | motion of the rendered result, flicker, noise |
| 4 | Final | full | nothing new should appear here |

Rung 2 must include the *boundary* frames, not only evenly spaced ones: the first and last frame, the frame before and after every key event (a sim starting, a sim's last frame, an object being hidden or shown, a camera move ending). Mistakes live on boundaries; evenly spaced samples skip them.

After any render, tile every Nth frame into a contact sheet and look at it before reporting success. A log with zero errors only proves Blender did not crash.

## 2. Watching the animation without rendering

The user can judge timing and motion by eye in the editor. Offer this first whenever the question is "does the motion work", because it costs nothing.

**For the user, in Blender:**
1. Numpad 0 (or View → Cameras → Active Camera) to look through the shot camera.
2. Viewport shading: Solid for speed, Material Preview to see textures. Not Rendered: that is Cycles and will stutter.
3. Space to play. In the Timeline's Playback menu set Sync to "Frame Dropping" so it plays at true speed and skips frames instead of slowing down.
4. If it still stutters: View → Viewport Render Animation writes a real-time preview clip in seconds (a "playblast").

**For Claude, through the Blender MCP:** run `scripts/playblast_snippet.py` in the open Blender (edit `OUT`, `PERCENT`, the frame range). It looks through the camera, hides overlays, writes JPEG frames, restores every setting it touched, and returns an ffmpeg line to make the clip. Read a contact sheet of those frames yourself, and send the clip to the user. It needs the GUI; `blender -b` has no viewport.

What the viewport shows honestly: object and camera motion, framing, baked rigid bodies, a baked fluid mesh, timing of hide/show. What it does not: refraction, soft shadows, depth of field, motion blur, final glaze or glass look. Use rung 2 for those.

Simulations only play back in the viewport once baked. Bake at low resolution first precisely so there is something to scrub.

## 3. Before any long render or bake

Run the pre-flight and fix every FAIL:

```bash
blender -b scenes/shot.blend -P scripts/preflight.py -- - SubjectObjectName
```

It checks the things that have each cost hours at least once: the fluid cache exists and covers the frames where the domain is visible; the fluid is nearly empty on the frame it gets hidden (otherwise it vanishes in one frame); rigid bodies are baked; external images exist; the subject stays at least 5 % inside the frame mid-clip.

Then:
- Render to an image sequence, never straight to video. Use `scripts/render_seq.py`: it skips frames already on disk, so a crash, a stop, or a fix to twenty frames costs only those frames. Encode with ffmpeg afterwards.
- Take the time estimate from rung 2 (`STILLS_DONE` prints seconds per frame) and multiply by the frame count. Tell the user the number. If it is hours, ask whether a draft or a rented GPU makes more sense.
- Run long jobs detached (`nohup … &`) with a log file and a clear last line (`ALL_DONE`), so they survive the session ending. Say how to check and how to stop them.
- When stopping a chained job, kill the parent shell script first, then Blender; killing only Blender lets the chain start its next item.
- Only one heavy job per resource: one bake on the CPU, one render on the GPU. Two bakes at once take as long as running them in turn.

## 4. Simulation timing: measure, don't assume

The classic failure: the camera and object animation are keyed first, a slot is left for the simulation, and the simulation turns out longer or shorter than the slot. The clip then cuts the effect off or holds on nothing.

Do it in this order instead:
1. Block the shot (object and camera keys) and confirm it in the viewport.
2. Bake the simulation at low resolution over a range clearly longer than you expect to need, to the end of the clip if in doubt.
3. Measure when the effect is actually over: step through the cache and record the evaluated mesh's face count per frame (liquid), or the frame where the last body falls asleep (rigid bodies). Do not trust a calculation: with Mantaflow, `time_scale` 0.3 played roughly 1.8× slower than the arithmetic predicted.
4. Move the later keys (pull-back, exit, hide) to fit the measured end, then bake at final resolution over that measured range plus a margin.
5. Re-measure on the final bake before rendering. A finer grid changes behaviour: thinner sheets survive, things take longer to settle.

## 5. Working with the scan itself

Measure before modifying, and report what was measured.
- Print vertex and face counts, bounding box, UV layers, texture resolution. A bounding box that is exactly symmetric means the mesh was clipped by the reconstruction box; a flat closed "bottom" is that cut, usually through the table.
- A coloured rim at the base is normally a slab of the table fused to the object. Fit a plane to it, level the mesh to that plane, and sink the slab under the studio floor. Do not delete geometry to hide it: cutting the base changes the object.
- Do not smooth, remesh, decimate or fill holes on the hero mesh unless asked. Make a decimated copy for physics colliders instead.
- Put an Empty at the floor contact point, parent the mesh to it, and animate only the Empty.
- Colour map is sRGB into Base Color; normal map is Non-Color into a Normal Map node (tangent space). Check how strong the normal map really is before crediting it for surface detail; scan normal maps are often nearly flat.
- Scan colour maps carry baked lighting and highlights. A shader that darkens bright, unsaturated pixels helps; say that it is a partial correction.
- Pack textures into the .blend, work in a copy, and save after every stage.

Be honest about limits in the notes: roughness and gloss are estimates unless measured, upscaling textures adds no detail, the underside does not exist, and without a reference photo colour is unverified.

## 6. Folder layout

Keep this layout from the first file, and put new outputs in the right place rather than tidying later:

```
project/
  NOTES.md          settings, measurements, known limits, how to re-run
  source/           the scan exactly as delivered; never edited
  scenes/           current .blend files, one per variant
    backups/        earlier states, named for what was wrong or different
  scripts/          bake, setup and render scripts; scripts/remote/ for rented machines
  previews/         check stills, contact sheets, playblasts, drafts, logs
  renders/<variant>/  frame sequences, f_####.png
  final/            finished videos only
  _archive/         superseded frames and videos
```

Rules that keep it clean: one variant name used everywhere (`scenes/shot_water.blend`, `renders/water/`, `final/shot_water.mp4`); when a result is superseded, move it to `_archive/` with a suffix saying why (`_tightzoom`, `_popend`) instead of leaving `_old`, `_v2`, `_final2` side by side; simulation caches go outside synced folders (iCloud, Dropbox) because they are gigabytes of small files; files the user added stay where they put them.

## 7. Known traps

Read `references/traps.md` when touching Mantaflow liquid, rigid bodies, Blender 5 Python, or a rented GPU. The three that cost the most:
- Changing any Fluid domain setting deletes the baked cache at the current cache path. Set `cache_directory` to a new folder *first*, then change settings. Changing only the path is safe and is how a cache is relocated.
- A fluid domain that is visible with no mesh (before its cache starts, after it ends, or when empty) renders as a solid box. Keyframe `hide_render`.
- A final-resolution bake does not look like its low-resolution preview. Judge the look on a still sheet from the final bake before rendering the sequence.

## Reporting

Say what was checked and how (numbers, viewport, stills, full video watched or only a contact sheet). Name what was not checked. A flaw found after delivery is reported plainly with its cause and the cost of the fix.
