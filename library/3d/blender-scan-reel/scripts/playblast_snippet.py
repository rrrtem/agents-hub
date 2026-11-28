"""Viewport playblast: a real-time preview video in seconds, no Cycles. Run INSIDE the open Blender (GUI), e.g. through the Blender MCP
execute tool: paste this file's contents with OUT / PERCENT / START / END edited. It cannot run with `blender -b` (no viewport).
It restores every setting it touches, so the user's scene is left as it was."""
import bpy, os
OUT = "/tmp/playblast"          # folder for the preview; use the project's previews/ folder
PERCENT = 50                    # half resolution is plenty to judge motion and timing
START, END = None, None         # None = whole scene range

sc = bpy.context.scene; r = sc.render
win = bpy.context.window or bpy.context.window_manager.windows[0]
area = next(a for a in win.screen.areas if a.type == 'VIEW_3D')
region = next(rg for rg in area.regions if rg.type == 'WINDOW')
space = area.spaces.active
keep = dict(fp=r.filepath, pct=r.resolution_percentage, fs=sc.frame_start, fe=sc.frame_end, cur=sc.frame_current,
            persp=space.region_3d.view_perspective, shading=space.shading.type, overlays=space.overlay.show_overlays)
try: keep['media'] = r.image_settings.media_type
except Exception: pass
keep['fmt'] = r.image_settings.file_format
try:
    os.makedirs(OUT, exist_ok=True)
    space.region_3d.view_perspective = 'CAMERA'      # look through the shot camera
    space.shading.type = 'MATERIAL'                  # 'SOLID' is faster; 'MATERIAL' shows textures and rough lighting
    space.overlay.show_overlays = False              # no grid, gizmos, empties or light icons in the preview
    r.resolution_percentage = PERCENT
    if START is not None: sc.frame_start, sc.frame_end = START, END
    try: r.image_settings.media_type = 'IMAGE'
    except Exception: pass
    r.image_settings.file_format = 'JPEG'
    r.filepath = os.path.join(OUT, "pb_")
    with bpy.context.temp_override(window=win, area=area, region=region):
        bpy.ops.render.opengl(animation=True, view_context=True)
    result = {"frames_dir": OUT, "frames": len([f for f in os.listdir(OUT) if f.startswith("pb_")]), "fps": r.fps,
              "encode": f"ffmpeg -y -framerate {r.fps} -start_number {sc.frame_start} -i '{OUT}/pb_%04d.jpg' -pix_fmt yuv420p '{OUT}/playblast.mp4'"}
finally:
    r.filepath = keep['fp']; r.resolution_percentage = keep['pct']; sc.frame_start = keep['fs']; sc.frame_end = keep['fe']
    try: r.image_settings.media_type = keep['media']
    except Exception: pass
    try: r.image_settings.file_format = keep['fmt']
    except Exception: pass
    space.region_3d.view_perspective = keep['persp']; space.shading.type = keep['shading']; space.overlay.show_overlays = keep['overlays']
    sc.frame_set(keep['cur'])
