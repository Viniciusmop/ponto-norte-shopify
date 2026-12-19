"""Desenha as ilustracoes dos produtos da Loja Ponto Norte (1600x1600 PNG)."""
import math
import os
import sys

import cairocffi as cairo

W = H = 1600
BG = (0.949, 0.941, 0.925)
TIRE = (0.13, 0.13, 0.14)
METAL = (0.55, 0.56, 0.58)
DARK = (0.16, 0.16, 0.17)

CORES = {
    "grafite": "#3A3D42",
    "areia": "#CDB892",
    "verde-musgo": "#5B6B3A",
    "preto": "#1E1E1F",
    "azul-petroleo": "#1F4E5F",
    "branco": "#F4F4F1",
    "laranja": "#E8742A",
    "vermelho": "#B83227",
    "cinza": "#8E9399",
}


def hexrgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def tube(ctx, pts, width, color, outline=None):
    if outline:
        ctx.set_source_rgb(*outline)
        ctx.set_line_width(width + 6)
        ctx.move_to(*pts[0])
        for p in pts[1:]:
            ctx.line_to(*p)
        ctx.stroke()
    ctx.set_source_rgb(*color)
    ctx.set_line_width(width)
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.stroke()


def wheel(ctx, c, r, tire_w, spokes=18):
    x, y = c
    ctx.set_source_rgb(*TIRE)
    ctx.set_line_width(tire_w)
    ctx.arc(x, y, r, 0, 2 * math.pi)
    ctx.stroke()
    ctx.set_source_rgb(*METAL)
    ctx.set_line_width(6)
    ctx.arc(x, y, r - tire_w / 2 - 6, 0, 2 * math.pi)
    ctx.stroke()
    ctx.set_line_width(2)
    rin = r - tire_w / 2 - 9
    for i in range(spokes):
        a = 2 * math.pi * i / spokes
        ctx.move_to(x + 14 * math.cos(a + 0.4), y + 14 * math.sin(a + 0.4))
        ctx.line_to(x + rin * math.cos(a), y + rin * math.sin(a))
    ctx.stroke()
    ctx.set_source_rgb(*DARK)
    ctx.arc(x, y, 18, 0, 2 * math.pi)
    ctx.fill()


def shadow(ctx, cx, y, w):
    ctx.save()
    ctx.translate(cx, y)
    ctx.scale(w, 24)
    ctx.set_source_rgba(0, 0, 0, 0.10)
    ctx.arc(0, 0, 1, 0, 2 * math.pi)
    ctx.fill()
    ctx.restore()


def crank(ctx, b, r=58):
    x, y = b
    ctx.set_source_rgb(*DARK)
    ctx.set_line_width(10)
    ctx.arc(x, y, r, 0, 2 * math.pi)
    ctx.stroke()
    tube(ctx, [(x, y), (x + 70, y + 95)], 16, DARK)
    ctx.set_source_rgb(*DARK)
    ctx.rectangle(x + 45, y + 90, 60, 18)
    ctx.fill()


def saddle(ctx, top):
    x, y = top
    ctx.set_source_rgb(*DARK)
    ctx.move_to(x - 95, y - 6)
    ctx.curve_to(x - 60, y - 34, x + 40, y - 30, x + 70, y - 14)
    ctx.line_to(x + 72, y + 4)
    ctx.curve_to(x + 20, y + 2, x - 50, y + 14, x - 95, y + 8)
    ctx.close_path()
    ctx.fill()


def flat_bar(ctx, stem_top):
    x, y = stem_top
    tube(ctx, [(x - 40, y + 6), (x + 30, y - 4)], 14, DARK)
    ctx.set_source_rgb(*DARK)
    ctx.rectangle(x - 62, y - 4, 30, 24)
    ctx.fill()


def drop_bar(ctx, stem_top):
    x, y = stem_top
    ctx.set_source_rgb(*DARK)
    ctx.set_line_width(14)
    ctx.move_to(x - 10, y)
    ctx.line_to(x + 40, y)
    ctx.curve_to(x + 95, y, x + 95, y + 95, x + 40, y + 100)
    ctx.line_to(x + 20, y + 96)
    ctx.stroke()


def draw_road_like(ctx, color, kind):
    """kind: 'urbana' ou 'gravel' (aro 700c)."""
    out = (0.74, 0.74, 0.72) if color == hexrgb(CORES["branco"]) else None
    R, F = (390, 1000), (1210, 1000)
    r = 290
    tire_w = 20 if kind == "urbana" else 30
    shadow(ctx, 800, 1000 + r + 8, 560)
    wheel(ctx, R, r, tire_w)
    wheel(ctx, F, r, tire_w)
    B = (770, 1030)
    S = (690, 610)
    Ht = (1080, 630)
    Hb = (1105, 770)
    crank(ctx, B)
    tube(ctx, [B, R], 22, color, out)            # chainstay
    tube(ctx, [(700, 660), R], 18, color, out)   # seatstay
    tube(ctx, [B, S], 30, color, out)            # seat tube
    tube(ctx, [S, Ht], 30, color, out)           # top tube
    tube(ctx, [B, Hb], 36, color, out)           # down tube
    tube(ctx, [Ht, Hb], 40, color, out)          # head tube
    tube(ctx, [Hb, F], 22, color, out)           # garfo
    tube(ctx, [S, (680, 545)], 16, METAL)        # canote
    saddle(ctx, (680, 538))
    tube(ctx, [Ht, (1090, 585)], 18, DARK)       # mesa
    if kind == "urbana":
        flat_bar(ctx, (1090, 582))
    else:
        drop_bar(ctx, (1090, 582))


def draw_mtb(ctx, color, full):
    out = (0.74, 0.74, 0.72) if color == hexrgb(CORES["branco"]) else None
    R, F = (380, 990), (1220, 990)
    r = 300
    shadow(ctx, 800, 990 + r + 10, 580)
    wheel(ctx, R, r, 46, spokes=16)
    wheel(ctx, F, r, 46, spokes=16)
    B = (770, 1030)
    S = (700, 650)
    Ht = (1070, 640)
    Hb = (1100, 780)
    crank(ctx, B)
    if full:
        piv = (760, 960)
        tube(ctx, [piv, R], 28, color, out)
        tube(ctx, [(830, 800), R], 22, color, out)
        ctx.set_source_rgb(*DARK)
        ctx.save()
        ctx.translate(830, 830)
        ctx.rotate(-0.9)
        ctx.rectangle(-16, -55, 32, 110)
        ctx.fill()
        ctx.restore()
        tube(ctx, [B, S], 32, color, out)
        tube(ctx, [(735, 780), Ht], 34, color, out)
        tube(ctx, [B, Hb], 44, color, out)
    else:
        tube(ctx, [B, R], 24, color, out)
        tube(ctx, [(706, 700), R], 20, color, out)
        tube(ctx, [B, S], 32, color, out)
        tube(ctx, [S, Ht], 32, color, out)
        tube(ctx, [B, Hb], 42, color, out)
    tube(ctx, [Ht, Hb], 44, color, out)
    # suspensao dianteira
    tube(ctx, [Hb, (1150, 880)], 30, METAL)
    tube(ctx, [(1150, 880), F], 34, DARK)
    tube(ctx, [S, (690, 580)], 18, DARK)
    saddle(ctx, (690, 573))
    tube(ctx, [Ht, (1080, 595)], 20, DARK)
    flat_bar(ctx, (1080, 592))


def draw_dobravel(ctx, color):
    out = (0.74, 0.74, 0.72) if color == hexrgb(CORES["branco"]) else None
    R, F = (540, 1130), (1070, 1130)
    r = 215
    shadow(ctx, 805, 1130 + r + 8, 420)
    wheel(ctx, R, r, 26, spokes=14)
    wheel(ctx, F, r, 26, spokes=14)
    B = (760, 1110)
    Hb = (1010, 860)
    Ht = (985, 560)
    crank(ctx, B, r=50)
    tube(ctx, [B, R], 22, color, out)
    tube(ctx, [(735, 900), R], 18, color, out)
    tube(ctx, [B, (735, 840)], 32, color, out)
    tube(ctx, [(735, 900), Hb], 42, color, out)      # tubo principal
    ctx.set_source_rgb(*DARK)
    ctx.arc(870, 880, 20, 0, 2 * math.pi)           # dobradica
    ctx.fill()
    tube(ctx, [Hb, Ht], 30, color, out)              # coluna do guidao
    tube(ctx, [Hb, F], 22, color, out)
    tube(ctx, [(735, 840), (722, 620)], 18, METAL)   # canote longo
    saddle(ctx, (722, 612))
    flat_bar(ctx, (985, 556))


def draw_capacete(ctx, color):
    shadow(ctx, 800, 1110, 380)
    ctx.set_source_rgb(*color)
    ctx.move_to(440, 1020)
    ctx.curve_to(430, 640, 1150, 560, 1180, 960)
    ctx.curve_to(1185, 1010, 1150, 1040, 1100, 1040)
    ctx.line_to(470, 1060)
    ctx.close_path()
    ctx.fill()
    ctx.set_source_rgb(*BG)
    for i, (x, y) in enumerate([(620, 820), (760, 760), (900, 770), (1030, 830)]):
        ctx.save()
        ctx.translate(x, y)
        ctx.rotate(-0.5 + i * 0.32)
        ctx.scale(70, 22)
        ctx.arc(0, 0, 1, 0, 2 * math.pi)
        ctx.fill()
        ctx.restore()
    ctx.set_source_rgb(*DARK)
    ctx.rectangle(460, 1040, 690, 30)
    ctx.fill()
    tube(ctx, [(600, 1065), (680, 1140)], 8, DARK)
    tube(ctx, [(980, 1065), (900, 1140)], 8, DARK)
    tube(ctx, [(680, 1140), (900, 1140)], 8, DARK)


def render(path, fn, *args):
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    ctx = cairo.Context(surf)
    ctx.set_source_rgb(*BG)
    ctx.paint()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    fn(ctx, *args)
    surf.write_to_png(path)


PRODUTOS = [
    ("aurora-urbana", ["grafite", "areia"], lambda c, col: draw_road_like(c, col, "urbana")),
    ("rota-gravel", ["verde-musgo", "preto"], lambda c, col: draw_road_like(c, col, "gravel")),
    ("brisa-dobravel", ["azul-petroleo", "branco"], draw_dobravel),
    ("serra-mtb", ["laranja", "preto"], lambda c, col: draw_mtb(c, col, False)),
    ("pico-full", ["vermelho", "cinza"], lambda c, col: draw_mtb(c, col, True)),
]

if __name__ == "__main__":
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    for handle, cores, fn in PRODUTOS:
        for cor in cores:
            render(os.path.join(out, f"{handle}-{cor}.png"), fn, hexrgb(CORES[cor]))
    render(os.path.join(out, "capacete-norte-grafite.png"), draw_capacete, hexrgb(CORES["grafite"]))
    print("ok")
