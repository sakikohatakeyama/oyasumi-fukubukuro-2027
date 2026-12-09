from PIL import Image, ImageFilter
import sys
def load(f, w):
    t = Image.open('cut/'+f).convert('RGBA'); return t.resize((w, round(t.height*w/t.width)), Image.LANCZOS)
def comp(layers, size, out):
    W,H = size; im = Image.new('RGBA', size, (0,0,0,0))
    for f, w, x, y in layers:
        t = load(f, w)
        a = t.split()[3]
        sh = Image.new('RGBA', t.size, (90,0,8,0)); sh.putalpha(a.point(lambda v: v*0.45))
        sh = sh.filter(ImageFilter.GaussianBlur(10))
        im.alpha_composite(sh, (x+6, y+14)); im.alpha_composite(t, (x, y))
    bb = im.getbbox(); im = im.crop((0, bb[1], W, bb[3]))
    im.save(out); print(out, im.size)
comp([('daki2.png', 700, 10, 0), ('dakiM.png', 330, -6, 300), ('neck.png', 290, 455, 315), ('kotsu.png', 240, 255, 320)], (750, 700), 'hero_osama.png')
comp([('m_Square30_OR.png', 300, 60, 0), ('m_BolsterCushion_RBL.png', 340, 390, 40), ('m_NeckPillowMini_BK.png', 250, 10, 190),
      ('m_HolePillow_ye.png', 400, 180, 200), ('ms___LGN3.png', 180, 550, 270)], (750, 700), 'hero_mogu.png')
