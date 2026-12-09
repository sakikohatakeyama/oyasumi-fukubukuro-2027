from PIL import Image, ImageFilter
def L(f, w, rot=0):
    t = Image.open('cut/'+f).convert('RGBA')
    t = t.resize((w, round(t.height*w/t.width)), Image.LANCZOS)
    if rot: t = t.rotate(rot, expand=True, resample=Image.BICUBIC)
    return t
def comp(layers, size, out):
    im = Image.new('RGBA', size, (0,0,0,0))
    for f, w, rot, cx, by in layers:   # cx=中心x, by=下端y
        t = L(f, w, rot); x = cx - t.width//2; y = by - t.height
        a = t.split()[3]; sh = Image.new('RGBA', t.size, (60,0,5,0)); sh.putalpha(a.point(lambda v: v*.35)); sh = sh.filter(ImageFilter.GaussianBlur(9))
        im.alpha_composite(sh, (x+4, y+10)); im.alpha_composite(t, (x, y))
    im.save(out); print(out, im.size)
W,H = 750, 520
comp([('dakiS.png', 389, 15, 261, 480), ('dakiMblue.png', 507, -38, 510, 470), ('eyeP.png', 342, 14, 159, 530),
      ('neck.png', 377, -10, 591, 525), ('kotsu.png', 330, 0, 385, 525)], (W,H), 'burst_osama.png')
comp([('m_Square30_OR.png', 354, 12, 250, 470), ('m_BolsterCushion_LGN.png', 389, -35, 531, 480), ('m_NeckPillowMini_BK.png', 295, -14, 164, 520),
      ('m_HolePillow_cpk.png', 472, 6, 402, 520), ('ms___SMILE3.png', 200, 10, 618, 520)], (W,H), 'burst_mogu.png')
