#!/usr/bin/env python3
"""Genera los íconos de pantalla de inicio (panel del dueño y app del vendedor) a partir del logo oficial.
Uso: python3 tools/generar-iconos.py   (requiere Pillow). Corre desde la raíz del repositorio."""
import math
from PIL import Image, ImageDraw

INK = (22, 19, 18, 255)
LOGO = Image.open('assets/logo-nutribites.png').convert('RGBA')
VERSION = 'v3'                         # súbela cada vez que cambie el diseño: obliga a los teléfonos a bajar los íconos nuevos
S = 4                                  # supermuestreo para bordes suaves
M = 512 * S                            # lienzo maestro

TEMAS = {   # nombre: (rayo A, rayo B)
    'admin': ((61, 123, 224), (125, 179, 255)),      # azul vivo
    'vendedor': ((91, 170, 47), (155, 214, 106)),    # verde vivo
}

def rayos(c1, c2, n=24):
    im = Image.new('RGBA', (M, M), c1 + (255,)); d = ImageDraw.Draw(im); cx = cy = M / 2; R = M * 1.2
    for k in range(n):
        if k % 2: continue
        a0 = 2 * math.pi * k / n; a1 = 2 * math.pi * (k + 1) / n
        d.polygon([(cx, cy), (cx + R * math.cos(a0), cy + R * math.sin(a0)), (cx + R * math.cos(a1), cy + R * math.sin(a1))], fill=c2 + (255,))
    # brillo suave al centro para que el logo resalte
    glow = Image.new('RGBA', (M, M), (0, 0, 0, 0)); g = ImageDraw.Draw(glow)
    for i in range(40):
        r = M * 0.62 * (1 - i / 40); g.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(255, 255, 255, 5))
    return Image.alpha_composite(im, glow)

def estrella(d, cx, cy, r, fill, n=9):
    pts = []
    for k in range(n * 2):
        rr = r if k % 2 == 0 else r * 0.74; a = math.pi * k / n - math.pi / 2
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon(pts, fill=fill, outline=INK, width=6 * S // 2)

def tri(d, pts, w):
    d.polygon(pts, fill=(255, 255, 255, 255)); d.line(pts + [pts[0]], fill=INK, width=w, joint='curve')

def confeti(im, compacto):
    d = ImageDraw.Draw(im); w = 5 * S
    p = (lambda x, y: (x * M, y * M))
    if compacto:   # versión "maskable": todo cerca del centro (zona segura)
        estrella(d, *p(.30, .25), M * .085, (255, 201, 60, 255))
        d.ellipse([*(c - M * .045 for c in p(.72, .27)), *(c + M * .045 for c in p(.72, .27))], fill=(255, 111, 168, 255), outline=INK, width=w)
        tri(d, [p(.70, .72), p(.78, .72), p(.74, .65)], w)
        d.ellipse([*(c - M * .04 for c in p(.28, .73)), *(c + M * .04 for c in p(.28, .73))], fill=(255, 140, 66, 255), outline=INK, width=w)
    else:
        estrella(d, *p(.17, .17), M * .10, (255, 201, 60, 255))
        d.ellipse([*(c - M * .055 for c in p(.84, .15)), *(c + M * .055 for c in p(.84, .15))], fill=(255, 111, 168, 255), outline=INK, width=w)
        tri(d, [p(.80, .88), p(.92, .88), p(.86, .77)], w)
        d.ellipse([*(c - M * .05 for c in p(.15, .84)), *(c + M * .05 for c in p(.15, .84))], fill=(255, 140, 66, 255), outline=INK, width=w)
        d.ellipse([*(c - M * .028 for c in p(.5, .11)), *(c + M * .028 for c in p(.5, .11))], fill=(255, 201, 60, 255), outline=INK, width=w)
    return im

def maestro(tema, compacto):
    c1, c2 = TEMAS[tema]
    im = confeti(rayos(c1, c2), compacto)
    w = int(M * (0.70 if compacto else 0.90)); h = int(LOGO.height * w / LOGO.width)
    lg = LOGO.resize((w, h), Image.LANCZOS)
    # sombra suave bajo el logo
    sombra = Image.new('RGBA', (M, M), (0, 0, 0, 0)); sombra.paste((22, 19, 18, 90), ((M - w) // 2 + 6 * S, (M - h) // 2 + 8 * S), lg.split()[3])
    im = Image.alpha_composite(im, sombra); im.alpha_composite(lg, ((M - w) // 2, (M - h) // 2))
    return im.convert('RGB')

for tema, carpeta in (('admin', 'admin'), ('vendedor', 'vendedor')):
    normal, mask = maestro(tema, False), maestro(tema, True)
    for nombre, im, px in (('icon-512', normal, 512), ('icon-192', normal, 192), ('apple-touch-icon', normal, 180), ('favicon-64', normal, 64), ('icon-maskable-512', mask, 512)):
        im.resize((px, px), Image.LANCZOS).save(f'{carpeta}/icons/{nombre}-{VERSION}.png', optimize=True)
    print('listo', carpeta)
