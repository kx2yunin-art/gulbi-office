"""Builds the GULBI office scene (inline SVG) for gulbi-office/index.html.

2026-11-29 개편:
  · 뒷벽 책장 제거 → GULBI 1안 브랜드 마크(클래식 헤리티지 엠블럼) 액자
  · 오피스 내부 크리스마스(가랜드·전구·트리·선물)
  · 보리·망고·체리 데스크·의자를 모던 스타일로 교체
핀 좌표(status.json rooms x/y)에 오브젝트를 맞춘다.
"""
import math
import random

W = H = 1100
rnd = random.Random(20261129)

# ---------------------------------------------------------------- palette
NAVY = "#14213D"; NAVY_D = "#0E1830"; NAVY_L = "#1E2F52"
GOLD = "#D4AF37"; GOLD_L = "#EAD083"; GOLD_D = "#A8801E"
IVORY = "#F8F6F0"
WALL = "#F7EFE1"; WALL_D = "#EBDDC6"; WALL_HI = "#FDF9F1"
FLOOR = "#C89A69"; FLOOR_D = "#B08052"; FLOOR_L = "#D8AE7E"
WOOD = "#5B4030"; WOOD_L = "#6E4E3A"; WOOD_D = "#402B20"
STEEL = "#2C313A"; STEEL_L = "#454C57"
GREEN = "#2F5D43"; GREEN_L = "#437A58"; GREEN_D = "#1F4030"
RED = "#A6302C"; RED_L = "#C75146"
BORI = "#7FB6E3"; MANGO = "#F0C24B"; CHERRY = "#D8513F"

parts = []


def add(s):
    parts.append(s)


def n(v):
    return f"{v:.1f}"


# ---------------------------------------------------------------- brand mark
FISH_BODY = (
    "M 4,34 C 12,26 22,21 38,18 C 62,13.5 96,13 124,18 C 136,20.4 146,24 150,28.5 "
    "C 157,21 169,11 183,0 C 172,13 162,27 154,34 "
    "C 162,41 172,55 183,68 C 169,57 157,45 150,40.5 "
    "C 138,49 112,55 84,55 C 52,55 22,49 10,42 C 6.5,40 4.5,37 4,34 Z"
)
FISH_DORSAL = "M 68,14.9 C 76,2 90,-2 102,3.5 C 99,8 95,12.5 92,16 Z"


def arc_text(txt, r, cx=100, cy=100, size=7.4, ls=2.3, color=GOLD, opacity=0.92, start=0.0):
    step_px = size * 0.66 + ls
    step = math.degrees(step_px / r)
    total = step * (len(txt) - 1)
    out = []
    for i, ch in enumerate(txt):
        if ch == " ":
            continue
        a = start - total / 2 + i * step
        x = cx + r * math.sin(math.radians(a))
        y = cy - r * math.cos(math.radians(a))
        out.append(
            f'<text x="{x:.2f}" y="{y:.2f}" transform="rotate({a:.3f} {x:.2f} {y:.2f})" '
            f'font-family="Cinzel" font-size="{size}" fill="{color}" opacity="{opacity}" '
            f'text-anchor="middle" dominant-baseline="middle">{ch}</text>'
        )
    return "".join(out)


def emblem(cx, cy, R):
    """GULBI 1안 클래식 헤리티지 엠블럼 (200x200 원본을 R 반지름으로 스케일)."""
    s = R / 100.0
    fish_s = 0.62
    fish = (
        f'<g transform="translate({100 - 181 * fish_s / 2:.2f},{110 - 80 * fish_s / 2 + 4:.2f}) '
        f'scale({fish_s})">'
        f'<path d="{FISH_BODY}" fill="{GOLD}"/><path d="{FISH_DORSAL}" fill="{GOLD}"/>'
        f'<circle cx="24" cy="30.6" r="2.1" fill="{NAVY_D}"/></g>'
    )
    crown = (
        f'<g><path d="M 100,58.5 L 108,67 L 100,75.5 L 92,67 Z" fill="none" stroke="{GOLD}" '
        f'stroke-width="1.05" stroke-linejoin="round"/><circle cx="100" cy="67" r="1.5" fill="{GOLD}"/></g>'
    )
    return (
        f'<g transform="translate({cx - 100 * s:.2f},{cy - 100 * s:.2f}) scale({s:.4f})" aria-hidden="true">'
        f'<circle cx="100" cy="100" r="96.5" fill="none" stroke="{GOLD}" stroke-width="1.5" opacity="0.95"/>'
        f'<circle cx="100" cy="100" r="90" fill="none" stroke="{GOLD}" stroke-width="0.7" opacity="0.55"/>'
        f'<circle cx="100" cy="100" r="84.5" fill="none" stroke="{GOLD}" stroke-width="0.35" opacity="0.30"/>'
        f'{arc_text("GULBI HOLDINGS", 76.5, size=7.4, ls=2.4)}{crown}{fish}'
        f'<text x="100" y="163" font-family="Cinzel" font-size="6.2" letter-spacing="2.2" '
        f'fill="{GOLD}" text-anchor="middle" opacity="0.78">SEOUL · 2026</text>'
        f"</g>"
    )


# ---------------------------------------------------------------- defs
add(
    f"""<defs>
  <linearGradient id="gWall" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="{WALL_HI}"/><stop offset="0.5" stop-color="{WALL}"/>
    <stop offset="1" stop-color="{WALL_D}"/></linearGradient>
  <linearGradient id="gWallSide" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#E7D9C0"/><stop offset="0.25" stop-color="#EFE3CC"/>
    <stop offset="1" stop-color="#F3E9D6"/></linearGradient>
  <linearGradient id="gFloor" x1="0" y1="0" x2="0.15" y2="1">
    <stop offset="0" stop-color="{FLOOR_L}"/><stop offset="0.42" stop-color="{FLOOR}"/>
    <stop offset="1" stop-color="{FLOOR_D}"/></linearGradient>
  <linearGradient id="gWoodTop" x1="0" y1="0" x2="0.25" y2="1">
    <stop offset="0" stop-color="#8A6549"/><stop offset="0.5" stop-color="#6B4A34"/>
    <stop offset="1" stop-color="#533826"/></linearGradient>
  <linearGradient id="gWoodFace" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#6A4933"/><stop offset="1" stop-color="#4C3222"/></linearGradient>
  <linearGradient id="gOakTop" x1="0" y1="0" x2="0.3" y2="1">
    <stop offset="0" stop-color="#C69B70"/><stop offset="0.55" stop-color="#A67B54"/>
    <stop offset="1" stop-color="#8A6446"/></linearGradient>
  <linearGradient id="gNavy" x1="0" y1="0" x2="0.4" y2="1">
    <stop offset="0" stop-color="{NAVY_L}"/><stop offset="0.55" stop-color="{NAVY}"/>
    <stop offset="1" stop-color="{NAVY_D}"/></linearGradient>
  <linearGradient id="gGold" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{GOLD_D}"/><stop offset="0.35" stop-color="{GOLD_L}"/>
    <stop offset="0.62" stop-color="{GOLD}"/><stop offset="1" stop-color="{GOLD_D}"/></linearGradient>
  <linearGradient id="gScreen" x1="0" y1="0" x2="0.6" y2="1">
    <stop offset="0" stop-color="#2B3A58"/><stop offset="1" stop-color="#141C2F"/></linearGradient>
  <linearGradient id="gTree" x1="0" y1="0" x2="0.5" y2="1">
    <stop offset="0" stop-color="{GREEN_L}"/><stop offset="1" stop-color="{GREEN_D}"/></linearGradient>
  <linearGradient id="gSeat" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#F4EAD7"/><stop offset="1" stop-color="#E3D5BB"/></linearGradient>
  <radialGradient id="gGlow" cx="0.5" cy="0.5" r="0.5">
    <stop offset="0" stop-color="#FFE9B0" stop-opacity="0.95"/>
    <stop offset="0.35" stop-color="#FFD98A" stop-opacity="0.42"/>
    <stop offset="1" stop-color="#FFD98A" stop-opacity="0"/></radialGradient>
  <radialGradient id="gLamp" cx="0.5" cy="0.12" r="0.8">
    <stop offset="0" stop-color="#FFF1C8" stop-opacity="0.42"/>
    <stop offset="1" stop-color="#FFF1C8" stop-opacity="0"/></radialGradient>
  <linearGradient id="gRug" x1="0" y1="0" x2="0.2" y2="1">
    <stop offset="0" stop-color="#FDF7EB"/><stop offset="1" stop-color="#EFE1C8"/></linearGradient>
  <radialGradient id="gVig" cx="0.5" cy="0.42" r="0.72">
    <stop offset="0.55" stop-color="#3B2A18" stop-opacity="0"/>
    <stop offset="1" stop-color="#3B2A18" stop-opacity="0.10"/></radialGradient>
  <filter id="fBlur" x="-60%" y="-60%" width="220%" height="220%">
    <feGaussianBlur stdDeviation="6"/></filter>
  <filter id="fBlurSm" x="-60%" y="-60%" width="220%" height="220%">
    <feGaussianBlur stdDeviation="2.4"/></filter>
</defs>"""
)

# ---------------------------------------------------------------- 방
add('<g id="room">')
add('<rect x="34" y="62" width="1032" height="1000" rx="46" fill="#FBF3E4"/>')
add('<rect x="34" y="62" width="1032" height="1000" rx="46" fill="none" stroke="#E7D6BA" stroke-width="2"/>')
# 벽 (뒷벽 + 좌우 사이드 벽 살짝)
add('<rect x="52" y="76" width="996" height="372" rx="26" fill="url(#gWall)"/>')
add('<rect x="52" y="76" width="996" height="372" rx="26" fill="none" stroke="#E3D2B4" stroke-width="1.6" opacity="0.7"/>')
add('<rect x="52" y="76" width="996" height="14" rx="7" fill="#F3E8D3"/>')
add(f'<line x1="62" y1="92" x2="1038" y2="92" stroke="{GOLD_D}" stroke-width="1.1" opacity="0.35"/>')
# 걸레받이
add('<rect x="52" y="424" width="996" height="28" fill="#E5D4B6"/>')
add('<rect x="52" y="424" width="996" height="4" fill="#F6EBD7"/>')
add('<line x1="52" y1="452" x2="1048" y2="452" stroke="#D5BF9B" stroke-width="2"/>')
# 바닥
add('<path d="M 52,452 L 1048,452 L 1080,1052 L 20,1052 Z" fill="url(#gFloor)"/>')
for i in range(22):
    t = i / 21.0
    y = 452 + t ** 1.16 * 600
    left = 52 - t * 32
    right = 1048 + t * 32
    add(f'<line x1="{n(left)}" y1="{n(y)}" x2="{n(right)}" y2="{n(y)}" stroke="#AD7F53" '
        f'stroke-width="{0.9 + t * 1.1:.2f}" opacity="{0.16 + 0.14 * t:.2f}"/>')
for i in range(8):
    x = 110 + i * 126
    add(f'<path d="M {x},452 L {x - (x - 550) * 0.05:.0f},1052" stroke="#9C6F45" stroke-width="1" opacity="0.10"/>')
add(f'<path d="M 470,452 L 800,452 L 880,760 L 380,760 Z" fill="#FFF3DC" opacity="0.13" filter="url(#fBlur)"/>')
add('</g>')

# 벽 패널 몰딩 (클래식 헤리티지 벽면)
for gx0, gx1 in ((116, 386), (714, 984)):
    add(f'<rect x="{gx0}" y="150" width="{gx1-gx0}" height="258" fill="#FFFFFF" opacity="0.16" rx="3"/>')
    add(f'<rect x="{gx0}" y="{150}" width="{gx1-gx0}" height="258" rx="3" fill="none" stroke="{GOLD_D}" stroke-width="1" opacity="0.22"/>')
    add(f'<rect x="{gx0+7}" y="{157}" width="{gx1-gx0-14}" height="244" rx="2" fill="none" stroke="{GOLD_D}" stroke-width="0.7" opacity="0.14"/>')

# ---------------------------------------------------------------- 브랜드 마크 액자
add('<g id="brandframe">')
px, py, pw, ph = 434, 156, 244, 222
add(f'<ellipse cx="{px+pw/2}" cy="{py+ph+16}" rx="{pw*0.5}" ry="14" fill="#8A6A45" opacity="0.12" filter="url(#fBlur)"/>')
add(f'<rect x="{px-7}" y="{py-7}" width="{pw+14}" height="{ph+14}" rx="10" fill="#6B4A2A" opacity="0.22" filter="url(#fBlur)"/>')
add(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="6" fill="url(#gGold)"/>')
add(f'<rect x="{px+3}" y="{py+3}" width="{pw-6}" height="{ph-6}" rx="4" fill="none" stroke="#FFF6D2" stroke-width="1" opacity="0.55"/>')
add(f'<rect x="{px+8}" y="{py+8}" width="{pw-16}" height="{ph-16}" rx="3" fill="url(#gNavy)"/>')
add(f'<rect x="{px+8}" y="{py+8}" width="{pw-16}" height="{ph-16}" rx="3" fill="url(#gNavy)"/>')
add(f'<rect x="{px+13}" y="{py+13}" width="{pw-26}" height="{ph-26}" rx="2" fill="none" '
    f'stroke="{GOLD}" stroke-width="0.9" opacity="0.45"/>')
add(f'<rect x="{px+10}" y="{py+10}" width="{pw-20}" height="{ph-20}" rx="3" fill="#FFFFFF" opacity="0.03"/>')
add(emblem(px + pw / 2, py + ph / 2 - 2, 90))
add('</g>')

# 액자 위 스포트라이트(황동)
add('<g id="picturelight">')
add(f'<ellipse cx="556" cy="{py+ph-24}" rx="150" ry="104" fill="url(#gLamp)" opacity="0.6"/>')
add(f'<rect x="522" y="122" width="68" height="6" rx="3" fill="url(#gGold)"/>')
add(f'<path d="M 530,128 L 540,112 L 572,112 L 582,128 Z" fill="{GOLD_D}"/>')
add(f'<path d="M 540,112 L 572,112 L 570,116 L 542,116 Z" fill="{GOLD_L}" opacity="0.9"/>')
add(f'<ellipse cx="556" cy="129" rx="24" ry="4" fill="#FFF3CB" opacity="0.55"/>')
add('</g>')

# ---------------------------------------------------------------- 가랜드
def garland():
    add('<g id="garland">')
    x0, x1, ytop = 62, 1038, 106
    swags = 7
    span = (x1 - x0) / swags
    dip = 46
    segs = []
    for i in range(swags):
        xa = x0 + i * span
        xb = xa + span
        segs.append((xa, ytop, (xa + xb) / 2, ytop + dip, xb, ytop))
    d = f"M {x0},{ytop} " + " ".join(f"Q {n(qx)},{n(qy)} {n(xb)},{n(yb)}" for _, _, qx, qy, xb, yb in segs)
    add(f'<path d="{d}" fill="none" stroke="{GREEN_D}" stroke-width="9" stroke-linecap="round" opacity="0.45"/>')
    add(f'<path d="{d}" fill="none" stroke="{GREEN}" stroke-width="4.4" stroke-linecap="round"/>')

    def pt_on(seg, u):
        xa, ya, qx, qy, xb, yb = seg
        x = (1 - u) ** 2 * xa + 2 * (1 - u) * u * qx + u * u * xb
        y = (1 - u) ** 2 * ya + 2 * (1 - u) * u * qy + u * u * yb
        ang = math.degrees(math.atan2(2 * (1 - u) * (qy - ya) + 2 * u * (yb - qy),
                                      2 * (1 - u) * (qx - xa) + 2 * u * (xb - qx)))
        return x, y, ang

    for i in range(190):
        seg = segs[i % swags]
        u = rnd.random()
        x, y, ang = pt_on(seg, u)
        jx, jy = rnd.uniform(-4, 4), rnd.uniform(-3, 8)
        L = rnd.uniform(5.5, 9.5)
        col = rnd.choice([GREEN, GREEN_L, GREEN_D])
        add(f'<ellipse cx="{n(x+jx)}" cy="{n(y+jy)}" rx="{n(L)}" ry="{n(L*0.40)}" '
            f'transform="rotate({n(ang+rnd.uniform(-40,40))} {n(x+jx)} {n(y+jy)})" fill="{col}" opacity="0.95"/>')
    for i in range(18):
        seg = segs[i % swags]
        x, y, ang = pt_on(seg, 0.5)
        x += rnd.uniform(-26, 26)
        y += 8
        col = RED if i % 2 == 0 else GOLD
        add(f'<circle cx="{n(x)}" cy="{n(y)}" r="5.4" fill="{col}"/>')
        add(f'<circle cx="{n(x-1.6)}" cy="{n(y-1.9)}" r="1.4" fill="#FFFFFF" opacity="0.6"/>')
    for i in range(32):
        seg = segs[i % swags]
        u = ((i // swags) + 0.5) / 4.6
        x, y, ang = pt_on(seg, u)
        add(f'<circle cx="{n(x)}" cy="{n(y+2)}" r="15" fill="url(#gGlow)" opacity="0.55"/>')
        add(f'<circle cx="{n(x)}" cy="{n(y+2)}" r="2.9" fill="#FFF7DC"/>')
    add('</g>')


garland()


def wreath(cx, cy, r=52):
    add('<g>')
    add(f'<circle cx="{cx}" cy="{cy}" r="{r+6}" fill="#8A6A45" opacity="0.12" filter="url(#fBlur)"/>')
    for i in range(58):
        a = i / 58.0 * math.pi * 2
        rr = r + rnd.uniform(-9, 9)
        x = cx + math.cos(a) * rr
        y = cy + math.sin(a) * rr * 0.98
        L = rnd.uniform(7, 12)
        add(f'<ellipse cx="{n(x)}" cy="{n(y)}" rx="{n(L)}" ry="{n(L*0.40)}" '
            f'transform="rotate({n(math.degrees(a)+rnd.uniform(-45,45))} {n(x)} {n(y)})" '
            f'fill="{rnd.choice([GREEN, GREEN_L, GREEN_D])}"/>')
    for i, a in enumerate([-0.75, 0.45, 2.35, 3.85]):
        x = cx + math.cos(a) * (r + 2); y = cy + math.sin(a) * (r + 2)
        add(f'<circle cx="{n(x)}" cy="{n(y)}" r="5.8" fill="{RED if i % 2 else GOLD}"/>')
        add(f'<circle cx="{n(x-1.7)}" cy="{n(y-1.9)}" r="1.4" fill="#fff" opacity="0.55"/>')
    add(f'<path d="M {cx},{cy+r-6} c -18,-1 -25,12 -11,15 c 6.5,1.4 11,-3.6 11,-7.8 '
        f'c 0,4.2 4.5,9.2 11,7.8 c 14,-3 7,-16 -11,-15 Z" fill="{RED_L}"/>')
    add(f'<circle cx="{cx}" cy="{cy+r-3}" r="5.4" fill="url(#gGold)"/>')
    add(f'<path d="M {cx-4},{cy+r-6} l -13,-9 M {cx+4},{cy+r-6} l 13,-9" stroke="{RED_L}" stroke-width="4" '
        f'stroke-linecap="round" opacity="0.9"/>')
    add('</g>')


wreath(251, 268, 58)
wreath(849, 268, 58)

# ---------------------------------------------------------------- 헬퍼
def shadow(cx, cy, rx, ry, op=0.16):
    add(f'<ellipse cx="{n(cx)}" cy="{n(cy)}" rx="{n(rx)}" ry="{n(ry)}" fill="#6B4527" opacity="{op}" filter="url(#fBlur)"/>')


def gift(cx, by, w, h, col, ribbon=GOLD, lid=True):
    add(f'<rect x="{n(cx-w/2+3)}" y="{n(by-4)}" width="{n(w)}" height="6" rx="3" fill="#6B4527" opacity="0.18" filter="url(#fBlurSm)"/>')
    add(f'<rect x="{n(cx-w/2)}" y="{n(by-h)}" width="{n(w)}" height="{n(h)}" rx="3" fill="{col}"/>')
    add(f'<rect x="{n(cx-w/2)}" y="{n(by-h)}" width="{n(w*0.5)}" height="{n(h)}" rx="3" fill="#FFFFFF" opacity="0.08"/>')
    add(f'<rect x="{n(cx-w/2)}" y="{n(by-h)}" width="{n(w)}" height="{n(h)}" rx="3" fill="none" stroke="#00000022"/>')
    add(f'<rect x="{n(cx-4)}" y="{n(by-h)}" width="8" height="{n(h)}" fill="{ribbon}" opacity="0.92"/>')
    if lid:
        add(f'<rect x="{n(cx-w/2-2)}" y="{n(by-h-7)}" width="{n(w+4)}" height="9" rx="2" fill="{col}"/>')
        add(f'<rect x="{n(cx-w/2-2)}" y="{n(by-h-7)}" width="{n(w+4)}" height="9" rx="2" fill="#ffffff" opacity="0.16"/>')
        add(f'<path d="M {n(cx-10)},{n(by-h-7)} q 10,-13 10,-2 q 0,-11 10,2 q -10,4 -20,0 Z" fill="{ribbon}"/>')
        add(f'<circle cx="{n(cx)}" cy="{n(by-h-8)}" r="2.6" fill="{ribbon}"/>')


def floor_lamp(cx, by, h=210):
    """황동 플로어 램프 — 벽모서리 따뜻한 불빛."""
    add(f'<g>')
    add(f'<ellipse cx="{n(cx)}" cy="{n(by+1)}" rx="26" ry="8" fill="#6B4527" opacity="0.18" filter="url(#fBlurSm)"/>')
    add(f'<ellipse cx="{n(cx)}" cy="{n(by)}" rx="19" ry="5.5" fill="{GOLD_D}"/>')
    add(f'<rect x="{n(cx-2)}" y="{n(by-h)}" width="4" height="{n(h)}" fill="{GOLD_D}"/>')
    add(f'<rect x="{n(cx-2)}" y="{n(by-h)}" width="1.6" height="{n(h)}" fill="{GOLD_L}" opacity="0.7"/>')
    add(f'<circle cx="{n(cx)}" cy="{n(by-h+16)}" r="60" fill="url(#gGlow)" opacity="0.5"/>')
    add(f'<path d="M {n(cx-26)},{n(by-h+14)} L {n(cx-20)},{n(by-h-3)} Q {n(cx)},{n(by-h-16)} {n(cx+20)},{n(by-h-3)} L {n(cx+26)},{n(by-h+14)} Z" fill="#FBF1D9"/>')
    add(f'<path d="M {n(cx-26)},{n(by-h+14)} L {n(cx-20)},{n(by-h-3)} Q {n(cx)},{n(by-h-16)} {n(cx+20)},{n(by-h-3)} L {n(cx+26)},{n(by-h+14)} Z" fill="none" stroke="{GOLD_D}" stroke-width="1.2" opacity="0.5"/>')
    add(f'<ellipse cx="{n(cx)}" cy="{n(by-h+14)}" rx="26" ry="5" fill="#FFF6DA"/>')
    add(f'<ellipse cx="{n(cx)}" cy="{n(by+26)}" rx="80" ry="26" fill="#FFE9B4" opacity="0.16" filter="url(#fBlur)"/>')
    add('</g>')


def plant(cx, by, s=1.0, pot="#EAE0CD"):
    add(f'<g transform="translate({n(cx)},{n(by)}) scale({s})">')
    shadow(0, 2, 26, 7, 0.14)
    add(f'<path d="M -17,-32 L 17,-32 L 13,0 L -13,0 Z" fill="{pot}"/>')
    add(f'<path d="M -17,-32 L 17,-32 L 16,-25 L -16,-25 Z" fill="#FBF6EA" opacity="0.8"/>')
    add(f'<path d="M -17,-32 L 17,-32 L 13,0 L -13,0 Z" fill="none" stroke="#D3C3A6" stroke-width="1"/>')
    for lx, ly, rot in [(-20, -58, -30), (18, -62, 28), (-5, -80, -6), (11, -70, 20), (1, -56, 0)]:
        add(f'<line x1="0" y1="-30" x2="{n(lx*0.55)}" y2="{n(ly+9)}" stroke="{GREEN_D}" stroke-width="1.8"/>')
        add(f'<ellipse cx="{lx}" cy="{ly}" rx="18" ry="10" transform="rotate({rot} {lx} {ly})" fill="url(#gTree)"/>')
        add(f'<line x1="{lx-12}" y1="{ly+1}" x2="{lx+12}" y2="{ly-1}" stroke="{GREEN_D}" stroke-width="0.9" opacity="0.45"/>')
    add('</g>')


def monitor(cx, by, w=92, h=56):
    add('<g>')
    add(f'<rect x="{n(cx-3.5)}" y="{n(by-h-13)}" width="7" height="13" fill="{STEEL_L}"/>')
    add(f'<path d="M {n(cx-25)},{n(by-1)} L {n(cx+25)},{n(by-1)} L {n(cx+17)},{n(by-7)} '
        f'L {n(cx-17)},{n(by-7)} Z" fill="{STEEL}"/>')
    add(f'<rect x="{n(cx-w/2-3)}" y="{n(by-h-14)}" width="{n(w+6)}" height="{n(h+6)}" rx="5" fill="#1E222A"/>')
    add(f'<rect x="{n(cx-w/2)}" y="{n(by-h-11)}" width="{n(w)}" height="{n(h)}" rx="3" fill="url(#gScreen)"/>')
    add(f'<rect x="{n(cx-w/2+7)}" y="{n(by-h-4)}" width="{n(w*0.38)}" height="3" rx="1.5" fill="{GOLD}" opacity="0.85"/>')
    for i in range(4):
        add(f'<rect x="{n(cx-w/2+7)}" y="{n(by-h+4+i*7)}" width="{n(w*rnd.uniform(0.26,0.62))}" height="2.8" '
            f'rx="1.4" fill="#93B9E0" opacity="{0.5-i*0.07:.2f}"/>')
    add(f'<rect x="{n(cx+3)}" y="{n(by-h+1)}" width="{n(w*0.36)}" height="{n(h*0.42)}" rx="2.5" fill="{GOLD}" opacity="0.13"/>')
    add(f'<path d="M {n(cx+w*0.09)},{n(by-h+30)} l 8,-9 l 6,7 l 9,-12" fill="none" stroke="{GOLD_L}" '
        f'stroke-width="1.7" opacity="0.8" stroke-linecap="round"/>')
    add(f'<path d="M {n(cx-w/2)},{n(by-h-11)} l {n(w*0.42)},0 l -{n(w*0.18)},{n(h)} l -{n(w*0.24)},0 Z" '
        f'fill="#FFFFFF" opacity="0.05"/>')
    add('</g>')


def desk_lamp(cx, by, s=1.0):
    add(f'<g transform="translate({n(cx)},{n(by)}) scale({s})">')
    add(f'<ellipse cx="0" cy="0.5" rx="10" ry="3.2" fill="{GOLD_D}"/>')
    add(f'<path d="M 0,0 L 0,-24" stroke="{GOLD}" stroke-width="2.4"/>')
    add(f'<path d="M 0,-24 L 14,-34" stroke="{GOLD}" stroke-width="2.4"/>')
    add(f'<circle cx="16" cy="-35" r="22" fill="url(#gGlow)" opacity="0.5"/>')
    add(f'<path d="M 7,-41 L 21,-28 L 11,-25 Z" fill="{GOLD_L}"/>')
    add('</g>')


def desk(cx, base_y, w=250):
    """모던 데스크: 슬림 월넛 상판 + 다크 스틸 다리 + 얇은 앞판."""
    x0 = cx - w / 2
    top_y = base_y - 96
    shadow(cx, base_y + 2, w * 0.5, 10, 0.20)
    # 다리
    for lx in (x0 + 14, x0 + w - 26):
        add(f'<rect x="{n(lx)}" y="{n(top_y+10)}" width="12" height="{n(86)}" rx="2" fill="{STEEL}"/>')
        add(f'<rect x="{n(lx+2)}" y="{n(top_y+12)}" width="2.5" height="{n(82)}" rx="1" fill="{STEEL_L}" opacity="0.7"/>')
        add(f'<rect x="{n(lx-4)}" y="{n(base_y-3)}" width="20" height="3.5" rx="1.75" fill="#1B1F25" opacity="0.85"/>')
    # 스트레처
    add(f'<rect x="{n(x0+22)}" y="{n(base_y-30)}" width="{n(w-44)}" height="5" rx="2" fill="{STEEL}" opacity="0.9"/>')
    # 상판: 윗면(뒤) + 앞 모서리
    add(f'<rect x="{n(x0-1)}" y="{n(top_y-12)}" width="{n(w+2)}" height="20" rx="3" fill="url(#gWoodTop)"/>')
    add(f'<rect x="{n(x0-1)}" y="{n(top_y-13)}" width="{n(w+2)}" height="3.4" rx="1.7" fill="#B08A67" opacity="0.55"/>')
    add(f'<rect x="{n(x0)}" y="{n(top_y+6)}" width="{n(w)}" height="11" rx="2.5" fill="url(#gWoodFace)"/>')
    add(f'<rect x="{n(x0)}" y="{n(top_y+6)}" width="{n(w)}" height="1.8" rx="0.9" fill="#8A6647" opacity="0.8"/>')
    add(f'<rect x="{n(x0+3)}" y="{n(top_y+15.4)}" width="{n(w-6)}" height="1.6" rx="0.8" fill="{GOLD_D}" opacity="0.3"/>')
    # 얇은 앞판(apron) + 서랍 라인
    add(f'<rect x="{n(x0+16)}" y="{n(top_y+17)}" width="{n(w-32)}" height="22" rx="3" fill="#3A2619"/>')
    add(f'<rect x="{n(x0+16)}" y="{n(top_y+17)}" width="{n(w-32)}" height="2.2" rx="1.1" fill="#7A5B44" opacity="0.5"/>')
    add(f'<rect x="{n(x0+22)}" y="{n(top_y+26)}" width="{n(w*0.3)}" height="3" rx="1.5" fill="{GOLD}" opacity="0.18"/>')
    # 데스크 매트
    add(f'<rect x="{n(cx+8)}" y="{n(top_y-10)}" width="{n(w*0.5)}" height="14" rx="3" fill="#20262E" opacity="0.55"/>')


def chair(cx, cy, w=90, h=74):
    """캐릭터 뒤로 보이는 모던 메쉬 체어 등받이."""
    add(f'<rect x="{n(cx-w/2-3)}" y="{n(cy-h-3)}" width="{n(w+6)}" height="{n(h+8)}" rx="20" '
        f'fill="#6B4527" opacity="0.13" filter="url(#fBlur)"/>')
    add(f'<rect x="{n(cx-w/2)}" y="{n(cy-h)}" width="{n(w)}" height="{n(h)}" rx="15" fill="#31363D"/>')
    add(f'<rect x="{n(cx-w/2+5)}" y="{n(cy-h+5)}" width="{n(w-10)}" height="{n(h-11)}" rx="11" fill="#474E59"/>')
    for i in range(4):
        add(f'<line x1="{n(cx-w/2+9)}" y1="{n(cy-h+14+i*13)}" x2="{n(cx+w/2-9)}" y2="{n(cy-h+14+i*13)}" '
            f'stroke="#31363D" stroke-width="1.2" opacity="0.6"/>')
    for i in range(8):
        add(f'<line x1="{n(cx-w/2+9+i*(w-18)/7)}" y1="{n(cy-h+8)}" x2="{n(cx-w/2+9+i*(w-18)/7)}" y2="{n(cy-8)}" '
            f'stroke="#31363D" stroke-width="1" opacity="0.35"/>')
    add(f'<rect x="{n(cx-w/2)}" y="{n(cy-h)}" width="{n(w)}" height="{n(h)}" rx="15" fill="none" stroke="#262A31" stroke-width="2.4"/>')
    add(f'<rect x="{n(cx-w/2+6)}" y="{n(cy-h+6)}" width="{n(w-12)}" height="7" rx="3.5" fill="#FFFFFF" opacity="0.07"/>')


def face(cx, cy, gap=14, eye=6.4):
    for dx in (-gap, gap):
        add(f'<circle cx="{cx+dx}" cy="{cy}" r="{eye}" fill="#FFFFFF"/>')
        add(f'<circle cx="{cx+dx+0.6}" cy="{cy+0.5}" r="{eye*0.57:.1f}" fill="#2A2E36"/>')
        add(f'<circle cx="{cx+dx+2.2}" cy="{cy-2.2}" r="{eye*0.22:.1f}" fill="#FFFFFF"/>')
    add(f'<path d="M {cx-4.6},{cy+9.5} q 4.6,5.2 9.2,0" fill="none" stroke="#2A2E36" stroke-width="2" stroke-linecap="round"/>')
    add(f'<circle cx="{cx-gap-9}" cy="{cy+7}" r="4.2" fill="#FF9E9E" opacity="0.4"/>')
    add(f'<circle cx="{cx+gap+9}" cy="{cy+7}" r="4.2" fill="#FF9E9E" opacity="0.4"/>')


def char_bori(cx, head_top, body_h=96):
    """ㅂ 보리 — 하늘파랑 클레이 (지휘실)."""
    hw = 42
    add(f'<g transform="translate({n(cx)},{n(head_top)})">')
    add(f'<path d="M {-hw},4 L {-hw+14},4 L {-hw+14},10 Q 0,21 {hw-14},10 L {hw-14},4 L {hw},4 '
        f'L {hw},{body_h-18} Q {hw},{body_h} {hw-18},{body_h} L {-hw+18},{body_h} Q {-hw},{body_h} {-hw},{body_h-18} Z" fill="{BORI}"/>')
    add(f'<rect x="{-hw+8}" y="20" width="{2*hw-16}" height="9" rx="4.5" fill="{BORI}"/>')
    add(f'<path d="M {-hw},4 L {-hw+14},4 L {-hw+14},10 Q 0,21 {hw-14},10 L {hw-14},4 L {hw},4 '
        f'L {hw},{body_h-18} Q {hw},{body_h} {hw-18},{body_h} L {-hw+18},{body_h} Q {-hw},{body_h} {-hw},{body_h-18} Z" '
        f'fill="none" stroke="#5A8FBA" stroke-width="2" opacity="0.45"/>')
    add(f'<path d="M {-hw+8},20 L {-hw+8},29 M {hw-8},20 L {hw-8},29" stroke="#5A8FBA" stroke-width="2" opacity="0.4"/>')
    add(f'<ellipse cx="{-hw+8}" cy="40" rx="5" ry="10" fill="#FFFFFF" opacity="0.25"/>')
    add(f'<ellipse cx="{hw-9}" cy="62" rx="4" ry="9" fill="#0B2A45" opacity="0.08"/>')
    add(f'<g transform="translate(0,5)"><path d="M -19,0 l 5,-13 l 7,8 l 7,-11 l 7,11 l 7,-8 l 5,13 Z" '
        f'fill="url(#gGold)" stroke="{GOLD_D}" stroke-width="0.8"/>'
        f'<circle cx="0" cy="-4" r="2" fill="{GOLD_L}"/></g>')
    face(0, 36, 16, 6.8)
    add('</g>')


def char_mango(cx, head_top, body_h=96):
    """ㅁ 망고 — 노랑 클레이 (데스크 1)."""
    w = 38
    add(f'<g transform="translate({n(cx)},{n(head_top)})">')
    add(f'<rect x="{-w}" y="0" width="{2*w}" height="{body_h}" rx="22" fill="{MANGO}"/>')
    add(f'<rect x="{-w+9}" y="14" width="{2*w-18}" height="{body_h-44}" rx="13" fill="none" stroke="#D2A32F" stroke-width="3.2" opacity="0.65"/>')
    add(f'<rect x="{-w}" y="0" width="{2*w}" height="{body_h}" rx="22" fill="none" stroke="#C79A2A" stroke-width="2" opacity="0.4"/>')
    add(f'<ellipse cx="{-w+12}" cy="18" rx="6" ry="10" fill="#FFFFFF" opacity="0.28"/>')
    add(f'<ellipse cx="{w-10}" cy="{body_h-22}" rx="5" ry="10" fill="#8A6412" opacity="0.10"/>')
    face(0, 32, 13, 6.3)
    add('</g>')


def char_cherry(cx, head_top, body_h=96):
    """ㅊ 체리 — 빨강 클레이 (데스크 2)."""
    w = 37
    add(f'<g transform="translate({n(cx)},{n(head_top)})">')
    add(f'<path d="M -19,9 l 9,-12 l 8,12 Z" fill="{CHERRY}"/>')
    add(f'<path d="M 3,9 l 8,-12 l 9,12 Z" fill="{CHERRY}"/>')
    add(f'<rect x="{-w-5}" y="4" width="{2*w+10}" height="10" rx="5" fill="{CHERRY}"/>')
    add(f'<rect x="{-w}" y="13" width="{2*w}" height="{body_h-13}" rx="20" fill="{CHERRY}"/>')
    add(f'<rect x="{-w}" y="13" width="{2*w}" height="{body_h-13}" rx="20" fill="none" stroke="#B23E30" stroke-width="2" opacity="0.45"/>')
    add(f'<ellipse cx="{-w+12}" cy="32" rx="6" ry="10" fill="#FFFFFF" opacity="0.24"/>')
    add(f'<ellipse cx="{w-10}" cy="{body_h-20}" rx="5" ry="10" fill="#5C140C" opacity="0.10"/>')
    face(0, 44, 13, 6.3)
    add('</g>')


def desk_set(cx, base_y, w, char_fn, char_dx=-30, mon_dx=56):
    top_y = base_y - 96
    chair(cx + char_dx, top_y + 6, w=86, h=74)
    char_fn(cx + char_dx, top_y - 104, body_h=104)
    desk(cx, base_y, w)
    monitor(cx + mon_dx, top_y - 4, 88, 52)
    desk_lamp(cx - w / 2 + 28, top_y - 6, 0.82)
    # 머그
    add(f'<rect x="{n(cx-2)}" y="{n(top_y-18)}" width="15" height="13" rx="3" fill="{IVORY}"/>')
    add(f'<path d="M {n(cx+13)},{n(top_y-14)} q 6,3.5 0,7" fill="none" stroke="{IVORY}" stroke-width="2.4"/>')
    add(f'<ellipse cx="{n(cx+5.5)}" cy="{n(top_y-18)}" rx="7.5" ry="2.4" fill="#6B4A32"/>')
    # 작은 화분
    add(f'<path d="M {n(cx+w/2-36)},{n(top_y-20)} l 15,0 l -2,15 l -11,0 Z" fill="#EADFCB"/>')
    add(f'<ellipse cx="{n(cx+w/2-28)}" cy="{n(top_y-32)}" rx="9" ry="7" fill="{GREEN_L}"/>')
    add(f'<ellipse cx="{n(cx+w/2-35)}" cy="{n(top_y-28)}" rx="6" ry="5" fill="{GREEN}"/>')


# ---------------------------------------------------------------- 러그
add('<g id="rugs">')
# 대회의실 러그
add('<ellipse cx="258" cy="556" rx="176" ry="76" fill="#F2E5CF" opacity="0.85"/>')
add(f'<ellipse cx="258" cy="556" rx="169" ry="70" fill="none" stroke="{GOLD_D}" stroke-width="1" opacity="0.18"/>')
# 중앙·라운지 러그 (라운지 자리 한 장)
rug = ('M 588,806 Q 588,794 602,794 L 926,794 Q 942,794 944,808 L 960,946 Q 961,960 946,960 '
       'L 574,960 Q 558,960 560,946 Z')
add(f'<path d="{rug}" fill="url(#gRug)" opacity="0.95"/>')
add(f'<path d="{rug}" fill="none" stroke="{GOLD_D}" stroke-width="1.3" opacity="0.20"/>')
add('<path d="M 602,812 L 922,812 L 936,944 L 586,944" fill="none" stroke="%s" stroke-width="0.8" opacity="0.13"/>' % GOLD_D)
add('</g>')

# ---------------------------------------------------------------- 왼쪽 대회의실
add('<g id="meeting">')
mx, my = 258, 508
shadow(mx, my + 64, 132, 22, 0.16)


def side_chair(cx_, cy_, s=1.0):
    add(f'<g transform="translate({n(cx_)},{n(cy_)}) scale({s})">')
    add(f'<rect x="-27" y="-58" width="54" height="44" rx="11" fill="#6C7683"/>')
    add(f'<rect x="-23" y="-54" width="46" height="36" rx="9" fill="#7E8894"/>')
    add(f'<rect x="-23" y="-54" width="46" height="8" rx="4" fill="#FFFFFF" opacity="0.12"/>')
    add(f'<rect x="-29" y="-12" width="58" height="13" rx="6" fill="#5C6672"/>')
    add(f'<rect x="-29" y="-12" width="58" height="4" rx="2" fill="#8A94A0" opacity="0.6"/>')
    for lx in (-22, 16):
        add(f'<rect x="{lx}" y="1" width="5" height="18" rx="2" fill="{STEEL}"/>')
    add('</g>')


for dx in (-108, 108):
    side_chair(mx + dx, my + 14)
for dx in (-58, 58):
    side_chair(mx + dx, my + 80, 0.94)
# 테이블
add(f'<ellipse cx="{mx}" cy="{my+36}" rx="118" ry="38" fill="#6B4527" opacity="0.20" filter="url(#fBlur)"/>')
add(f'<ellipse cx="{mx}" cy="{my+26}" rx="118" ry="38" fill="#7A5636"/>')
add(f'<ellipse cx="{mx}" cy="{my+18}" rx="118" ry="38" fill="url(#gOakTop)"/>')
add(f'<ellipse cx="{mx}" cy="{my+16}" rx="104" ry="31" fill="none" stroke="#C39C74" stroke-width="1.6" opacity="0.5"/>')
add(f'<ellipse cx="{mx}" cy="{my+18}" rx="118" ry="38" fill="none" stroke="{GOLD_D}" stroke-width="1.2" opacity="0.4"/>')
for lx in (-46, 40):
    add(f'<rect x="{mx+lx}" y="{my+30}" width="7" height="34" rx="2" fill="{STEEL}"/>')
add(f'<rect x="{mx-52}" y="{my+60}" width="106" height="6" rx="3" fill="{STEEL}" opacity="0.9"/>')
# 센터피스: 미니 트리 + 촛불
add(f'<path d="M {n(mx-17)},{n(my+10)} l 34,0 l -5,18 l -24,0 Z" fill="{GOLD_D}"/>')
add(f'<path d="M {mx},{n(my+4)} l -17,11 l 34,0 Z" fill="{GREEN}"/>')
add(f'<path d="M {mx},{n(my-14)} l -14,12 l 28,0 Z" fill="{GREEN_L}"/>')
add(f'<path d="M {mx},{n(my-32)} l -10,12 l 20,0 Z" fill="{GREEN}"/>')
add(f'<circle cx="{mx}" cy="{n(my-35)}" r="3.4" fill="url(#gGold)"/>')
for dx in (-38, 38):
    add(f'<rect x="{n(mx+dx-4)}" y="{n(my+2)}" width="8" height="16" rx="2" fill="{IVORY}"/>')
    add(f'<ellipse cx="{n(mx+dx)}" cy="{n(my+2)}" rx="4" ry="1.6" fill="#E8DCC4"/>')
    add(f'<circle cx="{n(mx+dx)}" cy="{n(my-4)}" r="11" fill="url(#gGlow)" opacity="0.8"/>')
    add(f'<path d="M {n(mx+dx)},{n(my-5)} q 2.8,-5.4 0,-8.6 q -2.8,3.2 0,8.6 Z" fill="#FFE9A8"/>')
add('</g>')

# ---------------------------------------------------------------- 데스크 3개
desk_set(506, 570, 258, char_bori)
desk_set(869, 700, 224, char_cherry)
desk_set(495, 856, 240, char_mango)

# ---------------------------------------------------------------- 보물함 (비서실정리함)
add('<g id="chest">')
cx_, by_ = 290, 692
shadow(cx_, by_ + 2, 58, 12, 0.2)
# 몸통
add(f'<rect x="{cx_-52}" y="{by_-50}" width="104" height="50" rx="4" fill="#7A4F2C"/>')
add(f'<rect x="{cx_-52}" y="{by_-50}" width="104" height="50" rx="4" fill="none" stroke="#4E2F17" stroke-width="2"/>')
add(f'<rect x="{cx_-52}" y="{by_-42}" width="104" height="3" rx="1.5" fill="#95633A" opacity="0.8"/>')
add(f'<rect x="{cx_-52}" y="{by_-26}" width="104" height="3" rx="1.5" fill="#95633A" opacity="0.6"/>')
# 돔 뚜껑
add(f'<path d="M {cx_-54},{by_-50} q 0,-28 54,-28 q 54,0 54,28 Z" fill="#8A5A32"/>')
add(f'<path d="M {cx_-54},{by_-50} q 0,-28 54,-28 q 54,0 54,28" fill="none" stroke="#4E2F17" stroke-width="2"/>')
add(f'<path d="M {cx_-40},{by_-52} q 0,-20 40,-20 q 22,0 32,9" fill="none" stroke="#B07B4A" stroke-width="2.4" opacity="0.55"/>')
# 금장 버팀띠
for gx in (cx_ - 40, cx_ - 46):
    pass
add(f'<rect x="{cx_-52}" y="{by_-50}" width="7" height="50" fill="url(#gGold)" opacity="0.9"/>')
add(f'<rect x="{cx_+45}" y="{by_-50}" width="7" height="50" fill="url(#gGold)" opacity="0.9"/>')
add(f'<path d="M {cx_-52},{by_-50} q 0,-28 52,-28 q 52,0 52,28" fill="none" stroke="url(#gGold)" stroke-width="4" opacity="0.75"/>')
# 잠금장치
add(f'<rect x="{cx_-11}" y="{by_-34}" width="22" height="20" rx="3" fill="url(#gGold)"/>')
add(f'<circle cx="{cx_}" cy="{by_-26}" r="4" fill="#4E2F17"/>')
add(f'<rect x="{cx_-1.5}" y="{by_-25}" width="3" height="7" rx="1.5" fill="#4E2F17"/>')
# 열린 틈으로 새는 금및 + 동전
add(f'<ellipse cx="{cx_}" cy="{by_-50}" rx="44" ry="6" fill="#FFD97A" opacity="0.55" filter="url(#fBlurSm)"/>')
for dx, dy, r_ in [(-30, -52, 4), (-14, -54, 3.2), (2, -55, 4.2), (18, -53, 3.2), (32, -51, 3.8)]:
    add(f'<ellipse cx="{cx_+dx}" cy="{by_+dy}" rx="{r_}" ry="{r_*0.62:.1f}" fill="{GOLD_L}" stroke="{GOLD_D}" stroke-width="0.6"/>')
add('</g>')

# ---------------------------------------------------------------- 라운지 소파
add('<g id="sofa">')
sx, sy = 716, 858
shadow(sx, sy + 2, 150, 16, 0.16)
# 등받이
add(f'<rect x="{sx-146}" y="{sy-120}" width="292" height="76" rx="22" fill="#E4D7BF"/>')
add(f'<rect x="{sx-142}" y="{sy-116}" width="284" height="62" rx="18" fill="#F1E7D3"/>')
add(f'<rect x="{sx-142}" y="{sy-116}" width="284" height="14" rx="7" fill="#FBF4E6"/>')
# 좌석
add(f'<rect x="{sx-150}" y="{sy-58}" width="300" height="54" rx="12" fill="#E7DAC2"/>')
add(f'<rect x="{sx-150}" y="{sy-58}" width="300" height="10" rx="5" fill="#DCCCB0"/>')
for dx in (-95, 0, 95):
    add(f'<rect x="{sx+dx-46}" y="{sy-86}" width="92" height="34" rx="11" fill="{IVORY}"/>')
    add(f'<rect x="{sx+dx-46}" y="{sy-86}" width="92" height="34" rx="11" fill="none" stroke="#DFD0B5" stroke-width="1.2"/>')
    add(f'<rect x="{sx+dx-46}" y="{sy-86}" width="92" height="8" rx="4" fill="#FFFFFF" opacity="0.7"/>')
# 팔걸이
for ax in (sx-166, sx+134):
    add(f'<rect x="{ax}" y="{sy-98}" width="32" height="92" rx="14" fill="#E2D4BA"/>')
    add(f'<rect x="{ax+3}" y="{sy-95}" width="26" height="14" rx="7" fill="#F4EBDA"/>')
# 스로우 쿠션
add(f'<g transform="rotate(-8 {sx-88} {sy-84})"><rect x="{sx-110}" y="{sy-102}" width="46" height="40" rx="10" fill="{RED_L}"/>'
    f'<rect x="{sx-110}" y="{sy-102}" width="46" height="8" rx="4" fill="#FFFFFF" opacity="0.18"/>'
    f'<rect x="{sx-110}" y="{sy-102}" width="46" height="40" rx="10" fill="none" stroke="#00000018"/></g>')
add(f'<g transform="rotate(7 {sx+66} {sy-84})"><rect x="{sx+46}" y="{sy-100}" width="42" height="38" rx="10" fill="{GREEN}"/>'
    f'<rect x="{sx+46}" y="{sy-100}" width="42" height="8" rx="4" fill="#FFFFFF" opacity="0.14"/>'
    f'<rect x="{sx+46}" y="{sy-100}" width="42" height="38" rx="10" fill="none" stroke="#00000018"/></g>')
for dx in (-124, 124):
    add(f'<rect x="{sx+dx-5}" y="{sy-5}" width="10" height="11" rx="3" fill="#8A6A45"/>')
add(f'<rect x="{sx-150}" y="{sy-6}" width="300" height="4" rx="2" fill="#C9B79A" opacity="0.55"/>')
add(f'<path d="M {sx-146},{sy-44} L {sx+146},{sy-44}" stroke="#DCCBAE" stroke-width="1.6" opacity="0.7"/>')
# 다릿발 그림자
add(f'<ellipse cx="{sx}" cy="{sy+6}" rx="150" ry="8" fill="#6B4527" opacity="0.10" filter="url(#fBlurSm)"/>')
# 커피 테이블
ktx, kty = sx, sy + 66
add(f'<ellipse cx="{ktx}" cy="{kty+10}" rx="104" ry="28" fill="#6B4527" opacity="0.16" filter="url(#fBlur)"/>')
add(f'<ellipse cx="{ktx}" cy="{kty+6}" rx="102" ry="27" fill="#8A6647"/>')
add(f'<ellipse cx="{ktx}" cy="{kty}" rx="102" ry="27" fill="url(#gOakTop)"/>')
add(f'<ellipse cx="{ktx}" cy="{kty-1}" rx="90" ry="21" fill="none" stroke="#C09A72" stroke-width="1.2" opacity="0.4"/>')
add(f'<ellipse cx="{ktx}" cy="{kty}" rx="102" ry="27" fill="none" stroke="{GOLD_D}" stroke-width="1" opacity="0.3"/>')
for lx in (-34, 28):
    add(f'<rect x="{ktx+lx}" y="{kty+8}" width="6" height="20" rx="2" fill="{STEEL}"/>')
add(f'<rect x="{ktx-40}" y="{kty+26}" width="76" height="5" rx="2.5" fill="{STEEL}" opacity="0.85"/>')
# 마그·초·작은 화분
for dx in (-26, 20):
    add(f'<rect x="{ktx+dx-9}" y="{kty-16}" width="18" height="14" rx="4" fill="{IVORY}"/>')
    add(f'<ellipse cx="{ktx+dx}" cy="{kty-16}" rx="9" ry="3" fill="#6B4A32"/>')
    add(f'<path d="M {ktx+dx+9},{kty-12} q 6,4 0,8" fill="none" stroke="{IVORY}" stroke-width="2.4"/>')
add(f'<rect x="{ktx+52}" y="{kty-14}" width="12" height="14" rx="2" fill="{GOLD_L}"/>')
add(f'<circle cx="{ktx+58}" cy="{kty-20}" r="9" fill="url(#gGlow)" opacity="0.8"/>')
add(f'<path d="M {ktx+58},{kty-20} q 2.4,-4.6 0,-7.4 q -2.4,2.8 0,7.4 Z" fill="#FFE9A8"/>')
add('</g>')

# ---------------------------------------------------------------- 크리스마스트리
add('<g id="tree">')
tx, tby = 186, 968
shadow(tx, tby + 2, 112, 20, 0.2)
add(f'<ellipse cx="{tx}" cy="{tby-6}" rx="102" ry="25" fill="#FBF3E2"/>')
add(f'<ellipse cx="{tx}" cy="{tby-8}" rx="102" ry="25" fill="none" stroke="{GOLD_D}" stroke-width="1.2" opacity="0.35"/>')
add(f'<rect x="{tx-11}" y="{tby-46}" width="22" height="44" rx="4" fill="{WOOD_D}"/>')
tiers = [(152, 892, 44), (124, 806, 38), (96, 722, 32)]
for hw, ytop, topw in tiers:
    ybot = ytop + 100
    pts = [f"M {tx-topw},{ytop}", f"L {tx+hw},{ybot}"]
    steps = 9
    for i in range(steps):
        x1 = tx + hw - (2 * hw) * (i + 0.5) / steps
        x2 = tx + hw - (2 * hw) * (i + 1) / steps
        pts.append(f"Q {n(x1)},{n(ybot+7)} {n(x2)},{n(ybot)}")
    pts.append(f"L {tx-topw},{ytop} Z")
    d = " ".join(pts)
    add(f'<path d="{d}" fill="url(#gTree)"/>')
    add(f'<path d="{d}" fill="none" stroke="{GREEN_D}" stroke-width="1.4" opacity="0.35"/>')
add(f'<path d="M {tx-10},{tiers[0][1]+8} Q {tx-40},{tiers[0][1]+60} {tx-52},{tiers[0][1]+92}" '
    f'fill="none" stroke="#6FA97F" stroke-width="2" opacity="0.25"/>')
add(f'<path d="M {tx+8},{tiers[1][1]+10} Q {tx+34},{tiers[1][1]+54} {tx+44},{tiers[1][1]+88}" '
    f'fill="none" stroke="#6FA97F" stroke-width="2" opacity="0.22"/>')
bulbs = [(tx-64, 916), (tx+52, 900), (tx-36, 858), (tx+74, 842), (tx-92, 840),
         (tx+12, 796), (tx-58, 776), (tx+40, 752), (tx-16, 726), (tx+62, 728)]
for bx, by in bulbs:
    add(f'<circle cx="{bx}" cy="{by}" r="13" fill="url(#gGlow)" opacity="0.7"/>')
    add(f'<circle cx="{bx}" cy="{by}" r="2.9" fill="#FFF3C4"/>')
orns = [(tx-48, 926, RED), (tx+30, 914, GOLD), (tx-12, 886, RED_L), (tx+66, 866, RED),
        (tx-78, 860, GOLD), (tx+22, 820, GOLD), (tx-40, 806, RED), (tx+52, 782, RED_L),
        (tx-14, 768, GOLD), (tx+26, 740, RED), (tx-26, 738, GOLD)]
for ox, oy, col in orns:
    add(f'<circle cx="{ox}" cy="{oy}" r="6.8" fill="{col}"/>')
    add(f'<circle cx="{ox-2.2}" cy="{oy-2.4}" r="1.9" fill="#FFFFFF" opacity="0.45"/>')
add(f'<path d="M {tx},{688} l 6.4,14.6 l 15.6,1.4 l -11.8,10.8 l 3.4,15.6 l -13.6,-7.8 l -13.6,7.8 '
    f'l 3.4,-15.6 l -11.8,-10.8 l 15.6,-1.4 Z" fill="url(#gGold)" stroke="{GOLD_D}" stroke-width="0.8"/>')
add(f'<circle cx="{tx}" cy="710" r="28" fill="url(#gGlow)" opacity="0.55"/>')
add('</g>')

# 선물
gift(252, 986, 62, 46, RED_L, GOLD)
gift(302, 992, 46, 36, GREEN, RED_L)
gift(206, 992, 40, 30, NAVY_L, GOLD)
gift(946, 996, 54, 40, GOLD_L, RED)
gift(998, 1000, 42, 32, RED, GOLD)
gift(560, 474, 32, 22, RED_L, GOLD)   # 보리 책상 위
gift(760, 946, 40, 30, GREEN, GOLD)

# 식물
plant(74, 664, 0.95)
plant(1042, 632, 1.0)
plant(1030, 946, 0.95, pot="#DCCDB4")
# 벽모서리 플로어 램프
floor_lamp(120, 480, 206)
floor_lamp(984, 480, 206)

# 바닥 미니 트리(라운지 옆)
tx2, ty2 = 872, 992
add(f'<path d="M {tx2-32},{ty2} l 64,0 l -32,-58 Z" fill="{GREEN}"/>')
add(f'<path d="M {tx2-24},{ty2-24} l 48,0 l -24,-42 Z" fill="{GREEN_L}"/>')
add(f'<rect x="{tx2-9}" y="{ty2}" width="18" height="14" rx="3" fill="{GOLD_D}"/>')
add(f'<circle cx="{tx2}" cy="{ty2-60}" r="4" fill="{GOLD_L}"/>')
add(f'<circle cx="{tx2}" cy="{ty2-60}" r="13" fill="url(#gGlow)" opacity="0.65"/>')

# 따뜻한 빛 번짐
add(f'<ellipse cx="550" cy="520" rx="420" ry="110" fill="#FFEFC6" opacity="0.09" filter="url(#fBlur)"/>')
add(f'<ellipse cx="186" cy="820" rx="150" ry="130" fill="#FFDFA0" opacity="0.10" filter="url(#fBlur)"/>')


# ---------------------------------------------------------------- 마감(빛·그림자)
add('<g id="finish" pointer-events="none">')
add('<path d="M 62,106 Q 300,150 550,106 Q 800,150 1038,106" fill="none" stroke="#8A6A45" stroke-width="14" '
    'opacity="0.07" filter="url(#fBlur)"/>')
add(f'<rect x="34" y="62" width="1032" height="1000" rx="46" fill="url(#gVig)"/>')
add('</g>')

SVG_BODY = "\n".join(parts)


def render_svg(label="따뜻한 클레이 오피스 · ㅂ 보리 · ㅁ 망고 · ㅊ 체리 · 크리스마스"):
    return (
        f'<svg class="mapart" viewBox="0 0 {W} {H}" role="img" aria-label="{label}" '
        f'xmlns="http://www.w3.org/2000/svg">\n{SVG_BODY}\n</svg>'
    )


if __name__ == "__main__":
    import pathlib
    pathlib.Path(__file__).with_name("map.svg").write_text(render_svg(), encoding="utf-8")
    print("map.svg", len(render_svg()))
