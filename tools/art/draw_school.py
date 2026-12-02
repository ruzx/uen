"""School things for the "Мәктәп" pack, SVG 400x400, house kawaii style.

Run:  python tools/art/draw_school.py   → writes packs/mektep/img/*.svg
Pen and pencil are deliberately different (blue plastic pen with cap and clip vs. yellow
hexagonal pencil with a sharpened wooden tip), so children can tell каләм from карандаш.
"""
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'packs', 'mektep', 'img')
O = '#3b2a22'
SW = 7


def svg(body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">'
            f'<g stroke="{O}" stroke-width="{SW}" stroke-linejoin="round" stroke-linecap="round">{body}</g></svg>')


def shadow(cx=200, cy=372, rx=130):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="14" fill="#000" opacity=".08" stroke="none"/>'


def eyes(x1, x2, y, r=14):
    s = ''
    for x in (x1, x2):
        s += (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{O}" stroke="none"/>'
              f'<circle cx="{x+4}" cy="{y-5}" r="{r*0.38:.1f}" fill="#fff" stroke="none"/>'
              f'<circle cx="{x-4}" cy="{y+5}" r="{r*0.16:.1f}" fill="#fff" stroke="none"/>')
    return s


def cheeks(x1, x2, y, rx=15, ry=9):
    return ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#ff8fa3" opacity=".55" stroke="none"/>'
                   for x in (x1, x2))


def smile(cx, cy, w=11, sw=5):
    return f'<path d="M{cx-w} {cy} q{w/2} {w*0.7} {w} 0 q{w/2} {w*0.7} {w} 0" fill="none" stroke-width="{sw}"/>'


def face(cx, cy, gap=30, r=13):
    return eyes(cx - gap, cx + gap, cy, r) + cheeks(cx - gap - 24, cx + gap + 24, cy + 26) + smile(cx, cy + 26)


def rot(deg, cx=200, cy=200):
    return f'transform="rotate({deg} {cx} {cy})"'


# ---------------------------------------------------------------- items
def pen():          # каләм
    s = shadow(rx=120)
    s += f'<g {rot(-40)}>'
    s += '<path d="M200 336 L178 296 L222 296 Z" fill="#d9d4cf"/>'                      # metal tip
    s += '<circle cx="200" cy="338" r="4" fill="#1e5fb4" stroke="none"/>'
    s += '<rect x="160" y="150" width="80" height="150" rx="16" fill="#3fa7f5"/>'      # body
    s += '<rect x="166" y="256" width="68" height="40" rx="8" fill="#1e5fb4" stroke-width="5"/>'  # grip
    s += '<rect x="154" y="62" width="92" height="104" rx="22" fill="#1e5fb4"/>'       # cap
    s += '<path d="M242 80 h14 v86 q0 10 -10 10" fill="#c9d3dd" stroke-width="5"/>'    # clip
    s += face(200, 204, 19, 11)
    s += '</g>'
    return svg(s)


def book():         # китап
    s = shadow(rx=135)
    s += '<path d="M90 110 h220 q14 0 14 14 v210 q0 14 -14 14 h-220 Z" fill="#fff8ea"/>'  # pages block
    s += ''.join(f'<path d="M300 {y} h16" stroke-width="3" opacity=".4"/>' for y in range(130, 340, 18))
    s += '<rect x="70" y="92" width="232" height="250" rx="16" fill="#e53950"/>'           # cover
    s += '<rect x="70" y="92" width="34" height="250" rx="12" fill="#b8263b"/>'            # spine
    s += '<rect x="130" y="122" width="148" height="44" rx="10" fill="#fdd835" stroke-width="5"/>'
    s += '<path d="M150 144 h108" stroke-width="5" opacity=".6"/>'
    s += face(204, 230, 34, 15)
    return svg(s)


def notebook():     # дәфтәр (thin, spiral, lined label)
    s = shadow(rx=125)
    s += '<rect x="92" y="70" width="230" height="290" rx="14" fill="#46c37b"/>'
    s += '<rect x="132" y="104" width="160" height="88" rx="10" fill="#fff" stroke-width="5"/>'
    s += ''.join(f'<path d="M146 {y} h132" stroke="#9ccfff" stroke-width="4"/>' for y in (130, 150, 170))
    for y in range(92, 350, 34):                                                           # spiral rings
        s += f'<path d="M80 {y} q-18 6 0 14 h26" fill="none" stroke-width="6"/>'
    s += face(212, 262, 32, 14)
    return svg(s)


def eraser():       # бетергеч
    s = shadow(rx=135, cy=346)
    s += '<path d="M60 200 L280 140 L340 170 L340 270 L120 330 L60 300 Z" fill="#f7a8c0"/>'   # box outline base
    s += '<path d="M60 200 L280 140 L340 170 L120 230 Z" fill="#ffd0de"/>'                     # top
    s += '<path d="M120 230 L340 170 L340 270 L120 330 Z" fill="#f78fb3"/>'                    # front
    s += '<path d="M60 200 L120 230 L120 330 L60 300 Z" fill="#e5759c"/>'                      # side
    s += '<path d="M240 200 L340 172 L340 270 L240 297 Z" fill="#7cc6fe" stroke-width="5"/>'   # blue half
    s += eyes(158, 208, 262, 13) + cheeks(142, 224, 290, 13, 8) + smile(183, 288, 10)
    s += '<path d="M290 112 q14 -10 28 0 M308 96 q10 -10 20 -2" fill="none" stroke-width="4" opacity=".5"/>'  # rubbed crumbs
    return svg(s)


def pencil():       # гади карандаш
    s = shadow(rx=120)
    s += f'<g {rot(-40)}>'
    s += '<path d="M160 290 L200 356 L240 290 Z" fill="#f3d2a2"/>'                       # wood tip
    s += '<path d="M189 338 L200 356 L211 338 Z" fill="#4a3f3a" stroke-width="4"/>'      # graphite
    s += '<rect x="160" y="96" width="80" height="196" fill="#fdd835"/>'                  # body
    s += '<path d="M186 96 v196 M214 96 v196" stroke="#e0b400" stroke-width="5"/>'        # hex facets
    s += '<rect x="158" y="72" width="84" height="30" fill="#c9d3dd" stroke-width="5"/>'  # ferrule
    s += '<path d="M160 72 v-18 q0 -18 18 -18 h44 q18 0 18 18 v18 Z" fill="#ff8fa3"/>'   # eraser end
    s += face(200, 186, 19, 11)
    s += '</g>'
    return svg(s)


def colored_pencils():  # төсле карандашлар — a fan of pencils in a cup
    s = shadow(rx=110)
    cols = ['#e53935', '#fb8c00', '#fdd835', '#43a047', '#1e88e5', '#8e24aa']
    for i, c in enumerate(cols):
        a = -30 + i * 12
        s += f'<g {rot(a, 200, 330)}>'
        s += f'<rect x="184" y="70" width="32" height="200" fill="{c}" stroke-width="5"/>'
        s += f'<path d="M184 70 L200 34 L216 70 Z" fill="#f3d2a2" stroke-width="5"/>'
        s += f'<path d="M194 48 L200 34 L206 48 Z" fill="{c}" stroke-width="4"/>'
        s += '</g>'
    s += '<path d="M120 230 h160 l-16 128 h-128 Z" fill="#7cc6fe"/>'                     # cup
    s += '<path d="M120 230 h160" stroke-width="9"/>'
    s += face(200, 284, 28, 13)
    return svg(s)


def backpack():     # букча
    s = shadow(rx=125)
    s += '<path d="M150 96 q0 -46 50 -46 q50 0 50 46" fill="none" stroke-width="16"/>'      # handle
    s += '<path d="M150 96 q0 -46 50 -46 q50 0 50 46" fill="none" stroke="#e86f1c" stroke-width="6"/>'
    s += '<rect x="84" y="90" width="232" height="270" rx="56" fill="#fb8c00"/>'
    s += '<path d="M84 160 q116 -40 232 0" fill="none" stroke-width="6"/>'                  # flap edge
    s += '<path d="M84 160 q116 -40 232 0 v-14 q0 -56 -56 -56 h-120 q-56 0 -56 56 Z" fill="#e86f1c"/>'
    s += '<rect x="186" y="150" width="28" height="34" rx="6" fill="#fdd835" stroke-width="5"/>'  # buckle
    s += '<rect x="122" y="262" width="156" height="80" rx="24" fill="#ffb15c"/>'           # pocket
    s += '<path d="M140 286 h120" stroke-width="4" stroke-dasharray="8 8" opacity=".6"/>'
    s += eyes(168, 232, 212, 14) + cheeks(138, 262, 238) + smile(200, 240)
    return svg(s)


def chalk():        # акбур
    s = shadow(rx=120)
    s += ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity=".9" stroke-width="3"/>'
                 for x, y, r in ((96, 330, 8), (120, 346, 5), (300, 338, 6), (318, 322, 4)))
    # small stick behind
    s += f'<g {rot(-25, 260, 230)}>'
    s += '<rect x="220" y="140" width="56" height="170" rx="24" fill="#f0f0f0"/>'
    s += '<path d="M220 168 q28 12 56 0" fill="none" stroke-width="4" opacity=".4"/>'
    s += '</g>'
    # big stick with a face
    s += f'<g {rot(15, 170, 230)}>'
    s += '<rect x="120" y="96" width="96" height="250" rx="44" fill="#ffffff"/>'
    s += '<path d="M126 130 q42 16 84 0" fill="none" stroke-width="4" opacity=".35"/>'
    s += face(168, 220, 22, 12)
    s += '</g>'
    return svg(s)


def board():        # такта
    s = shadow(rx=165)
    s += '<path d="M120 330 l-20 40 M280 330 l20 40" stroke-width="12"/>'                  # legs
    s += '<rect x="36" y="70" width="328" height="250" rx="16" fill="#c98b55"/>'            # frame
    s += '<rect x="58" y="92" width="284" height="196" rx="8" fill="#2f6f57"/>'             # board
    s += '<rect x="48" y="300" width="304" height="20" rx="8" fill="#a8703f" stroke-width="5"/>'  # tray
    s += '<rect x="250" y="292" width="40" height="12" rx="6" fill="#fff" stroke-width="4"/>'
    chalk_w = 'fill="none" stroke="#f4f4f4" stroke-width="7"'
    # "А Ә" written in chalk (drawn as paths, no fonts)
    s += f'<path d="M90 190 l24 -66 l24 66 M100 166 h28" {chalk_w}/>'                         # А
    s += f'<path d="M160 136 q30 -18 44 10 q12 36 -16 46 q-30 6 -30 -22 h46" {chalk_w}/>'     # Ә
    s += f'<path d="M100 236 q30 -30 60 0 q30 30 60 0 q30 -30 60 0 q20 20 40 0" {chalk_w} opacity=".85"/>'
    s += f'<path d="M300 130 l6 12 l13 2 l-10 9 l3 13 l-12 -6 l-12 6 l3 -13 l-10 -9 l13 -2 Z" fill="#fdd835" stroke="none"/>'
    return svg(s)


def school():       # cover: a small school house with a bell
    s = shadow(rx=170)
    s += '<rect x="70" y="170" width="260" height="190" fill="#ffe7b8"/>'
    s += '<path d="M50 180 L200 70 L350 180 Z" fill="#e53950"/>'
    s += '<circle cx="200" cy="140" r="22" fill="#fdd835"/><path d="M200 128 v12 h9" fill="none" stroke-width="5"/>'
    s += '<rect x="170" y="270" width="60" height="90" rx="6" fill="#c98b55"/>'
    for x in (100, 254):
        s += f'<rect x="{x}" y="210" width="46" height="46" rx="6" fill="#bfe6ff" stroke-width="6"/>'
        s += f'<path d="M{x+23} 210 v46 M{x} 233 h46" stroke-width="4"/>'
    s += '<path d="M200 70 v-36" stroke-width="6"/><path d="M200 34 h40 l-10 12 l10 12 h-40" fill="#46c37b" stroke-width="5"/>'
    return svg(s)


FILES = {
    'kalam': pen, 'kitap': book, 'daftar': notebook, 'betergech': eraser, 'gadi_karandash': pencil,
    'tosle_karandashlar': colored_pencils, 'bukcha': backpack, 'akbur': chalk, 'takta': board, 'mektep': school,
}

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for name, fn in FILES.items():
        with open(os.path.join(OUT, f'{name}.svg'), 'w', encoding='utf-8') as f:
            f.write(fn())
    print('wrote', list(FILES))
