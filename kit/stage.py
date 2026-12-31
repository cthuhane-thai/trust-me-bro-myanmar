"""Blender stage for check pictures: cream room, soft sun, fast small renders and a grid with names."""
import bpy, math, os, tempfile, numpy as np
from mathutils import Vector as V, Matrix
from toon import reset, lin, hexc, material
def setup(samples=16):
    sc = reset(); w = sc.world.node_tree.nodes['Background']; w.inputs[0].default_value = (*lin(hexc('f6ecd6')), 1); w.inputs[1].default_value = .72; N = sc.world.node_tree; lp = N.nodes.new('ShaderNodeLightPath'); mr = N.nodes.new('ShaderNodeMapRange'); mr.inputs[3].default_value = .72; mr.inputs[4].default_value = 1.; N.links.new(lp.outputs[0], mr.inputs[0]); N.links.new(mr.outputs[0], w.inputs[1]); sc.eevee.taa_render_samples = samples
    l = bpy.data.lights.new('Sun', 'SUN'); l.energy = 1.35; l.angle = .35; l.color = (1, .96, .88); o = bpy.data.objects.new('Sun', l); o.rotation_euler = (math.radians(42), 0, math.radians(-32)); bpy.context.collection.objects.link(o)
    l = bpy.data.lights.new('Fill', 'SUN'); l.energy = .35; l.use_shadow = False; o = bpy.data.objects.new('Fill', l); o.rotation_euler = (math.radians(65), 0, math.radians(40)); bpy.context.collection.objects.link(o)
    c = bpy.data.objects.new('Cam', bpy.data.cameras.new('Cam')); bpy.context.collection.objects.link(c); sc.camera = c; c.data.sensor_fit = 'VERTICAL'; c.data.clip_end = 200; return sc
def floor(col='e2d6bd', size=60):
    me = bpy.data.meshes.new('Floor'); s = size / 2; me.from_pydata([(-s, -s, 0), (s, -s, 0), (s, s, 0), (-s, s, 0)], [], [(0, 1, 2, 3)]); me.materials.append(material('C_' + col, hexc(col))); o = bpy.data.objects.new('Floor', me); bpy.context.collection.objects.link(o); return o
def look(sc, aim, width, pitch=12, yaw=0, fov=30, aspect=9 / 16):   # width = what the picture shows at the aim point; yaw 0 = from the front
    d = width / aspect / 2 / math.tan(math.radians(fov / 2)); p, y = math.radians(pitch), math.radians(yaw); e = V(aim) + d * V((math.sin(y) * math.cos(p), -math.cos(y) * math.cos(p), math.sin(p)))
    sc.camera.location = e; sc.camera.rotation_euler = (V(aim) - e).to_track_quat('-Z', 'Y').to_euler(); sc.camera.data.angle = math.radians(fov)
def shot(sc, W, H):
    f = os.path.join(tempfile.gettempdir(), 'fcm_%d.png' % os.getpid()); sc.render.resolution_x, sc.render.resolution_y = W, H; sc.render.filepath = f; bpy.ops.render.render(write_still=True)
    im = bpy.data.images.load(f, check_existing=False); a = np.empty(W * H * 4, np.float32); im.pixels.foreach_get(a); bpy.data.images.remove(im); return a.reshape(H, W, 4)[::-1].copy()
def grid(pics, cols, out):   # pics = list of same-size pictures
    h, w = pics[0].shape[:2]; rows = -(-len(pics) // cols); A = np.ones((rows * h, cols * w, 4), np.float32)
    for i, p in enumerate(pics): A[i // cols * h:(i // cols + 1) * h, i % cols * w:(i % cols + 1) * w] = p; A[i // cols * h:(i // cols + 1) * h, (i % cols + 1) * w - 2:(i % cols + 1) * w] = 1
    im = bpy.data.images.new('grid', cols * w, rows * h); im.pixels.foreach_set(A[::-1].ravel()); im.filepath_raw = out; im.file_format = 'PNG'; im.save()
def write(text, loc, size, col='33261c'):   # Latin names for the check sheets
    c = bpy.data.curves.new('t', 'FONT'); c.body = text; c.size = size; c.align_x = 'CENTER'; c.materials.append(material('C_' + col, hexc(col))); o = bpy.data.objects.new('t', c); o.location = loc; o.rotation_euler = (math.pi / 2, 0, 0); bpy.context.collection.objects.link(o); return o
