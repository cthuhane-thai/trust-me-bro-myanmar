"""Reads a finished MP4 back, every frame small (90x160). blender: -- <mp4>|<out prefix>. Then: python check_film.py <mp4>|<prefix> <build folder>"""
import sys, os, json, glob
if 'bpy' in sys.modules or sys.executable.lower().find('blender') >= 0 or '--' in sys.argv:
    import bpy, aud; f, out = sys.argv[-1].split('|'); sc = bpy.context.scene; se = sc.sequence_editor_create(); st = se.strips if hasattr(se, 'strips') else se.sequences; s = st.new_movie('m', f, 1, 0); clip = bpy.data.movieclips.load(f); n = s.frame_final_duration
    a = aud.Sound(f); d = a.data(); r = int(a.specs[0]); W = 270; sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = W, W * 16 // 9, 100; s.transform.scale_x = s.transform.scale_y = W / clip.size[0]
    sc.view_settings.view_transform = 'Standard'; sc.frame_start, sc.frame_end = 0, n - 1; os.makedirs(out, exist_ok=True); i = sc.render.image_settings; i.media_type = 'IMAGE'; i.file_format = 'JPEG'; i.quality = 88; sc.render.filepath = out + '/f_#####'; bpy.ops.render.render(animation=True)
    k = r // 10; lv = [float(abs(d[j:j + k]).max()) for j in range(0, len(d), k)]; json.dump(dict(frames=n, fps=clip.fps, size=list(clip.size), sound=len(d) / r, rate=r, peak=float(abs(d).max()), level=lv), open(out + '/info.json', 'w')); print('frames', n, clip.fps, tuple(clip.size), 'sound', round(len(d) / r, 3), 'peak', round(float(abs(d).max()), 3))
else:
    import numpy as np; from PIL import Image, ImageDraw; f, out = sys.argv[1].split('|'); D = sys.argv[2]; sys.path.insert(0, D); import story1 as S; I = json.load(open(out + '/info.json')); P = sorted(glob.glob(out + '/f_*.jpg')); assert len(P) == I['frames']; last = None; run = 0; same = []; dark = []
    for i, p in enumerate(P):
        x = np.asarray(Image.open(p).convert('L').resize((90, 160)), dtype=np.float32)
        if x.mean() < 25 or x.std() < 3: dark.append(i)
        if last is not None and abs(x - last).max() < 1.5: run += 1
        else:
            if run >= 12: same.append((round((i - run) / 30, 2), run))
            run = 0
        last = x
    if run >= 12: same.append((round((len(P) - run) / 30, 2), run))
    q = [round(j * .1, 1) for j, v in enumerate(I['level']) if v < .004]; print('length', round(len(P) / I['fps'], 2), 'plan', round(S.span(S.names[-1])[1], 2), 'voice', round(S.T['length'], 2), '| dark or empty frames', dark[:10], '| same picture 0.4 s or more', same, '| silent tenths', q[:20], len(q))
    for g, N in (('A', S.names[:(len(S.names) + 1) // 2]), ('B', S.names[(len(S.names) + 1) // 2:])):
        W, H = 180, 320; per = 4; cols = 12; sh = Image.new('RGB', (W * cols, (H + 16) * -(-len(N) * per // cols)), 'white'); dr = ImageDraw.Draw(sh)
        for k, n in enumerate(N):
            a, b = S.span(n)
            for j in range(per): t = a + (b - a) * (.10, .38, .68, .97)[j]; c = k * per + j; X, Y = c % cols * W, c // cols * (H + 16); sh.paste(Image.open(P[min(len(P) - 1, round(t * 30))]).resize((W, H)), (X, Y + 16)); dr.text((X + 3, Y + 2), f'{n}  {t:.1f}', fill='black')
        sh.save(f'{out}_sheet{g}.png')
