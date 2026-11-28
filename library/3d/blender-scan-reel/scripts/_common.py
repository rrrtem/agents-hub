"""Shared helpers. Imported by the other scripts (they add this folder to sys.path)."""
import bpy, sys

def args():
    return sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []

def pick_scene(name=None):
    if name and name != "-":
        return bpy.data.scenes[name]
    # the scene with the most objects that also has a camera: skips the untouched default scene
    c = [s for s in bpy.data.scenes if s.camera]
    return max(c or list(bpy.data.scenes), key=lambda s: len(s.objects))

def use_gpu(sc):
    """Pick the best Cycles device available: Metal (Mac), OptiX, CUDA, else CPU."""
    p = bpy.context.preferences.addons['cycles'].preferences
    for t in ('METAL', 'OPTIX', 'CUDA', 'HIP', 'ONEAPI'):
        try:
            p.compute_device_type = t; p.get_devices()
        except Exception:
            continue
        if any(d.type == t for d in p.devices):
            for d in p.devices: d.use = (d.type == t)
            sc.cycles.device = 'GPU'
            return t
    sc.cycles.device = 'CPU'
    return 'CPU'

def image_output(sc, fmt='PNG'):
    # Blender 5: if the file was left on video output, 'PNG' is not a valid enum until media_type is IMAGE
    try: sc.render.image_settings.media_type = 'IMAGE'
    except Exception: pass
    sc.render.image_settings.file_format = fmt
    if fmt == 'PNG':
        sc.render.image_settings.color_mode = 'RGB'; sc.render.image_settings.compression = 30

def fcurves(idb):
    """F-curves of an ID in Blender 4.4+/5 (slotted actions) or older."""
    ad = getattr(idb, 'animation_data', None)
    if not ad or not ad.action: return []
    try:
        return list(ad.action.layers[0].strips[0].channelbag(ad.action_slot).fcurves)
    except Exception:
        return list(getattr(ad.action, 'fcurves', []))
