#!/usr/bin/env python3
"""Gera assets/print.png e assets/demo.gif (PIL), refletindo a UI escura real."""
import os
from PIL import Image, ImageDraw, ImageFont

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
BG = (23, 10, 16); CARD = (48, 22, 32); LINHA = (130, 80, 60)
TXT = (253, 243, 231); MUT = (217, 180, 143); ACENTO = (142, 36, 64); ACENTO2 = (232, 163, 61)
TITULO = "ARA 293 · Hospitalidade & Acolhida"
SUB = "Receber pessoas novas em grupos e eventos, com anfitriões"
METRICAS = [("9/9", "pessoas acolhidas"), ("100%", "cobertura"), ("5,9", "afinidade média")]
PASSOS = ["Antes", "Chegada", "Durante", "Depois"]
BARRAS = [("Cobertura", 100), ("Capacidade usada", 90), ("Afinidade x10", 59)]


def fonte(tam, bold=False):
    nome = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/{nome}", tam)


def cartao(d, xy, r=22):
    d.rounded_rectangle(xy, radius=r, fill=CARD, outline=LINHA, width=2)


def quadro(progresso=1.0):
    img = Image.new("RGB", (1280, 720), BG)
    d = ImageDraw.Draw(img)
    d.ellipse([980, -260, 1500, 260], fill=(80, 24, 44))
    d.text((56, 44), TITULO, font=fonte(44, True), fill=TXT)
    d.text((56, 104), SUB, font=fonte(24), fill=MUT)
    x = 56
    for i, p in enumerate(PASSOS):
        if i:
            d.text((x + 6, 168), "→", font=fonte(30, True), fill=ACENTO); x += 48
        cartao(d, [x, 150, x + 240, 216], 18)
        d.text((x + 22, 172), p, font=fonte(26, True), fill=ACENTO2 if i == 2 else TXT)
        x += 240
    for i, (num, rot) in enumerate(METRICAS):
        x = 56 + i * 400
        cartao(d, [x, 258, x + 368, 430])
        d.text((x + 30, 292), num, font=fonte(64, True), fill=ACENTO2)
        d.text((x + 30, 376), rot.upper(), font=fonte(20), fill=MUT)
    cartao(d, [56, 466, 1224, 664])
    for i, (rot, val) in enumerate(BARRAS):
        y = 500 + i * 54
        d.text((92, y), rot, font=fonte(22), fill=TXT)
        d.rounded_rectangle([330, y + 2, 1080, y + 26], radius=12, fill=(58, 20, 32))
        w = int(750 * val / 100 * progresso)
        if w > 24:
            d.rounded_rectangle([330, y + 2, 330 + w, y + 26], radius=12, fill=ACENTO)
        d.text((1100, y), str(val), font=fonte(22, True), fill=ACENTO2)
    return img


def main():
    os.makedirs(os.path.join(RAIZ, "assets"), exist_ok=True)
    quadro(1.0).save(os.path.join(RAIZ, "assets", "print.png"))
    frames = [quadro(p / 10) for p in range(0, 11, 2)] + [quadro(1.0)] * 4
    frames[0].save(os.path.join(RAIZ, "assets", "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=220, loop=0)
    print("print.png e demo.gif gerados")


if __name__ == "__main__":
    main()
