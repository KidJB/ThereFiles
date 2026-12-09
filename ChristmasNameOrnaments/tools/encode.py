"""Blender 5.3: numbered pictures -> an H.264 film that plays everywhere.  -- <folder> <out.mp4> <frames> <fps> <w> <h>"""
import bpy, os, sys
d, out, n, fps, w, h = sys.argv[sys.argv.index("--") + 1:]; n = int(n); sc = bpy.context.scene; se = sc.sequence_editor_create(); st = se.strips if hasattr(se, "strips") else se.sequences
s = st.new_image("f", os.path.join(d, "f0000.png"), 1, 1)
for i in range(1, n):
    s.elements.append(f"f{i:04d}.png")
try:
    s.frame_final_duration = n
except AttributeError:
    s.duration = n
sc.frame_start, sc.frame_end = 1, n; r = sc.render; r.fps = int(fps); r.resolution_x, r.resolution_y, r.resolution_percentage = int(w), int(h), 100; sc.view_settings.view_transform = 'Standard'
if hasattr(r.image_settings, "media_type"):
    r.image_settings.media_type = 'VIDEO'
r.image_settings.file_format = 'FFMPEG'; f = r.ffmpeg; f.format = 'MPEG4'; f.codec = 'H264'; f.constant_rate_factor = 'HIGH'; f.ffmpeg_preset = 'GOOD'; f.audio_codec = 'NONE'; r.filepath = out; bpy.ops.render.render(animation=True); print("RENDERED", out)
