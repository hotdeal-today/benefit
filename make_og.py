#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""og-benefit.png (1200x630) 생성 — 글씨만 있는 브랜드 카드."""
from PIL import Image, ImageDraw, ImageFont

FONT = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf"
BOLD = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Bold.otf" if __import__("os").path.exists(
    "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Bold.otf"
) else FONT

W, H = 1200, 630
img = Image.new("RGB", (W, H), "#FAF7F0")
d = ImageDraw.Draw(img)

# 배경 장식
d.ellipse((880, -220, 1420, 300), fill="#F3E7DC")
d.ellipse((-160, 420, 320, 820), fill="#E9F1EB")
d.rectangle((0, 0, 14, H), fill="#1F5A46")

f_eyebrow = ImageFont.truetype(FONT, 30)
f_title = ImageFont.truetype(BOLD, 76)
f_sub = ImageFont.truetype(FONT, 32)
f_host = ImageFont.truetype(BOLD, 30)

x = 90
d.text((x, 108), "2026 시니어·생활 지원금", font=f_eyebrow, fill="#2C7A5A")
d.text((x, 168), "받을 수 있는 지원금,", font=f_title, fill="#16241E")
d.text((x, 262), "한 화면에서 확인", font=f_title, fill="#A93C22")
d.text((x, 384), "기초연금 · 본인부담상한제 · 임플란트 · 보청기 · 주거급여 · 주택연금", font=f_sub, fill="#4A4C44")
d.line((x, 448, x + 120, 448), fill="#1F5A46", width=6)
d.text((x, 482), "benefit.infotoday.kr", font=f_host, fill="#1F5A46")

img.save("assets/og-benefit.png", optimize=True)
print("saved assets/og-benefit.png")
