"""Generates sprites.png and ground.png. Run: python make_sprites.py  (needs Pillow)
Sprites face right (+x), top-down. Units are 64px cells (row 0), bosses 128px cells (row 1)."""
from PIL import Image, ImageDraw, ImageFilter, ImageColor
import random
random.seed(7)
lt = lambda c, f=.25: tuple(int(v + (255 - v) * f) for v in ImageColor.getrgb(c))
mir = lambda p: [(x, 32 - y) for x, y in p]

def mk(S, fn):
    k = S / 32; im = Image.new('RGBA', (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    el = lambda x, y, rx, ry, c: d.ellipse([(x-rx)*k, (y-ry)*k, (x+rx)*k, (y+ry)*k], fill=c)
    pg = lambda p, c: d.polygon([(x*k, y*k) for x, y in p], fill=c)
    rc = lambda x0, y0, x1, y1, c: d.rectangle([x0*k, y0*k, x1*k, y1*k], fill=c)
    ln = lambda a, b, w, c: d.line([(a[0]*k, a[1]*k), (b[0]*k, b[1]*k)], fill=c, width=max(1, int(w*k)))
    fn(el, pg, rc, ln)
    ol = im.split()[3].filter(ImageFilter.MaxFilter(3 if S < 100 else 5))
    out = Image.new('RGBA', (S, S), (0, 0, 0, 0)); out.paste((10, 8, 16, 255), mask=ol)
    return Image.alpha_composite(out, im)

def hum(body, trim, pld, head, wep, s=1, eye='#ff3030', back=None, crest=None, ex=(), wingc='#5a1f5e'):
    def f(el, pg, rc, ln):
        if 'wings' in ex:
            w = [(15, 13), (9, 2), (4, 0), (6, 6), (1, 7), (8, 12)]
            pg(w, wingc); pg(mir(w), wingc); ln((15, 13), (4, 1), 1, lt(wingc, .5)); ln((15, 19), (4, 31), 1, lt(wingc, .5))
        if back: rc(5, 16-4.5*s, 11, 16+4.5*s, back)
        el(16, 16, 6.5*s, 8.2*s, body); el(15, 14, 4*s, 5*s, lt(body, .18)); el(18.5, 16, 1.8*s, 3.2*s, trim)
        po = 7.2 + 1.8*s
        for m in (-1, 1): ln((14, 16+m*po), (25, 16+m*1.3), 2.8*s, body)
        if 'klaw' in ex:
            pg([(23, 13.5), (31, 10.5), (29, 15), (31.5, 19), (23, 18.5)], '#a9b0bb'); rc(21, 14.6, 25, 17.4, wep)
        elif 'blade' in ex:
            pg([(23, 15.2), (31.5, 15.7), (31.5, 16.7), (23, 17)], lt(wep, .4)); rc(22, 13.8, 24, 18.2, wep)
        else:
            w = 2 if 'bigwep' in ex else 1.4
            rc(20, 16-w, 31, 16+w, wep); rc(30, 16-w*.6, 31.5, 16+w*.6, lt(wep, .5))
        for m in (-1, 1):
            cy = 16 + m*po
            el(15, cy, 4.6*s, 3.9*s, trim); el(15, cy, 3.7*s, 3.1*s, pld); el(14, cy-.8, 1.8*s, 1.2*s, lt(pld))
        if 'gem' in ex: el(15, 16, 2*s, 2*s, eye); el(14.4, 15.4, .8, .8, '#fff')
        if 'horns' in ex:
            h = [(18, 12.5), (25, 7.5), (21, 13.5)]; pg(h, '#e8dcc0'); pg(mir(h), '#e8dcc0')
        if 'tusks' in ex:
            t = [(22, 14.2), (26, 12.2), (23.4, 15.8)]; pg(t, '#f0ead0'); pg(mir(t), '#f0ead0')
        el(18.5, 16, 4*s, 4*s, head); el(17.5, 15, 2*s, 2*s, lt(head))
        if crest: rc(14.5, 15.4, 22.5, 16.6, crest)
        rc(18.5+2*s, 14.6, 18.5+3.5*s, 17.4, eye)
    return f

def tyr(body, bone, eye, s=1, gun=False, big=False, wings=None, rid=3):
    def f(el, pg, rc, ln):
        if wings:
            w = [(15, 13), (8, 1), (3, 3), (5, 8), (1, 10), (9, 13)]; pg(w, wings); pg(mir(w), wings)
        for x in (9, 14, 19):
            for m in (-1, 1): ln((x, 16+m*4*s), (x+2.5, 16+m*9.5*s), 1.5*s, '#1d0f26')
        el(12, 16, 7*s, 5.8*s, body); el(19, 16, 5.5*s, 5*s, body); el(11, 14, 5*s, 3*s, lt(body, .2))
        for i in range(rid): el(7+i*3.4*s, 16, 1.6*s, 4.2*s, bone)
        c = [(21, 11.5), (27, 7.5), (31.5, 10.5), (28, 10.8), (25, 13.5)]; pg(c, bone); pg(mir(c), bone)
        if big:
            c2 = [(19, 10), (24, 5), (27, 6.5), (23, 11)]; pg(c2, bone); pg(mir(c2), bone)
        el(25, 16, 3.6*s, 3*s, body)
        if gun: el(27.5, 20, 2.4, 1.8, '#7cfc00'); rc(23, 19, 26, 21, '#2a4a3a')
        rc(26.6, 14.2, 28.3, 15.2, eye); rc(26.6, 16.8, 28.3, 17.8, eye)
    return f

units = [  # marine, tyranids, orks, eldar, chaos
    hum('#1f4fd6', '#e3b93a', '#2a5cf0', '#1f4fd6', '#30333c', back='#163a9e', crest='#f2f2f2'),
    tyr('#8a2fa0', '#efe5c8', '#ffdd33', .85, rid=2), tyr('#4a5fb0', '#d7caa5', '#ffdd33', .95, gun=True),
    tyr('#3a1560', '#e6dcc0', '#ff3030', 1.35, big=True),
    hum('#4f9a35', '#caa32a', '#8a3b22', '#5aa83c', '#555', 1.1, '#ffe14a', '#6a4a2a', ex=('tusks',)),
    hum('#4f9a35', '#d9b82e', '#b8962a', '#5aa83c', '#444', 1.1, '#ffe14a', '#6a4a2a', ex=('tusks', 'bigwep')),
    hum('#468a30', '#caa32a', '#7a2b1f', '#4f9a35', '#6b6f78', 1.3, '#ff4020', '#5a2a1a', ex=('tusks', 'klaw')),
    hum('#d6b030', '#f3efe0', '#e0bc3a', '#f3efe0', '#e8e4d0', .9, '#33ffff', '#8c7420', crest='#c0392b'),
    hum('#2f8f6f', '#d6c36a', '#27795e', '#2f8f6f', '#cfd6e0', .9, '#ff3333', ex=('tusks', 'blade')),
    hum('#e8e4d0', '#d6b030', '#f0ecdc', '#e8e4d0', '#3fd0c9', 1.25, '#33ffff', ex=('gem', 'bigwep')),
    hum('#7a2a2a', '#555', '#5a1f1f', '#3a2a2a', '#555', .95, '#ff9020'),
    hum('#5a1516', '#d6b030', '#7a1c1c', '#3a1010', '#2a2a2a', 1.15, '#ff4400', '#2a0a0a', ex=('horns',)),
    hum('#1d1d24', '#d6b030', '#2a2a35', '#1d1d24', '#8a1c1c', 1.35, '#ff4400', '#101018', ex=('horns', 'klaw')),
]
bosses = [
    tyr('#5a1f7a', '#efe5c8', '#ff3030', 1.45, big=True, wings='#8a5aa8', rid=4),
    hum('#468a30', '#e0b030', '#a8321f', '#4f9a35', '#6b6f78', 1.35, '#ff4020', '#5a2a1a', ex=('tusks', 'klaw', 'bigwep')),
    hum('#c2381c', '#ffb347', '#e0551f', '#8a1c0c', '#ffb347', 1.4, '#ffe14a', ex=('horns', 'blade', 'gem')),
    hum('#17171d', '#e0b030', '#23232c', '#17171d', '#c0c4cc', 1.4, '#ff3030', '#0c0c12', ex=('horns', 'klaw')),
    hum('#a52a8f', '#e8c0f0', '#7a1f6a', '#c63aa8', '#d9b4ff', 1.35, '#ffe14a', ex=('wings', 'horns', 'blade', 'gem'), wingc='#6a2a7a'),
]
A = Image.new('RGBA', (len(units)*64, 192), (0, 0, 0, 0))
for i, f in enumerate(units): A.alpha_composite(mk(64, f), (i*64, 0))
for i, f in enumerate(bosses): A.alpha_composite(mk(128, f), (i*128, 64))
A.save('sprites.png')

g = Image.new('RGB', (128, 128), '#0e111a'); d = ImageDraw.Draw(g)
for i in range(2):
    for j in range(2):
        x, y = i*64, j*64
        d.rectangle([x, y, x+63, y+63], fill=random.choice(['#121623', '#10141f', '#141a28']), outline='#070910')
        d.rectangle([x+2, y+2, x+61, y+61], outline='#1a2133')
        for dx, dy in ((6, 6), (57, 6), (6, 57), (57, 57)): d.ellipse([x+dx-1, y+dy-1, x+dx+1, y+dy+1], fill='#2a3350')
for _ in range(16):
    x, y = random.randint(10, 117), random.randint(10, 117)
    d.line([x, y, x+random.randint(-9, 9), y+random.randint(-9, 9)], fill='#0a0c14')
for _ in range(7):
    x, y = random.randint(10, 117), random.randint(10, 117)
    d.ellipse([x, y, x+3, y+2], fill='#3a3a36')
g.save('ground.png')
print('ok', A.size)
