"""Reads a finished MP4 back: length, size, sound, and a picture sheet. After --: <mp4>|<out png>|t1,t2,..."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True
from stage import *; import aud
f, out, ts = sys.argv[-1].split('|'); sc = reset(); im = bpy.data.movieclips.load(f); fps = im.fps; print('film', im.frame_duration, 'frames', fps, 'fps', tuple(im.size), 'length', round(im.frame_duration / fps, 2)); a = aud.Sound(f).data(); print('sound seconds', round(len(a) / aud.Sound(f).specs[0], 2), 'peak', round(float(abs(a).max()), 3))
i = bpy.data.images.load(f); c = bpy.data.objects.new('Cam', bpy.data.cameras.new('Cam')); bpy.context.collection.objects.link(c); sc.camera = c; c.location = (0, 0, 5); c.data.type = 'ORTHO'; c.data.ortho_scale = 16
me = bpy.data.meshes.new('p'); me.from_pydata([(-4.5, -8, 0), (4.5, -8, 0), (4.5, 8, 0), (-4.5, 8, 0)], [], [(0, 1, 2, 3)]); u = me.uv_layers.new(); [setattr(u.data[k], 'uv', q) for k, q in enumerate(((0, 0), (1, 0), (1, 1), (0, 1)))]; o = bpy.data.objects.new('p', me); bpy.context.collection.objects.link(o)
m = bpy.data.materials.new('m'); m.use_nodes = True; N = m.node_tree; N.nodes.clear(); t = N.nodes.new('ShaderNodeTexImage'); e = N.nodes.new('ShaderNodeEmission'); z = N.nodes.new('ShaderNodeOutputMaterial'); t.image = i; t.image_user.frame_duration = im.frame_duration; t.image_user.use_auto_refresh = True; N.links.new(t.outputs[0], e.inputs[0]); N.links.new(e.outputs[0], z.inputs[0]); me.materials.append(m); P = []
for x in ts.split(','): sc.frame_set(int(float(x) * fps) + 1); P.append(shot(sc, 270, 480))
grid(P, 7, out)
