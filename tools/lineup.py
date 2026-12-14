# FV用：切り抜き商品を重ねずに並べた画像（福袋イラストなし）。python3 tools/lineup.py
import os
from PIL import Image, ImageFilter
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'images')
def lineup(rows, out, W=750, gap=14):
    H = sum(h for h, _ in rows) + gap * (len(rows) - 1)
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); y = 0
    for h, cells in rows:
        tw = sum(w for _, w in cells); x = (W - tw - gap * (len(cells) - 1)) // 2
        for k, w in cells:
            p = Image.open(os.path.join(D, f'c-{k}.png')).convert('RGBA'); p = p.crop(p.getbbox())
            s = min(w / p.width, h / p.height); p = p.resize((int(p.width * s), int(p.height * s)), Image.LANCZOS)
            px, py = x + (w - p.width) // 2, y + (h - p.height) // 2
            sh = Image.new('RGBA', p.size, (60, 10, 0, 0)); sh.putalpha(p.getchannel('A').point(lambda a: a * .22))
            im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)), (px, py + 8)); im.alpha_composite(p, (px, py))
            x += w + gap
        y += h + gap
    im.save(os.path.join(D, out), optimize=True); print(out, im.size)
lineup([(190, [('dakiS', 250), ('dakiM', 460)]), (230, [('kotsuban', 250), ('multi', 210), ('neck', 260)]), (170, [('eye', 330)])], 'line_osama.png')
lineup([(250, [('hole', 340), ('square', 230)]), (230, [('bolster', 250), ('heat', 230), ('stand', 200)])], 'line_mogu.png')

def pile(layers, out, W=750, H=640):
    # 重ねて並べる（奥→手前）。(key, 幅, 中心x, 中心y)
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    for k, w, cx, cy in layers:
        p = Image.open(os.path.join(D, f'c-{k}.png')).convert('RGBA'); p = p.crop(p.getbbox())
        p = p.resize((w, int(p.height * w / p.width)), Image.LANCZOS); px, py = cx - p.width // 2, cy - p.height // 2
        sh = Image.new('RGBA', p.size, (90, 10, 0, 0)); sh.putalpha(p.getchannel('A').point(lambda a: a * .35))
        im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)), (px + 6, py + 12)); im.alpha_composite(p, (px, py))
    im.save(os.path.join(D, out), optimize=True); print(out, im.size)
pile([('square', 300, 560, 170), ('hole', 400, 220, 175), ('bolster', 330, 190, 450), ('heat', 330, 470, 400), ('stand', 120, 650, 545)], 'pile_mogu.png')
pile([('dakiM', 470, 300, 150), ('dakiS', 250, 590, 190), ('multi', 210, 140, 330), ('kotsuban', 270, 400, 380), ('neck', 300, 610, 420), ('eye', 270, 200, 540)], 'pile_osama.png', H=650)
