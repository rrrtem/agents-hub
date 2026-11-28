"""Pre-flight check before any render longer than a few minutes. Read-only: changes nothing, saves nothing.
usage: blender -b file.blend -P preflight.py -- [scene|-] [subject_object ...]
Prints one line per check: OK / WARN / FAIL, and PREFLIGHT_RESULT at the end. Fix every FAIL before rendering."""
import bpy, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import args, pick_scene, fcurves
a = args(); sc = pick_scene(a[0] if a else None); subjects = a[1:]
fails = warns = 0
def say(level, msg):
    global fails, warns
    fails += level == 'FAIL'; warns += level == 'WARN'
    print(f"{level:4} {msg}")

r = sc.render
say('OK', f"scene '{sc.name}' frames {sc.frame_start}-{sc.frame_end} @ {r.fps} fps = {(sc.frame_end-sc.frame_start+1)/r.fps:.2f} s, {r.resolution_x}x{r.resolution_y} at {r.resolution_percentage}%, engine {r.engine}")
if not sc.camera: say('FAIL', "scene has no active camera")
if r.engine == 'CYCLES':
    say('OK', f"cycles samples {sc.cycles.samples}, denoise {sc.cycles.use_denoising}, device {sc.cycles.device}")
if bpy.data.is_dirty: say('WARN', "file has unsaved changes")

# missing external files
for img in bpy.data.images:
    if img.source == 'FILE' and not img.packed_file and img.filepath and not os.path.exists(bpy.path.abspath(img.filepath)):
        say('FAIL', f"image missing on disk and not packed: {img.name} -> {img.filepath}")

depsgraph = bpy.context.evaluated_depsgraph_get()
def polys(ob):
    e = ob.evaluated_get(bpy.context.evaluated_depsgraph_get())
    return len(e.data.polygons) if getattr(e, 'data', None) and hasattr(e.data, 'polygons') else 0
def visible_at(ob, f):
    sc.frame_set(f); return not ob.hide_render

# fluid domains: cache present, covers the frames where the domain is visible, and is empty when it gets hidden
for ob in sc.objects:
    for m in ob.modifiers:
        if m.type == 'FLUID' and m.fluid_type == 'DOMAIN':
            ds = m.domain_settings; d = bpy.path.abspath(ds.cache_directory)
            f0, f1 = ds.cache_frame_start, ds.cache_frame_end
            data = os.path.join(d, 'data')
            n = len(os.listdir(data)) if os.path.isdir(data) else 0
            if n == 0: say('FAIL', f"fluid '{ob.name}': no baked cache in {d}"); continue
            if n < f1 - f0: say('WARN', f"fluid '{ob.name}': cache has {n} data frames, range {f0}-{f1} needs {f1-f0+1} (bake interrupted?)")
            else: say('OK', f"fluid '{ob.name}': cache {f0}-{f1}, {n} frames, {d}")
            vis = [f for f in range(sc.frame_start, sc.frame_end + 1) if visible_at(ob, f)]
            if not vis: say('WARN', f"fluid '{ob.name}' is hidden for render on every frame"); continue
            if vis[0] < f0: say('FAIL', f"fluid '{ob.name}' visible from frame {vis[0]} but cache starts at {f0}: the empty domain renders as a solid box")
            if vis[-1] > f1: say('FAIL', f"fluid '{ob.name}' visible until frame {vis[-1]} but cache ends at {f1}: mesh freezes or box appears")
            sc.frame_set(vis[-1]); last = polys(ob)
            sc.frame_set(max(vis[0], vis[-1] - 6)); before = polys(ob)
            if last > 2000:
                say('FAIL', f"fluid '{ob.name}' still has {last} faces on its last visible frame {vis[-1]} ({before} six frames earlier): it will pop off in one frame. Extend the bake or drain the liquid first")
            else: say('OK', f"fluid '{ob.name}' is nearly empty ({last} faces) when hidden at frame {vis[-1]+1}")
            empty = [f for f in vis[::max(1, len(vis)//12)] if (sc.frame_set(f) or True) and polys(ob) == 0]
            if empty: say('WARN', f"fluid '{ob.name}' visible but empty on sampled frames {empty}: an empty domain can render as a box")

# rigid body world: baked and covering the range
rbw = sc.rigidbody_world
if rbw and rbw.enabled:
    pc = rbw.point_cache
    if not pc.is_baked: say('FAIL', "rigid body world is not baked: a background render will re-simulate differently or not at all")
    elif pc.frame_end < sc.frame_end: say('WARN', f"rigid body cache ends at {pc.frame_end}, scene at {sc.frame_end}")
    else: say('OK', f"rigid body cache baked {pc.frame_start}-{pc.frame_end}")

# framing: does the subject stay inside the frame with a margin?
if subjects and sc.camera:
    from bpy_extras.object_utils import world_to_camera_view as w2c
    worst = [1, 0, 1, 0]; wf = [0, 0, 0, 0]
    step = max(1, (sc.frame_end - sc.frame_start) // 60)
    for f in range(sc.frame_start, sc.frame_end + 1, step):
        sc.frame_set(f)
        for name in subjects:
            ob = sc.objects[name]; mw = ob.matrix_world
            vs = ob.data.vertices; st = max(1, len(vs) // 3000)
            xs = []; ys = []
            for v in list(vs)[::st]:
                p = w2c(sc, sc.camera, mw @ v.co); xs.append(p.x); ys.append(p.y)
            for i, val in enumerate((min(xs), max(xs), min(ys), max(ys))):
                if (i % 2 == 0 and val < worst[i]) or (i % 2 == 1 and val > worst[i]): worst[i] = val; wf[i] = f
    l, rgt, b, t = worst
    msg = f"subject extent over the clip: left {l:.3f} (f{wf[0]}) right {rgt:.3f} (f{wf[1]}) bottom {b:.3f} (f{wf[2]}) top {t:.3f} (f{wf[3]}); 0-1 is the frame"
    # entering/leaving the frame is normal at the start/end, so only frames in the middle 70% count as cropping
    mid0 = sc.frame_start + 0.15 * (sc.frame_end - sc.frame_start); mid1 = sc.frame_end - 0.15 * (sc.frame_end - sc.frame_start)
    tight = [i for i, val in enumerate(worst) if mid0 <= wf[i] <= mid1 and ((i % 2 == 0 and val < 0.05) or (i % 2 == 1 and val > 0.95))]
    say('FAIL' if tight else 'OK', msg + (" -> closer than 5% to an edge mid-clip: pull the camera back" if tight else ""))

print(f"PREFLIGHT_RESULT fails={fails} warns={warns}")
