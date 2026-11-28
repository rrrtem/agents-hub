"""Render a handful of frames small and fast, to judge a shot before committing to a full render.
usage: blender -b file.blend -P stills_sheet.py -- <out_dir> [scene|-] [percent=40] [samples=24] [frames: 1,40,80 | auto | auto12]
'auto' picks evenly spaced frames plus the first and last; add every key event frame yourself (start/end of a sim, cuts, the hide frame +-1).
Writes s_####.jpg into out_dir; tile them with:  ffmpeg -pattern_type glob -i 'out_dir/s_*.jpg' -vf "scale=270:-1,tile=6x2" -frames:v 1 sheet.jpg"""
import bpy, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import args, pick_scene, use_gpu, image_output
a = args(); out = a[0]; sc = pick_scene(a[1] if len(a) > 1 else None)
pct = int(a[2]) if len(a) > 2 else 40; spp = int(a[3]) if len(a) > 3 else 24
spec = a[4] if len(a) > 4 else 'auto'
if spec.startswith('auto'):
    n = int(spec[4:] or 12); f0, f1 = sc.frame_start, sc.frame_end
    frames = sorted({round(f0 + i * (f1 - f0) / (n - 1)) for i in range(n)})
else:
    frames = [int(x) for x in spec.split(',')]
os.makedirs(out, exist_ok=True)
dev = use_gpu(sc); sc.cycles.samples = spp; sc.render.resolution_percentage = pct; image_output(sc, 'JPEG')
t0 = time.time()
for f in frames:
    sc.frame_set(f); sc.render.filepath = os.path.join(out, f"s_{f:04d}.jpg")
    t = time.time(); bpy.ops.render.render(write_still=True, scene=sc.name)
    print(f"STILL {f} {time.time()-t:.1f}s")
per = (time.time() - t0) / len(frames)
full = per * (100 / pct) ** 2   # rough: time scales with pixel count; samples scale it further
print(f"STILLS_DONE device={dev} frames={frames} avg={per:.1f}s/frame at {pct}% {spp}spp; expect very roughly {full:.0f}s/frame at 100% and the same samples")
