"""Burmese text and drawings -> transparent PNG. Edge does the letter shaping, font Pyidaungsu.
make({name: html}, folder): each html piece is drawn on its own, cropped to its edges and saved as name.png"""
import os, subprocess, tempfile
from PIL import Image
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
CSS = """html,body{margin:0;background:transparent}.cell{width:1500px;height:%dpx;display:flex;align-items:center;justify-content:center;overflow:hidden}
.c{font:bold 62px Pyidaungsu;line-height:1.75;padding:14px 46px 10px;border-radius:30px;text-align:center;white-space:pre;color:#1d2415}
.fact{background:#aee6a4;border:8px solid #2b8a45}.belief{background:#ffdf66;border:8px solid #d59500}
.stamp{color:#fff;background:#d2232a;font-size:92px;border-radius:18px;padding:14px 54px 8px;outline:7px solid #fff;outline-offset:-19px;border:5px solid #d2232a}
.label{background:#fffdf4;border:6px solid #2a5b8c;color:#1f4468;font-size:66px;border-radius:60px}
.tag{background:#fff;border:7px solid #33261c;color:#33261c;font-size:84px;padding:14px 50px 8px 96px;border-radius:90px 20px 20px 90px;position:relative}
.tag i{position:absolute;left:34px;top:50%%;margin-top:-17px;width:34px;height:34px;border-radius:50%%;background:#33261c}
.btn{background:#1f7ae0;color:#fff;font-size:96px;padding:22px 90px 12px;border-radius:44px;border:8px solid #fff;outline:8px solid #174f94;box-shadow:inset 0 -14px 0 #1763b8}.subt{color:#fff;font-size:58px;white-space:normal;word-break:keep-all;text-wrap:balance;width:940px;line-height:1.62;padding:16px;-webkit-text-stroke:14px #1b1410;paint-order:stroke fill}
.gift{background:#d2232a;color:#fff;border-color:#fff;outline:6px solid #d2232a}.gift i{background:#fff}.sub{font-size:44px}"""
card = lambda kind, t: f'<div class="c {kind}" lang=my>{t}</div>'
def make(items, folder, cell=1000, per=5, most=1024, atonce=3):
    os.makedirs(folder, exist_ok=True); d = tempfile.mkdtemp(); names = list(items); jobs = [(a, names[a:a + per]) for a in range(0, len(names), per)]
    def go(a, part, n):
        f, q = f'{d}/{a}.html', f'{d}/{a}_{n}.png'; open(f, 'w', encoding='utf-8').write('<meta charset=utf-8><style>' + CSS % cell + '</style>' + ''.join(f'<div class=cell>{items[x]}</div>' for x in part))
        return q, subprocess.Popen([EDGE, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--default-background-color=00000000', '--force-device-scale-factor=1', f'--window-size=1500,{cell * len(part)}', f'--user-data-dir={d}/p{a}_{n}', '--screenshot=' + q, 'file:///' + f.replace('\\', '/')], stdout=-3, stderr=-3)
    for g in range(0, len(jobs), atonce):
        run = [(a, part, *go(a, part, 0)) for a, part in jobs[g:g + atonce]]
        for a, part, q, p in run:
            for n in range(1, 4):
                try: p.wait(40)
                except subprocess.TimeoutExpired: p.kill()   # only the window opened here
                if os.path.exists(q): break
                q, p = go(a, part, n)
            im = Image.open(q).convert('RGBA')
            for i, n in enumerate(part):
                t = im.crop((0, i * cell, 1500, (i + 1) * cell)); b = t.getchannel('A').getbbox(); assert b, n
                assert b[0] > 0 and b[2] < 1500 and b[1] > 0 and b[3] < cell, ('cut off', n, b); t = t.crop(b); k = min(1, most / max(t.size)); (t.resize((round(t.width * k), round(t.height * k)), Image.LANCZOS) if k < 1 else t).save(f'{folder}/{n}.png')
def sheet(folder, names, out, cols=5, w=380, h=230, bg='#cdbfa6'):
    from PIL import ImageDraw
    A = Image.new('RGB', (cols * w, -(-len(names) // cols) * h), bg); g = ImageDraw.Draw(A)
    for i, n in enumerate(names):
        t = Image.open(f'{folder}/{n}.png'); k = min((w - 20) / t.width, (h - 34) / t.height); t = t.resize((max(1, int(t.width * k)), max(1, int(t.height * k))), Image.LANCZOS)
        x, y = i % cols * w, i // cols * h; A.paste(t, (x + (w - t.width) // 2, y + 22 + (h - 22 - t.height) // 2), t); g.text((x + 6, y + 4), n, fill='black')
    A.save(out)
