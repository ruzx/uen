"""Toys for the toy-shop pack (Уенчыклар кибете), SVG 400x400, house kawaii style.

Run:  python tools/art/draw_toys.py   → writes packs/kibet/img/*.svg
Plush animals have a dashed seam and a belly patch, so they read as toys (not the farm animals).
"""
import math
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'packs', 'kibet', 'img')
O = '#3b2a22'
SW = 7


def svg(body, vb='0 0 400 400'):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">'
            f'<g stroke="{O}" stroke-width="{SW}" stroke-linejoin="round" stroke-linecap="round">{body}</g></svg>')


def shadow(cx=200, cy=372, rx=120):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="14" fill="#000" opacity=".08" stroke="none"/>'


def eyes(x1, x2, y, r=15):
    s = ''
    for x in (x1, x2):
        s += (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{O}" stroke="none"/>'
              f'<circle cx="{x+4}" cy="{y-5}" r="{r*0.38:.1f}" fill="#fff" stroke="none"/>'
              f'<circle cx="{x-4}" cy="{y+5}" r="{r*0.16:.1f}" fill="#fff" stroke="none"/>')
    return s


def cheeks(x1, x2, y, rx=17, ry=10):
    return ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#ff8fa3" opacity=".55" stroke="none"/>'
                   for x in (x1, x2))


def smile(cx, cy, w=12, sw=5):
    return (f'<path d="M{cx-w} {cy} q{w/2} {w*0.7} {w} 0 q{w/2} {w*0.7} {w} 0" fill="none" stroke-width="{sw}"/>')


def seam(d):
    return f'<path d="{d}" fill="none" stroke="{O}" stroke-width="3" stroke-dasharray="7 7" opacity=".55"/>'


# ---------------------------------------------------------------- plush animals
def plush(fur, light, ears, extra_back='', extra_front='', muzzle=True, nose=O, tail=''):
    s = shadow()
    s += tail
    # body (sitting) + feet
    s += f'<ellipse cx="200" cy="290" rx="100" ry="78" fill="{fur}"/>'
    s += f'<ellipse cx="200" cy="300" rx="52" ry="48" fill="{light}" stroke="none"/>'
    s += seam('M200 255 v80')
    for x in (138, 262):
        s += f'<ellipse cx="{x}" cy="348" rx="40" ry="26" fill="{fur}"/>'
        s += f'<ellipse cx="{x}" cy="352" rx="20" ry="13" fill="{light}" stroke="none"/>'
    # arms
    s += f'<ellipse cx="110" cy="285" rx="24" ry="38" fill="{fur}" transform="rotate(20 110 285)"/>'
    s += f'<ellipse cx="290" cy="285" rx="24" ry="38" fill="{fur}" transform="rotate(-20 290 285)"/>'
    s += extra_back
    s += ears
    # head
    s += f'<ellipse cx="200" cy="165" rx="98" ry="88" fill="{fur}"/>'
    s += seam('M200 80 v34')
    if muzzle:
        s += f'<ellipse cx="200" cy="198" rx="40" ry="30" fill="{light}"/>'
    s += f'<ellipse cx="200" cy="186" rx="11" ry="8" fill="{nose}" stroke="none"/>'
    s += '<path d="M190 202 q10 10 20 0" fill="none" stroke-width="5"/>'
    s += eyes(158, 242, 160) + cheeks(130, 270, 196)
    s += extra_front
    return svg(s)


def teddy():
    fur, light = '#c08552', '#f1d3a8'
    ears = ''.join(f'<circle cx="{x}" cy="92" r="34" fill="{fur}"/><circle cx="{x}" cy="95" r="17" fill="{light}" stroke="none"/>'
                   for x in (122, 278))
    heart = '<path d="M200 318 c-22 -16 -30 -28 -18 -38 c8 -6 16 -2 18 4 c2 -6 10 -10 18 -4 c12 10 4 22 -18 38 Z" fill="#ff6b81" stroke-width="4"/>'
    return plush(fur, light, ears, extra_front=heart)


def bunny():
    fur, light = '#f6f1f4', '#ffd6e3'
    ears = ''
    for x, rot in ((160, -12), (240, 12)):
        ears += f'<ellipse cx="{x}" cy="78" rx="26" ry="64" fill="{fur}" transform="rotate({rot} {x} 120)"/>'
        ears += f'<ellipse cx="{x}" cy="82" rx="12" ry="44" fill="{light}" stroke="none" transform="rotate({rot} {x} 120)"/>'
    bow = ('<path d="M200 248 l-30 -16 v32 Z M200 248 l30 -16 v32 Z" fill="#7cc6fe" stroke-width="5"/>'
           '<circle cx="200" cy="248" r="9" fill="#7cc6fe" stroke-width="5"/>')
    return plush(fur, light, ears, muzzle=False, nose='#ff8fa3', extra_front=bow)


def dog():
    fur, light = '#f3dcb2', '#fff3de'
    ears = ''
    for x, sgn in ((112, -1), (288, 1)):
        ears += f'<ellipse cx="{x}" cy="160" rx="30" ry="62" fill="#9c6b45" transform="rotate({-sgn*18} {x} 120)"/>'
    spot = '<ellipse cx="244" cy="150" rx="30" ry="26" fill="#9c6b45" stroke="none" opacity=".85"/>'
    # the spot goes behind the eye: insert before eyes by drawing it as extra_back on head? draw after head instead
    collar = ('<path d="M128 236 q72 30 144 0" fill="none" stroke="#e53935" stroke-width="14"/>'
              '<circle cx="200" cy="254" r="12" fill="#fdd835" stroke-width="5"/>')
    s = plush(fur, light, '', extra_back='', extra_front=collar)
    # ears must hang over the head sides: rebuild with ears drawn after head
    s = s.replace('<ellipse cx="200" cy="186"', ears + spot + '<ellipse cx="200" cy="186"', 1)
    # redraw eyes on top of spot
    s = s.replace('</g></svg>', eyes(158, 242, 160) + '</g></svg>')
    return s


def cat():
    fur, light = '#ffb15c', '#fff0dc'
    ears = ''
    for x, sgn in ((128, -1), (272, 1)):
        ears += f'<path d="M{x-34} 120 L{x+sgn*14} 46 L{x+34} 126 Z" fill="{fur}"/>'
        ears += f'<path d="M{x-16} 112 L{x+sgn*10} 72 L{x+16} 114 Z" fill="#ffc2cf" stroke="none"/>'
    stripes = ''.join(f'<path d="M{x} 82 q0 14 {d} 24" fill="none" stroke="#e0782a" stroke-width="7"/>'
                      for x, d in ((180, -4), (200, 0), (220, 4)))
    whiskers = ''.join(f'<path d="M{x1} {y1} L{x2} {y2}" stroke-width="3.5"/>'
                       for x1, y1, x2, y2 in ((150, 200, 98, 192), (150, 210, 100, 216), (250, 200, 302, 192), (250, 210, 300, 216)))
    tail = '<path d="M290 320 q80 -10 60 -90 q-6 -20 -22 -10" fill="none" stroke="#e0782a" stroke-width="26"/>' \
           '<path d="M290 320 q80 -10 60 -90 q-6 -20 -22 -10" fill="none" stroke="{f}" stroke-width="14"/>'.replace('{f}', fur)
    return plush(fur, light, ears, extra_front=stripes + whiskers, muzzle=False, nose='#ff8fa3', tail=tail)


def mouse():
    fur, light = '#b9bcc6', '#eef0f4'
    ears = ''.join(f'<circle cx="{x}" cy="88" r="48" fill="{fur}"/><circle cx="{x}" cy="92" r="28" fill="#ffc2cf" stroke="none"/>'
                   for x in (112, 288))
    tail = '<path d="M290 330 q70 10 70 -40 q0 -30 -30 -24" fill="none" stroke="#ff9fb0" stroke-width="9"/>'
    whiskers = ''.join(f'<path d="M{x1} {y1} L{x2} {y2}" stroke-width="3.5"/>'
                       for x1, y1, x2, y2 in ((156, 196, 104, 188), (156, 206, 106, 212), (244, 196, 296, 188), (244, 206, 294, 212)))
    return plush(fur, light, ears, extra_front=whiskers, muzzle=False, nose='#ff8fa3', tail=tail)


# ---------------------------------------------------------------- other toys
def ball():
    s = shadow(rx=110)
    s += ('<defs><clipPath id="b"><circle cx="200" cy="215" r="140"/></clipPath></defs>'
          '<g clip-path="url(#b)" stroke="none">'
          '<rect x="40" y="60" width="320" height="320" fill="#ff5a5f"/>'
          '<path d="M150 60 Q110 215 150 380 L230 380 Q190 215 230 60 Z" fill="#ffd23f"/>'
          '<path d="M300 60 Q260 215 300 380 L380 380 L380 60 Z" fill="#3fa7f5"/>'
          '<path d="M20 60 Q-20 215 20 380 L80 380 Q40 215 80 60 Z" fill="#46c37b"/>'
          '</g>'
          '<circle cx="200" cy="215" r="140" fill="none"/>'
          '<path d="M120 130 q30 -40 80 -46" fill="none" stroke="#fff" stroke-width="14" opacity=".6"/>')
    s += eyes(165, 235, 220, 15) + cheeks(135, 265, 252) + smile(200, 256)
    return svg(s)


def car():
    s = shadow(rx=150, cy=352)
    # cabin
    s += '<path d="M120 190 L150 120 Q156 108 170 108 L250 108 Q264 108 272 120 L300 190 Z" fill="#ff5a5f"/>'
    s += '<path d="M146 184 L166 132 Q170 126 178 126 L200 126 L200 184 Z" fill="#bfe6ff" stroke-width="5"/>'
    s += '<path d="M216 184 L216 126 L244 126 Q252 126 256 132 L276 184 Z" fill="#bfe6ff" stroke-width="5"/>'
    # body
    s += '<rect x="50" y="180" width="300" height="110" rx="42" fill="#ff5a5f"/>'
    s += '<rect x="40" y="250" width="40" height="22" rx="10" fill="#ffd23f" stroke-width="5"/>'
    s += '<rect x="320" y="250" width="40" height="22" rx="10" fill="#ffd23f" stroke-width="5"/>'
    s += '<circle cx="330" cy="214" r="13" fill="#fff6a8" stroke-width="5"/>'
    # wheels
    for x in (122, 278):
        s += f'<circle cx="{x}" cy="292" r="46" fill="#4a3f3a"/><circle cx="{x}" cy="292" r="18" fill="#d9d4cf" stroke-width="5"/>'
    s += eyes(170, 230, 228, 14) + cheeks(140, 260, 256, 15, 9) + smile(200, 258, 11)
    return svg(s)


def doll():
    """Original doll in a Tatar-style outfit: калфак cap, braids, ornamented dress."""
    skin, dress, trim = '#ffe0c7', '#e53950', '#fdd835'
    s = shadow(rx=110)
    # braids behind
    for x in (128, 272):
        s += f'<path d="M{x} 150 q-6 90 4 150" fill="none" stroke="{O}" stroke-width="30"/>'
        s += f'<path d="M{x} 150 q-6 90 4 150" fill="none" stroke="#6b3d22" stroke-width="18"/>'
        s += f'<circle cx="{x+4}" cy="304" r="12" fill="{trim}" stroke-width="5"/>'
    # dress (wide skirt)
    s += f'<path d="M150 210 L250 210 L320 352 Q200 372 80 352 Z" fill="{dress}"/>'
    s += f'<path d="M96 326 Q200 346 304 326" fill="none" stroke="{trim}" stroke-width="12"/>'
    s += ''.join(f'<circle cx="{x}" cy="{y}" r="6" fill="#fff" stroke="none"/>'
                 for x, y in ((140, 300), (200, 312), (260, 300), (170, 260), (230, 260)))
    # arms
    for x, r in ((132, 25), (268, -25)):
        s += f'<ellipse cx="{x}" cy="262" rx="18" ry="44" fill="{dress}" transform="rotate({r} {x} 262)"/>'
    for x in (108, 292):
        s += f'<circle cx="{x}" cy="300" r="15" fill="{skin}"/>'
    # head
    s += f'<circle cx="200" cy="150" r="80" fill="{skin}"/>'
    s += f'<path d="M122 140 Q130 76 200 72 Q270 76 278 140 Q240 110 200 112 Q160 110 122 140 Z" fill="#6b3d22"/>'
    # калфак (small cap with ornament)
    s += '<path d="M150 86 Q200 30 250 86 Q200 96 150 86 Z" fill="#fff8ee"/>'
    s += f'<path d="M176 74 q24 -18 48 0" fill="none" stroke="{dress}" stroke-width="5"/>'
    s += f'<circle cx="200" cy="58" r="7" fill="{trim}" stroke-width="4"/>'
    s += eyes(170, 230, 156, 14) + cheeks(146, 254, 186, 15, 9) + smile(200, 188, 10)
    return svg(s)


def block():
    """Wooden alphabet block with Ә."""
    s = shadow(rx=130)
    s += '<path d="M200 70 L330 130 L200 190 L70 130 Z" fill="#ffd23f"/>'        # top
    s += '<path d="M70 130 L200 190 L200 350 L70 290 Z" fill="#ff5a5f"/>'         # front-left
    s += '<path d="M330 130 L200 190 L200 350 L330 290 Z" fill="#3fa7f5"/>'       # front-right
    # letter on the left face (skewed text)
    s += ('<text x="0" y="0" font-family="Arial Rounded MT Bold, Arial, sans-serif" font-weight="900" font-size="120" '
          'fill="#fff" stroke="none" text-anchor="middle" transform="matrix(1 0.46 0 1 135 300)">Ә</text>')
    # star on the right face
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        r = 42 if i % 2 == 0 else 18
        pts.append((265 + r * math.cos(a), 240 + r * math.sin(a) - (265 + r * math.cos(a) - 265) * 0.46))
    s += '<path d="M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts) + ' Z" fill="#fff" stroke-width="4"/>'
    s += '<path d="M120 122 L200 86" stroke="#fff" stroke-width="8" opacity=".6" fill="none"/>'
    return svg(s)


def balloon():
    s = shadow(rx=70, cy=380)
    s += '<path d="M200 300 q-24 26 6 50 q24 20 -4 40" fill="none" stroke-width="4"/>'
    s += '<path d="M186 300 h28 l-8 -16 h-12 Z" fill="#3fa7f5" stroke-width="5"/>'
    s += '<ellipse cx="200" cy="164" rx="112" ry="128" fill="#3fa7f5"/>'
    s += '<ellipse cx="148" cy="104" rx="20" ry="38" fill="#fff" opacity=".5" stroke="none" transform="rotate(-25 148 104)"/>'
    s += eyes(165, 235, 170, 15) + cheeks(135, 265, 202) + smile(200, 206)
    return svg(s)


def shop():
    """Cover: a little toy-shop stall with an awning."""
    s = shadow(rx=160)
    s += '<rect x="60" y="150" width="280" height="210" rx="14" fill="#fff4dc"/>'
    s += '<rect x="90" y="250" width="220" height="110" fill="#c98b55"/>'
    # awning
    cols = ['#ff5a5f', '#fff', '#ff5a5f', '#fff', '#ff5a5f']
    for i, c in enumerate(cols):
        x = 40 + i * 64
        s += f'<path d="M{x} 100 h64 v58 a32 32 0 0 1 -64 0 Z" fill="{c}"/>'
    s += '<rect x="34" y="84" width="332" height="24" rx="10" fill="#ff5a5f"/>'
    # toys on the counter
    s += '<circle cx="140" cy="222" r="30" fill="#ffd23f"/><path d="M128 194 q-10 28 0 56" stroke="#ff5a5f" stroke-width="10" fill="none"/>'
    s += '<rect x="186" y="196" width="50" height="50" rx="6" fill="#3fa7f5"/>'
    s += '<circle cx="280" cy="216" r="22" fill="#c08552"/><circle cx="264" cy="196" r="10" fill="#c08552"/><circle cx="296" cy="196" r="10" fill="#c08552"/>'
    s += '<circle cx="274" cy="214" r="3" fill="#3b2a22" stroke="none"/><circle cx="286" cy="214" r="3" fill="#3b2a22" stroke="none"/>'
    s += '<path d="M268 234 h24 v12 h-24 Z" fill="#c08552" stroke-width="5"/>'
    return svg(s)


FILES = {
    'tup': ball, 'mashina': car, 'kurchak': doll, 'ayu': teddy, 'kuyan': bunny,
    'et': dog, 'pesi': cat, 'tychkan': mouse, 'shakmak': block, 'shar': balloon, 'kibet': shop,
}

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for name, fn in FILES.items():
        with open(os.path.join(OUT, f'{name}.svg'), 'w', encoding='utf-8') as f:
            f.write(fn())
    print('wrote', list(FILES))
