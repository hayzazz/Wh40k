"""Generates sprites.png (4-frame walk cycles) and ground.png. Run: python make_sprites.py (needs Pillow).
Top-down, facing right. Units: 64px cells (row 0); bosses: 128px cells (row 1). Frame x = (sprite*4+frame)*cell."""
from PIL import Image, ImageDraw, ImageFilter, ImageColor
import random
random.seed(7)
lt = lambda c, f=.25: tuple(int(v + (255 - v) * f) for v in ImageColor.getrgb(c))
dk = lambda c, f=.35: tuple(int(v * (1 - f)) for v in ImageColor.getrgb(c))
mir = lambda p: [(x, 32 - y) for x, y in p]
SD = [0, 1, 0, -1]

def mk(S, fn, ph, ss=3):
    k = S * ss / 32; im = Image.new('RGBA', (S*ss, S*ss), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    el = lambda x, y, rx, ry, c: d.ellipse([(x-rx)*k, (y-ry)*k, (x+rx)*k, (y+ry)*k], fill=c)
    pg = lambda p, c: d.polygon([(x*k, y*k) for x, y in p], fill=c)
    rc = lambda x0, y0, x1, y1, c: d.rectangle([x0*k, y0*k, x1*k, y1*k], fill=c)
    ln = lambda a, b, w, c: d.line([(a[0]*k, a[1]*k), (b[0]*k, b[1]*k)], fill=c, width=max(1, int(w*k)))
    fn(el, pg, rc, ln, ph)
    ol = im.split()[3].filter(ImageFilter.MaxFilter(2*ss*(1 if S < 100 else 2)+1))
    out = Image.new('RGBA', im.size, (0, 0, 0, 0)); out.paste((10, 8, 16, 255), mask=ol)
    return Image.alpha_composite(out, im).resize((S, S), Image.LANCZOS)

def hum(body, trim, pld, head, gun, s=1, eye='#ff3030', back=None, crest=None, ex=(), wingc='#5a1f5e', gl=31.5, gt=1.3, glove='#1a1a22', gy=2.4):
    def f(el, pg, rc, ln, ph):
        sd = SD[ph]; ox = sd*.6; gc = 16.4 + gy; po = 7.2 + 1.8*s
        if 'wings' in ex:
            fl = sd*1.8; w = lambda q: [(15, 13), (9, 2+q), (4, 0+q), (6, 6+q*.5), (1, 7+q*.5), (8, 12)]
            pg(w(fl), wingc); pg(mir(w(-fl)), wingc); ln((15, 13), (4, 1+fl), 1, lt(wingc, .5)); ln((15, 19), (4, 31+fl), 1, lt(wingc, .5))
        for m in (-1, 1):  # boots swing fore/aft
            fx = 16 + m*sd*4.5; fy = 16 + m*3.6*s
            el(fx, fy, 3.6*s, 2.3*s, body); el(fx+2.2, fy, 2.2*s, 1.9*s, dk(body, .6))
        if 'robe' in ex: el(12, 16, 8*s, 9.2*s, dk(body, .35))
        if back:
            rc(4, 16-4.5*s, 11, 16+4.5*s, back)
            for m in (-1, 1): el(4.5, 16+m*2.2*s, 1.3, 1.3, '#2b2b33')
        el(16, 16, 6.5*s, 8.2*s, body); el(15, 14, 4*s, 5*s, lt(body, .18)); el(18.5, 16, 1.8*s, 3.2*s, trim)
        mode = 'kl' if 'kl' in ex else 'sw' if 'sw' in ex else '2h'
        if mode == '2h':  # two-handed rifle held across the chest
            def gunf():
                rc(14+ox, gc-gt*.7, 17+ox, gc+gt*.7, gun); rc(17+ox, gc-gt, 26+ox, gc+gt, gun)
                rc(26+ox, gc-gt*.55, gl+ox, gc+gt*.55, lt(gun, .35)); rc(gl-1.4+ox, gc-gt*.8, gl+ox, gc+gt*.8, '#111')
                rc(21+ox, gc+gt, 24.2+ox, gc+gt+2, gun); rc(18.5+ox, gc-gt, 19.8+ox, gc+gt, trim)
            gunf()
            E1 = (21.5+ox, 16-po*.55+gy*.3); H1 = (27+ox, gc); E2 = (20.5+ox, 16+po*.5); H2 = (22+ox, gc+1.3)
        elif mode == 'sw':  # blade in front hand, other arm swings
            H2 = (25, 19.2); E2 = (21, 16+po*.62); E1 = (19.5+sd*2, 16-po*.6); H1 = (21-sd*3.5, 13)
            pg([(25, 18.6), (31.6, 19.1), (31.6, 20), (25, 20.3)], lt(gun, .5)); rc(24.4, 17.4, 25.4, 21.2, trim)
        else:  # power claw / fist + sidearm
            H2 = (24.5, 19.5); E2 = (20.5, 16+po*.6); E1 = (21.5+sd*.6, 16-po*.6); H1 = (26.5+ox, 13.8)
            rc(21, 18.4, 25, 20.8, gun); pg([(24, 16.5), (31.5, 15), (30, 19), (31.8, 22.5), (24, 22)], '#a9b0bb')
            pg([(28, 18.6), (31.4, 19), (28, 19.8)], '#222'); rc(24+ox, 13, 30.5+ox, 14.6, '#2a2a2a')
        for S0, E, H in (((15, 16-po), E1, H1), ((15, 16+po), E2, H2)):
            ln(S0, E, 3*s, body); ln(E, H, 2.6*s, body); el(E[0], E[1], 1.7*s, 1.7*s, pld); el(H[0], H[1], 1.9*s, 1.9*s, glove)
        for m in (-1, 1):
            cy = 16 + m*po; px = 15 - m*sd*.8
            el(px, cy, 4.6*s, 3.9*s, trim); el(px, cy, 3.7*s, 3.1*s, pld); el(px-1, cy-.8, 1.8*s, 1.2*s, lt(pld))
            if 'omega' in ex and m == -1: el(px, cy, 2.1, 2.1, trim); el(px, cy, 1.2, 1.2, pld); rc(px-.8, cy, px+.8, cy+2.4, pld)
        if 'gem' in ex: el(15, 16, 2*s, 2*s, eye); el(14.4, 15.4, .8, .8, '#fff')
        if 'horns' in ex:
            h = [(18, 12.5), (25, 7.5), (21, 13.5)]; pg(h, '#e8dcc0'); pg(mir(h), '#e8dcc0')
        if 'tusks' in ex:
            t = [(22, 14.2), (26, 12.2), (23.4, 15.8)]; pg(t, '#f0ead0'); pg(mir(t), '#f0ead0')
        el(18.5, 16, 4*s, 4*s, head); el(17.5, 15, 2*s, 2*s, lt(head))
        if crest: rc(10 if 'longcrest' in ex else 14.5, 15.4, 22.5, 16.6, crest)
        rc(18.5+2*s, 14.6, 18.5+3.5*s, 17.4, eye)
        if mode == '2h':  # redraw rifle and hands over the helmet so the gun reads clearly
            gunf()
            for E, H in ((E1, H1), (E2, H2)): ln(E, H, 2.6*s, body); el(H[0], H[1], 1.9*s, 1.9*s, glove)
    return f

def tyr(body, bone, eye, s=1, gun=False, big=False, wings=None, rid=3, sword=False):
    def f(el, pg, rc, ln, ph):
        sd = SD[ph]; d0 = dk(body, .55)
        if wings:
            fl = sd*1.8; w = lambda q: [(15, 13), (8, 1+q), (3, 3+q), (5, 8+q*.5), (1, 10+q*.5), (9, 13)]
            pg(w(fl), wings); pg(mir(w(-fl)), wings)
        for i, x in enumerate((8, 13, 18)):  # alternating tripod gait
            for m in (-1, 1):
                sw = sd*(2.8 if (i + (m > 0)) % 2 else -2.8); k1 = (x+sw*.4, 16+m*6.5*s)
                ln((x, 16+m*3*s), k1, 2*s, body); ln(k1, (x+2+sw, 16+m*9.8*s), 1.4*s, d0)
        el(11, 16, 7.5*s, 5.8*s, body); el(18.5, 16, 5.5*s, 5*s, body); el(11, 14, 5*s, 3*s, lt(body, .2))
        for i in range(rid): el(6+i*3.4*s, 16, 1.6*s, 4.2*s, bone)
        if big: el(18, 16, 3*s, 4.2*s, bone)
        if gun:  # fleshborer held in both hands
            ln((20, 12.5), (26, 18), 2*s, body); ln((20, 20), (22.5, 19), 2*s, body)
            rc(22, 17.4, 29, 19, '#2a4a3a'); el(27, 18.4, 2.6, 1.9, '#3d7a3a'); el(30.2, 18.3, 1.1, 1.1, '#9dff4a')
            el(26, 18.2, 1.4, 1.4, bone); el(22.5, 19, 1.4, 1.4, bone)
        else:  # scything talons swing with the stride
            for m in (-1, 1): ln((19, 16+m*3.5*s), (24, 16+m*5.5*s), 2.4*s, body)
            q = 1.5*sd; c = lambda q: [(21, 11.5), (27, 7.5-q), (31.5, 10.5-q), (28, 10.8-q*.8), (25, 13.5)]
            pg(c(q), bone); pg(mir(c(-q)), bone)
            if big:
                c2 = [(19, 10), (24, 5), (27, 6.5), (23, 11)]; pg(c2, bone); pg(mir(c2), bone)
            if sword: pg([(22, 19), (31.5, 22.5), (31, 24), (21, 21)], bone)
        el(25+abs(sd)*.4, 16, 3.8*s, 3.1*s, body); el(23.5, 16, 2.5*s, 2.3*s, bone)
        pg([(27, 14.9), (31, 16), (27, 17.1)], d0); rc(26.6, 14.2, 28.3, 15.2, eye); rc(26.6, 16.8, 28.3, 17.8, eye)
    return f

units = [
    hum('#1f4fd6', '#e3b93a', '#2a5cf0', '#1f4fd6', '#5b6270', 1, '#ff3030', '#163a9e', '#f2f2f2', ('omega',), glove='#102a80', gt=1.6),
    tyr('#8a2fa0', '#efe5c8', '#ffdd33', .85, rid=2), tyr('#4a5fb0', '#d7caa5', '#ffdd33', .95, gun=True),
    tyr('#3a1560', '#e6dcc0', '#ff3030', 1.35, big=True),
    hum('#4f9a35', '#caa32a', '#8a3b22', '#5aa83c', '#7b7f88', 1.1, '#ffe14a', '#6a4a2a', '#c0392b', ('sw', 'tusks')),
    hum('#4f9a35', '#d9b82e', '#b8962a', '#5aa83c', '#4a4036', 1.1, '#ffe14a', '#6a4a2a', '#c0392b', ('tusks',), gt=2),
    hum('#468a30', '#caa32a', '#7a2b1f', '#4f9a35', '#6b6f78', 1.3, '#ff4020', '#5a2a1a', '#c0392b', ('kl', 'tusks')),
    hum('#d6b030', '#f3efe0', '#e0bc3a', '#f3efe0', '#e8e4d0', .85, '#33ffff', '#8c7420', '#c0392b', ('longcrest',), gt=.9, gl=31),
    hum('#2f8f6f', '#d6c36a', '#27795e', '#2f8f6f', '#cfd6e0', .9, '#ff3333', None, None, ('sw', 'tusks')),
    hum('#e8e4d0', '#d6b030', '#f0ecdc', '#e8e4d0', '#3fd0c9', 1.25, '#33ffff', None, None, ('gem',), gt=1.7, gl=31.8),
    hum('#7a2a2a', '#555', '#5a1f1f', '#3a2a2a', '#555', .95, '#ff9020', None, None, ('robe',), gt=1.1, gl=29.5),
    hum('#5a1516', '#d6b030', '#7a1c1c', '#3a1010', '#2a2a2a', 1.15, '#ff4400', '#2a0a0a', None, ('horns',)),
    hum('#1d1d24', '#d6b030', '#2a2a35', '#1d1d24', '#8a1c1c', 1.35, '#ff4400', '#101018', None, ('horns', 'kl')),
]
bosses = [
    tyr('#5a1f7a', '#efe5c8', '#ff3030', 1.45, big=True, wings='#8a5aa8', rid=4, sword=True),
    hum('#468a30', '#e0b030', '#a8321f', '#4f9a35', '#6b6f78', 1.35, '#ff4020', '#5a2a1a', '#c0392b', ('kl', 'tusks')),
    hum('#c2381c', '#ffb347', '#e0551f', '#8a1c0c', '#ffb347', 1.4, '#ffe14a', None, None, ('horns', 'sw', 'gem')),
    hum('#17171d', '#e0b030', '#23232c', '#17171d', '#c0c4cc', 1.4, '#ff3030', '#0c0c12', None, ('horns', 'kl')),
    hum('#a52a8f', '#e8c0f0', '#7a1f6a', '#c63aa8', '#d9b4ff', 1.35, '#ffe14a', None, None, ('wings', 'horns', 'sw', 'gem'), wingc='#6a2a7a'),
]
A = Image.new('RGBA', (len(units)*4*64, 192), (0, 0, 0, 0))
for i, f in enumerate(units):
    for ph in range(4): A.alpha_composite(mk(64, f, ph), ((i*4+ph)*64, 0))
for i, f in enumerate(bosses):
    for ph in range(4): A.alpha_composite(mk(128, f, ph), ((i*4+ph)*128, 64))
A.save('sprites.png')

g = Image.new('RGB', (128, 128), '#0e111a'); d = ImageDraw.Draw(g)
for i in range(2):
    for j in range(2):
        x, y = i*64, j*64
        d.rectangle([x, y, x+63, y+63], fill=random.choice(['#121623', '#10141f', '#141a28']), outline='#070910')
        d.rectangle([x+2, y+2, x+61, y+61], outline='#1a2133')
        for dx, dy in ((6, 6), (57, 6), (6, 57), (57, 57)): d.ellipse([x+dx-1, y+dy-1, x+dx+1, y+dy+1], fill='#2a3350')
for _ in range(16):
    x, y = random.randint(10, 117), random.randint(10, 117); d.line([x, y, x+random.randint(-9, 9), y+random.randint(-9, 9)], fill='#0a0c14')
for _ in range(7):
    x, y = random.randint(10, 117), random.randint(10, 117); d.ellipse([x, y, x+3, y+2], fill='#3a3a36')
g.save('ground.png')
print('ok', A.size)
