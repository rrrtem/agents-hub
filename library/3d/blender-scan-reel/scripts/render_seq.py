"""Render an image sequence in the background. Resumable: frames already on disk are skipped, so a crash or a stop costs nothing.
usage: blender -b file.blend -P render_seq.py -- <scene|-> <out_prefix> <percent> <samples> [start end]
Always render frames, never straight to video: one bad frame or a crash then costs one frame, not the whole clip."""
import bpy, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import args, pick_scene, use_gpu, image_output
a = args(); sc = pick_scene(a[0]); out = a[1]
sc.render.resolution_percentage = int(a[2]); sc.cycles.samples = int(a[3])
if len(a) > 5: sc.frame_start = int(a[4]); sc.frame_end = int(a[5])
dev = use_gpu(sc); image_output(sc, 'PNG')
sc.render.use_persistent_data = True
sc.render.use_overwrite = False       # skip frames that exist
sc.render.use_placeholder = False
sc.render.filepath = out
print(f"RENDER_START device={dev} frames={sc.frame_start}-{sc.frame_end} {sc.render.resolution_percentage}% {sc.cycles.samples}spp -> {out}")
t = time.time(); bpy.ops.render.render(animation=True, scene=sc.name)
print(f"RENDER_DONE {time.time()-t:.0f}s")
