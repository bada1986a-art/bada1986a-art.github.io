#!/usr/bin/env python3
"""우리 집 가계부 PWA 아이콘 (치와와 + 동전).

가족 기록장 아이콘과 같은 계열이지만 색과 소재를 달리해
홈 화면에서 두 앱이 구분되도록 그립니다.
"""
import os
from PIL import Image, ImageDraw, ImageFilter, ImageFont

S = 2048
K = S * 0.0082                       # 100-unit character space -> px
INK = (92, 74, 60, 255)
CREAM = (255, 252, 246, 255)
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)

FONT_CANDIDATES = [
    "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    "/usr/share/fonts/truetype/freefont/FreeSansBold.ttf",
]


def T(x, y):
    """100-unit character space -> canvas px"""
    return (S / 2 + (x - 50) * K, S / 2 + (y - 52) * K)


def P(pts):
    return [T(x, y) for x, y in pts]


def ellipse(d, cx, cy, rx, ry, fill, outline=None, w=2.2):
    x, y = T(cx, cy)
    box = [x - rx * K, y - ry * K, x + rx * K, y + ry * K]
    d.ellipse(box, fill=fill, outline=outline, width=int(round(w * K)))


def poly(d, pts, fill, outline=None, w=2.4):
    d.polygon(P(pts), fill=fill, outline=outline, width=int(round(w * K)))


def line(d, pts, color, w=2.0):
    d.line(P(pts), fill=color, width=int(round(w * K)), joint="curve")


def load_font(size):
    for path in FONT_CANDIDATES:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                continue
    return ImageFont.load_default()


def draw_character(d):
    # ears (behind the head)
    poly(d, [(45, 37.5), (18.5, 21.5), (25.5, 46)], CREAM, INK, 2.6)
    poly(d, [(55, 37.5), (81.5, 21.5), (74.5, 46)], CREAM, INK, 2.6)
    poly(d, [(41.5, 36), (20.5, 23.6), (26.5, 42.5)], (255, 231, 198, 255))
    poly(d, [(58.5, 36), (79.5, 23.6), (73.5, 42.5)], (255, 231, 198, 255))

    # head
    ellipse(d, 50, 56, 27, 24.5, CREAM, INK, 2.7)

    # blush
    blush = (255, 180, 200, 128)
    ellipse(d, 32, 63.5, 6.6, 4.0, blush)
    ellipse(d, 68, 63.5, 6.6, 4.0, blush)

    # eyes
    eye = (61, 48, 41, 255)
    ellipse(d, 40.6, 54.8, 2.4, 3.1, eye)
    ellipse(d, 59.4, 54.8, 2.4, 3.1, eye)

    # mouth (two little arcs)
    for dx in (-2.2, 2.2):
        x, y = T(50 + dx, 61.6)
        rr = 3.4 * K
        d.arc([x - rr, y - rr, x + rr, y + rr], start=20, end=160,
              fill=INK, width=int(round(1.9 * K)))

    # coin (가계부의 표식)
    coin_fill = (255, 233, 174, 255)
    coin_edge = (201, 154, 42, 255)
    ellipse(d, 73, 77, 16.5, 16.5, coin_fill, None, 0)
    d_ring_w = int(round(2.6 * K))
    x, y = T(73, 77)
    d.ellipse([x - 16.5 * K, y - 16.5 * K, x + 16.5 * K, y + 16.5 * K],
              outline=coin_edge, width=d_ring_w)
    d.ellipse([x - 12.0 * K, y - 12.0 * K, x + 12.0 * K, y + 12.0 * K],
              outline=(229, 188, 85, 255), width=int(round(1.1 * K)))

    # ₩
    font = load_font(int(round(17.5 * K)))
    d.text((x, y + 0.6 * K), "₩", font=font, fill=(138, 100, 20, 255),
           anchor="mm", stroke_width=int(round(0.6 * K)),
           stroke_fill=(138, 100, 20, 255))


def build():
    top = (221, 241, 255)
    bot = (255, 243, 217)
    grad = Image.new("RGB", (1, S))
    gd = ImageDraw.Draw(grad)
    for y in range(S):
        t = y / (S - 1)
        gd.point((0, y), tuple(int(top[c] + (bot[c] - top[c]) * t) for c in range(3)))
    img = grad.resize((S, S), Image.BICUBIC).convert("RGBA")

    r = S * 0.35
    shadow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    sd.ellipse([S / 2 - r, S / 2 - r + S * 0.014, S / 2 + r, S / 2 + r + S * 0.014],
               fill=(150, 160, 175, 60))
    shadow = shadow.filter(ImageFilter.GaussianBlur(S * 0.014))
    img = Image.alpha_composite(img, shadow)

    disc = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(disc).ellipse([S / 2 - r, S / 2 - r, S / 2 + r, S / 2 + r],
                                 fill=(255, 253, 247, 255))
    img = Image.alpha_composite(img, disc)

    layer = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    draw_character(ImageDraw.Draw(layer))
    return Image.alpha_composite(img, layer).convert("RGB")


if __name__ == "__main__":
    master = build()
    master.resize((512, 512), Image.LANCZOS).save(os.path.join(OUT, "icon-512.png"), optimize=True)
    master.resize((192, 192), Image.LANCZOS).save(os.path.join(OUT, "icon-192.png"), optimize=True)
    master.resize((180, 180), Image.LANCZOS).save(os.path.join(OUT, "apple-touch-icon.png"), optimize=True)
    print("wrote budget/icon-512.png icon-192.png apple-touch-icon.png")
