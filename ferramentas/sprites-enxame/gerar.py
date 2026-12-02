#!/usr/bin/env python3
"""Gera o kit de sprites do Enxame Ferrugem.

Cria:
  - jogos/enxame-ferrugem/sprites.png      folha com todos os sprites (tamanho real do jogo)
  - jogos/enxame-ferrugem/sprites.js       mapa: nome -> [x, y, largura, altura, âncora x, âncora y]
  - assets/enxame-ferrugem/kit-sprites.png prancha ampliada com o nome de cada sprite

Uso:  python ferramentas/sprites-enxame/gerar.py      (precisa de Pillow)
Os sprites são desenhados em pixel art no tamanho real (o jogo roda em 480x270)
e ganham contorno escuro automático.
"""
import json, math, os, random
from PIL import Image, ImageDraw, ImageFont

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
JOGO = os.path.join(RAIZ, 'jogos', 'enxame-ferrugem')
ASSETS = os.path.join(RAIZ, 'assets', 'enxame-ferrugem')
FONTES = os.path.join(RAIZ, 'ferramentas', 'previas', 'fontes')

def C(h, a=255):
    h = h.lstrip('#')
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)

# Paleta do jogo
CONTORNO = C('#0b0d17')
BRANCO, CASCO, CASCO2, METAL, METAL2 = C('#f4f8fc'), C('#d8e6f0'), C('#8fa3b5'), C('#a0a8b8'), C('#5a6070')
TEAL, TEAL2 = C('#3fb6c8'), C('#1f7a8a')
ROSA, ROSA2 = C('#ff5d8f'), C('#b8325f')
AMBAR, AMBAR2, AMARELO = C('#ffb347'), C('#c87a1e'), C('#ffe36e')
FERRUGEM, FERRUGEM2, FERRUGEM3, ESCURO = C('#c8612e'), C('#8e4a24'), C('#5a2c17'), C('#2a1610')
VERMELHO, AZUL, AZUL2, VERDE, VERDE2 = C('#ff6a3d'), C('#4da3ff'), C('#1f4f9a'), C('#5be37d'), C('#1f7a3a')
ASA = C('#cfe0ff', 150)
COR_ARMA = {'red': (VERMELHO, C('#9a2f12')), 'blue': (AZUL, AZUL2), 'green': (VERDE, VERDE2), 'speed': (C('#e8e8e8'), METAL2)}

def tela(w, h):
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    return im, ImageDraw.Draw(im)

def contorno(im, cor=CONTORNO):
    """Pinta de escuro cada pixel transparente encostado no desenho."""
    w, h = im.size
    px = im.load()
    out = im.copy()
    po = out.load()
    for y in range(h):
        for x in range(w):
            if px[x, y][3]:
                continue
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nx, ny = x + dx, y + dy
                if 0 <= nx < w and 0 <= ny < h and px[nx, ny][3] > 200:
                    po[x, y] = cor
                    break
    return out

SPRITES = {}  # nome -> (imagem, âncora x, âncora y)
def add(nome, im, ax, ay, borda=True):
    SPRITES[nome] = (contorno(im) if borda else im, ax, ay)

# ---------- nave Andorinha (aponta para a direita) ----------
def nave(quadro):
    im, d = tela(34, 22)
    d.polygon([(19, 8), (12, 1), (9, 2), (13, 8)], fill=TEAL)
    d.polygon([(19, 14), (12, 21), (9, 20), (13, 14)], fill=TEAL)
    d.line([(11, 2), (15, 7)], fill=TEAL2)
    d.line([(11, 20), (15, 15)], fill=TEAL2)
    d.polygon([(32, 11), (21, 6), (9, 7), (9, 15), (21, 16)], fill=CASCO)
    d.polygon([(32, 11), (21, 13), (9, 13), (9, 15), (21, 16)], fill=CASCO2)
    d.rectangle([9, 7, 12, 15], fill=METAL)
    d.line([(10, 8), (10, 14)], fill=METAL2)
    d.line([(14, 9), (26, 10)], fill=BRANCO)
    d.line([(12, 13), (20, 13)], fill=TEAL)
    d.ellipse([20, 8, 26, 11], fill=ROSA)
    d.point((22, 9), fill=BRANCO)
    tam = 5 if quadro == 0 else 8
    d.polygon([(9, 9), (9 - tam, 11), (9, 13)], fill=AMBAR)
    d.polygon([(9, 10), (9 - tam + 3, 11), (9, 12)], fill=AMARELO)
    return im
for q in range(2):
    add(f'ship_{q}', nave(q), 19, 11)

# ---------- Núcleo: anel de espinhos (gira) e esfera colorida ----------
im, d = tela(22, 22)
for i in range(6):
    a = i * math.pi / 3
    pts = [(11 + math.cos(a) * 10, 11 + math.sin(a) * 10),
           (11 + math.cos(a + .35) * 6, 11 + math.sin(a + .35) * 6),
           (11 + math.cos(a - .35) * 6, 11 + math.sin(a - .35) * 6)]
    d.polygon(pts, fill=AMBAR)
d.ellipse([4, 4, 18, 18], outline=AMBAR2)
add('module_ring', im, 11, 11)
for arma in ('red', 'blue', 'green'):
    cor, sombra = COR_ARMA[arma]
    im, d = tela(14, 14)
    d.ellipse([1, 1, 12, 12], fill=sombra)
    d.ellipse([1, 1, 11, 11], fill=cor)
    d.ellipse([3, 3, 6, 6], fill=BRANCO)
    add(f'module_{arma}', im, 7, 7)

# ---------- drone (besouro, olha para a esquerda) ----------
def drone(quadro):
    im, d = tela(22, 24)
    if quadro == 0:
        d.ellipse([8, 1, 18, 8], fill=ASA); d.ellipse([8, 16, 18, 23], fill=ASA)
    else:
        d.ellipse([10, 3, 20, 9], fill=ASA); d.ellipse([10, 15, 20, 21], fill=ASA)
    d.line([(6, 8), (3, 4)], fill=FERRUGEM3); d.line([(6, 16), (3, 20)], fill=FERRUGEM3)
    d.ellipse([3, 7, 19, 17], fill=FERRUGEM)
    d.chord([3, 7, 19, 17], 0, 180, fill=FERRUGEM2)
    d.line([(12, 8), (12, 16)], fill=FERRUGEM3)
    d.line([(8, 9), (11, 9)], fill=C('#e08a52'))
    d.rectangle([4, 11, 5, 12], fill=AMARELO)
    return im
for q in range(2):
    add(f'drone_{q}', drone(q), 11, 12)

# ---------- dardo (olha para a esquerda) ----------
im, d = tela(20, 16)
d.polygon([(1, 8), (15, 1), (12, 8), (15, 15)], fill=FERRUGEM)
d.polygon([(1, 8), (12, 8), (15, 15)], fill=FERRUGEM2)
d.polygon([(15, 1), (18, 3), (14, 6)], fill=FERRUGEM3)
d.polygon([(15, 15), (18, 13), (14, 10)], fill=FERRUGEM3)
d.rectangle([10, 7, 13, 8], fill=ROSA)
add('dart', im, 9, 8)

# ---------- torreta (base; o cano é desenhado pelo jogo) ----------
im, d = tela(22, 12)
d.rectangle([2, 7, 19, 11], fill=ESCURO)
d.line([(3, 8), (18, 8)], fill=FERRUGEM3)
d.pieslice([4, 1, 17, 14], 180, 360, fill=FERRUGEM)
d.pieslice([4, 1, 17, 14], 180, 250, fill=C('#e08a52'))
for x in (5, 10, 15):
    d.point((x, 10), fill=AMBAR)
add('turret', im, 11, 6)

# ---------- cargueiro (solta as cápsulas) ----------
def cargueiro(quadro):
    im, d = tela(30, 22)
    d.polygon([(21, 3), (28, 1), (26, 7)], fill=FERRUGEM3)
    d.polygon([(21, 19), (28, 21), (26, 15)], fill=FERRUGEM3)
    d.rounded_rectangle([2, 3, 26, 18], 6, fill=FERRUGEM3)
    d.rounded_rectangle([4, 5, 24, 16], 5, fill=FERRUGEM)
    d.line([(6, 6), (20, 6)], fill=C('#e08a52'))
    d.rectangle([8, 5, 9, 16], fill=FERRUGEM2); d.rectangle([19, 5, 20, 16], fill=FERRUGEM2)
    d.ellipse([11, 7, 17, 13], fill=ESCURO)
    d.ellipse([12, 8, 16, 12], fill=AMARELO if quadro == 0 else AMBAR2)
    if quadro == 0:
        d.point((13, 9), fill=BRANCO)
    return im
for q in range(2):
    add(f'carrier_{q}', cargueiro(q), 14, 10)

# ---------- blindado (hexágono) ----------
im, d = tela(38, 38)
hexa = lambda r: [(19 + math.cos(i * math.pi / 3 + math.pi / 6) * r, 19 + math.sin(i * math.pi / 3 + math.pi / 6) * r) for i in range(6)]
d.polygon(hexa(17), fill=FERRUGEM3)
d.polygon(hexa(13), fill=FERRUGEM)
d.polygon(hexa(13)[3:6] + [(19, 19)], fill=C('#e08a52'))
d.polygon(hexa(9), fill=FERRUGEM2)
for p in hexa(15):
    d.point(p, fill=AMBAR)
d.ellipse([8, 14, 18, 24], fill=ESCURO)
d.ellipse([10, 16, 15, 21], fill=ROSA)
d.point((11, 17), fill=BRANCO)
add('heavy', im, 19, 19)

# ---------- cápsulas (a letra é escrita pelo jogo) ----------
for arma in ('red', 'blue', 'green', 'speed'):
    cor, sombra = COR_ARMA[arma]
    im, d = tela(18, 16)
    d.rounded_rectangle([1, 1, 16, 14], 3, fill=cor)
    d.rounded_rectangle([3, 3, 14, 12], 2, fill=C('#1b2030'))
    d.line([(3, 2), (13, 2)], fill=BRANCO)
    add(f'cap_{arma}', im, 9, 8)

# ---------- tiros ----------
im, d = tela(9, 9); d.ellipse([1, 1, 7, 7], fill=ROSA); d.ellipse([3, 3, 5, 5], fill=C('#ffe1ea'))
add('ebullet', im, 4, 4)
im, d = tela(10, 4); d.rectangle([0, 1, 9, 2], fill=TEAL); d.rectangle([3, 1, 9, 2], fill=BRANCO)
add('shot_pea', im, 5, 2, borda=False)
for arma, nome in (('red', 'shot_red'), ('blue', 'shot_blue')):
    cor, sombra = COR_ARMA[arma]
    im, d = tela(12, 5); d.rectangle([0, 1, 11, 3], fill=sombra); d.rectangle([3, 1, 11, 3], fill=cor); d.line([(6, 2), (11, 2)], fill=BRANCO)
    add(nome, im, 6, 2, borda=False)
im, d = tela(11, 7)
d.polygon([(10, 3), (7, 1), (2, 1), (2, 5), (7, 5)], fill=VERDE)
d.rectangle([2, 1, 4, 5], fill=VERDE2)
d.point((0, 3), fill=AMBAR); d.point((1, 3), fill=AMARELO)
add('shot_green', im, 6, 3)

# ---------- explosão (4 quadros) ----------
rnd = random.Random(7)
for q in range(4):
    im, d = tela(28, 28)
    r = 5 + q * 3
    cores = [(BRANCO, AMARELO, AMBAR), (AMARELO, AMBAR, VERMELHO), (AMBAR, VERMELHO, FERRUGEM), (C('#6b5a55', 200), C('#3f3436', 170), C('#2a2224', 120))][q]
    d.ellipse([14 - r, 14 - r, 14 + r, 14 + r], fill=cores[2])
    d.ellipse([14 - r * .7, 14 - r * .7, 14 + r * .7, 14 + r * .7], fill=cores[1])
    d.ellipse([14 - r * .35, 14 - r * .35, 14 + r * .35, 14 + r * .35], fill=cores[0])
    if q >= 2:  # buracos de fumaça
        for _ in range(5 + q * 3):
            x, y = rnd.randint(14 - r, 14 + r), rnd.randint(14 - r, 14 + r)
            d.ellipse([x - 1, y - 1, x + 1, y + 1], fill=(0, 0, 0, 0))
    for _ in range(4 + q * 2):
        a = rnd.random() * math.tau
        dist = r + 1 + rnd.random() * 3
        d.point((14 + math.cos(a) * dist, 14 + math.sin(a) * dist), fill=cores[1])
    add(f'boom_{q}', im, 14, 14, borda=False)

# ---------- Mãe-Colmeia (corpo, olho e pálpebra) ----------
im, d = tela(132, 118)
cx, cy = 70, 59  # centro do corpo; o centro da chefe no jogo fica em (60, 59)
for i, cor in enumerate((ESCURO, FERRUGEM2, FERRUGEM3, FERRUGEM2, FERRUGEM3)):
    rx, ry = 56 - i * 9, 50 - i * 9
    ox = i * 5
    d.ellipse([cx + ox - rx, cy - ry, cx + ox + rx, cy + ry], fill=cor)
for i in range(16):  # favos
    a = i * math.tau / 16
    x, y = cx + 8 + math.cos(a) * 30, cy + math.sin(a) * 28
    d.regular_polygon((x, y, 4), 6, fill=FERRUGEM, outline=ESCURO)
for i in range(24):  # rebites
    a = i * math.tau / 24
    d.rectangle([cx + math.cos(a) * 50, cy + math.sin(a) * 45, cx + math.cos(a) * 50 + 1, cy + math.sin(a) * 45 + 1], fill=AMBAR)
d.arc([cx - 50, cy - 46, cx + 50, cy + 46], 200, 300, fill=C('#e08a52'))
d.ellipse([26 - 18, cy - 18, 26 + 18, cy + 18], fill=C('#120a0e'))
d.ellipse([26 - 18, cy - 18, 26 + 18, cy + 18], outline=FERRUGEM3)
add('boss_body', im, 60, 59)

im, d = tela(26, 26)
d.ellipse([2, 2, 23, 23], fill=ROSA2)
d.ellipse([2, 2, 22, 22], fill=ROSA)
d.ellipse([8, 8, 16, 16], fill=C('#5a1030'))
d.ellipse([6, 5, 10, 9], fill=C('#ffe1ea'))
add('boss_eye', im, 13, 13)

im, d = tela(40, 21)
d.polygon([(1, 20), (1, 9), (8, 2), (31, 2), (38, 9), (38, 20)], fill=FERRUGEM2)
d.polygon([(3, 20), (3, 10), (9, 4), (30, 4), (36, 10), (36, 13), (3, 13)], fill=C('#a8582a'))
d.line([(2, 19), (37, 19)], fill=AMBAR)
for x in (6, 13, 20, 27, 34):
    d.point((x, 16), fill=AMBAR)
add('boss_lid', im, 20, 20)

# ================= FASES 2 A 8 =================
GELO, GELO2, GELO3, GELO4 = C('#d8f4ff'), C('#8fd8ff'), C('#4aa8d8'), C('#1d4d6e')
ACO, ACO2, ACO3 = C('#9fb4cc'), C('#4a566c'), C('#2b3240')
CARNE, CARNE2, CARNE3 = C('#ff5d8f'), C('#c8325f'), C('#5e1d4a')
ROCHA, ROCHA2, ROCHA3 = C('#8e7d76'), C('#6b5a55'), C('#4a3c38')

def pedra(r, semente):
    rg = random.Random(semente)
    t = r * 2 + 4
    im, d = tela(t, t)
    c = t / 2
    pts = []
    for i in range(11):
        a = i * math.tau / 11
        rr = r * (0.78 + rg.random() * 0.22)
        pts.append((c + math.cos(a) * rr, c + math.sin(a) * rr))
    d.polygon(pts, fill=ROCHA2)
    d.polygon(pts[6:11] + [(c, c)], fill=ROCHA3)
    d.polygon(pts[1:4] + [(c, c)], fill=ROCHA)
    for _ in range(max(2, r // 4)):
        x, y, s = c + rg.uniform(-r * .5, r * .5), c + rg.uniform(-r * .5, r * .5), rg.randint(1, max(2, r // 5))
        d.ellipse([x - s, y - s, x + s, y + s], fill=ROCHA3)
        d.point((x - s + 1, y - s + 1), fill=ROCHA)
    return im
add('rock_big', pedra(14, 3), 16, 16)
add('rock_small', pedra(7, 9), 9, 9)

# estalactite de gelo (cai do teto)
im, d = tela(14, 26)
d.polygon([(7, 25), (12, 8), (9, 1), (5, 1), (2, 8)], fill=GELO2)
d.polygon([(7, 25), (2, 8), (5, 1), (7, 1)], fill=GELO)
d.line([(7, 3), (7, 22)], fill=GELO3)
add('shard', im, 7, 4)

# casulo das paredes vivas (versão do chão; no teto o jogo espelha)
im, d = tela(26, 18)
d.ellipse([2, 9, 23, 17], fill=CARNE3)
d.ellipse([5, 1, 20, 15], fill=CARNE2)
d.ellipse([6, 2, 17, 12], fill=CARNE)
d.ellipse([10, 2, 15, 6], fill=C('#2a0f24'))
d.line([(4, 13), (8, 9)], fill=CARNE3); d.line([(21, 13), (17, 9)], fill=CARNE3)
add('pod', im, 13, 13)

# esporo teleguiado
im, d = tela(14, 14)
for i in range(6):
    a = i * math.pi / 3
    d.line([(7, 7), (7 + math.cos(a) * 6, 7 + math.sin(a) * 6)], fill=C('#7a2fa0'))
d.ellipse([3, 3, 10, 10], fill=C('#b05bd8'))
d.ellipse([4, 4, 7, 7], fill=C('#e3b3ff'))
add('spore', im, 7, 7)

# mina (2 quadros: luz acesa e apagada)
for q in range(2):
    im, d = tela(22, 22)
    for i in range(8):
        a = i * math.pi / 4
        d.line([(11 + math.cos(a) * 6, 11 + math.sin(a) * 6), (11 + math.cos(a) * 10, 11 + math.sin(a) * 10)], fill=METAL)
    d.ellipse([4, 4, 17, 17], fill=C('#2b2f3a'))
    d.ellipse([5, 5, 12, 12], fill=C('#454b5a'))
    d.ellipse([8, 8, 13, 13], fill=VERMELHO if q == 0 else C('#5a1a10'))
    add(f'mine_{q}', im, 11, 11)

# --- Leviatã de Gelo (fase 2): cabeça e anel do corpo, olhando para a esquerda ---
im, d = tela(38, 30)
d.polygon([(24, 5), (34, 1), (30, 9)], fill=GELO)
d.polygon([(24, 25), (34, 29), (30, 21)], fill=GELO)
d.ellipse([12, 4, 36, 26], fill=GELO3)
d.chord([12, 4, 36, 26], 0, 180, fill=GELO4)
d.polygon([(1, 15), (16, 7), (18, 15)], fill=GELO2)
d.polygon([(1, 16), (18, 16), (15, 23)], fill=GELO3)
for x in (5, 9, 13):
    d.point((x, 16), fill=BRANCO)
d.rectangle([15, 10, 17, 12], fill=VERMELHO)
d.line([(20, 8), (32, 8)], fill=GELO)
add('serp_head', im, 19, 15)
im, d = tela(26, 26)
d.polygon([(13, 1), (17, 6), (9, 6)], fill=GELO)
d.polygon([(13, 25), (17, 20), (9, 20)], fill=GELO)
d.ellipse([3, 4, 23, 22], fill=GELO4)
d.ellipse([4, 5, 21, 19], fill=GELO3)
d.ellipse([7, 7, 14, 13], fill=GELO2)
add('serp_seg', im, 13, 13)

# --- Guindaste Titã (fase 3): corpo preso no teto e garra ---
im, d = tela(116, 66)
d.rectangle([4, 0, 111, 50], fill=ACO2)
d.rectangle([4, 0, 111, 6], fill=ACO3)
for x in range(4, 112, 12):
    d.polygon([(x, 50), (x + 6, 50), (x + 12, 60), (x + 6, 60)], fill=AMARELO)
d.rectangle([4, 50, 111, 51], fill=ACO3)
d.polygon([(4, 50), (4, 60), (10, 60)], fill=AMARELO)
for x in range(12, 110, 16):
    d.point((x, 10), fill=ACO); d.point((x, 42), fill=ACO)
d.rectangle([60, 14, 104, 36], fill=ACO3)
for x in range(64, 102, 8):
    d.rectangle([x, 18, x + 4, 32], fill=C('#1a1d24'))
d.ellipse([10, 14, 46, 48], fill=C('#120a0e'))
d.ellipse([10, 14, 46, 48], outline=ACO)
add('crane_body', im, 58, 0)
im, d = tela(36, 32)
d.rectangle([12, 0, 23, 9], fill=ACO2)
d.rectangle([13, 1, 22, 3], fill=ACO)
d.polygon([(12, 8), (4, 14), (3, 27), (8, 30), (8, 20), (14, 12)], fill=METAL)
d.polygon([(23, 8), (31, 14), (32, 27), (27, 30), (27, 20), (21, 12)], fill=METAL)
d.polygon([(12, 8), (4, 14), (3, 27), (5, 27), (6, 16), (13, 10)], fill=BRANCO)
add('crane_claw', im, 18, 4)

# --- Coração do Recife (fase 4) e células-escudo ---
im, d = tela(76, 72)
d.ellipse([4, 6, 40, 42], fill=CARNE2)
d.ellipse([34, 6, 70, 42], fill=CARNE2)
d.polygon([(6, 30), (70, 30), (37, 68)], fill=CARNE2)
d.ellipse([8, 9, 32, 33], fill=CARNE)
d.polygon([(10, 28), (34, 28), (30, 46)], fill=CARNE)
d.ellipse([14, 13, 22, 20], fill=C('#ffd0e0'))
for pts in ([(37, 14), (44, 28), (40, 44), (46, 56)], [(54, 16), (58, 30), (52, 42)], [(24, 40), (30, 50), (36, 58)]):
    d.line(pts, fill=CARNE3, width=2)
d.ellipse([24, 22, 52, 50], fill=C('#2a0f24'))
add('heart', im, 37, 36)
im, d = tela(18, 18)
d.ellipse([2, 2, 15, 15], fill=C('#ffb3d1'))
d.ellipse([3, 3, 12, 12], fill=C('#ffd8e8'))
d.ellipse([7, 7, 11, 11], fill=CARNE2)
add('heart_cell', im, 9, 9)

# --- Olho Solar (fase 5) ---
im, d = tela(96, 96)
for i in range(12):
    a = i * math.tau / 12
    d.polygon([(48 + math.cos(a) * 47, 48 + math.sin(a) * 47),
               (48 + math.cos(a + .22) * 34, 48 + math.sin(a + .22) * 34),
               (48 + math.cos(a - .22) * 34, 48 + math.sin(a - .22) * 34)], fill=VERMELHO)
d.ellipse([10, 10, 86, 86], fill=VERMELHO)
d.ellipse([14, 14, 82, 82], fill=AMBAR)
d.ellipse([22, 22, 74, 74], fill=AMARELO)
d.ellipse([24, 18, 44, 34], fill=C('#fff6c2'))
d.ellipse([30, 30, 66, 66], fill=C('#3a1a05'))
add('sun', im, 48, 48)
im, d = tela(28, 28)
d.ellipse([2, 2, 25, 25], fill=AMARELO)
d.ellipse([7, 7, 20, 20], fill=AMBAR2)
d.rectangle([12, 6, 15, 21], fill=C('#2a1206'))
d.ellipse([7, 6, 11, 10], fill=BRANCO)
add('sun_eye', im, 14, 14)

# --- Couraçado (fase 6): casco e ponte de comando ---
im, d = tela(206, 66)
d.polygon([(1, 34), (24, 10), (205, 10), (205, 65), (34, 65)], fill=ACO2)
d.polygon([(1, 34), (34, 65), (205, 65), (205, 46), (30, 46)], fill=ACO3)
d.line([(24, 10), (205, 10)], fill=ACO)
d.line([(14, 22), (205, 22)], fill=C('#5c6880'))
for x in range(40, 200, 18):
    d.ellipse([x, 28, x + 5, 33], fill=AMARELO)
for x in range(30, 205, 34):
    d.line([(x, 11), (x, 45)], fill=ACO3)
d.text((150, 50), 'F-6', fill=ACO)
add('ship_hull', im, 103, 65)
im, d = tela(44, 48)
d.rectangle([6, 14, 37, 47], fill=ACO2)
d.rectangle([12, 2, 31, 16], fill=C('#5c6880'))
d.rectangle([14, 6, 29, 10], fill=AMARELO)
d.line([(21, 0), (21, 3)], fill=ACO)
d.rectangle([6, 14, 37, 16], fill=ACO)
d.ellipse([10, 22, 34, 46], fill=C('#120a0e'))
add('ship_bridge', im, 22, 47)

# --- Colecionador (fase 7): ímã gigante ---
im, d = tela(88, 88)
d.ellipse([4, 4, 83, 83], fill=ACO2)
d.ellipse([8, 8, 79, 79], fill=METAL)
d.ellipse([24, 24, 63, 63], fill=(0, 0, 0, 0))
d.rectangle([0, 30, 44, 57], fill=(0, 0, 0, 0))
d.rectangle([4, 14, 22, 29], fill=VERMELHO)
d.rectangle([4, 58, 22, 73], fill=AZUL)
d.ellipse([30, 30, 58, 58], fill=C('#120a0e'))
d.arc([8, 8, 79, 79], 200, 300, fill=BRANCO)
for i in range(6):
    a = -1.2 + i * .48
    d.point((44 + math.cos(a) * 34, 44 + math.sin(a) * 34), fill=AMBAR)
add('collector', im, 44, 44)

# --- Rainha Ferrugem (fase 8) ---
im, d = tela(132, 108)
d.ellipse([40, 2, 120, 46], fill=C('#cfe0ff', 120))
d.ellipse([40, 62, 120, 106], fill=C('#cfe0ff', 120))
d.line([(50, 24), (110, 14)], fill=C('#ffffff', 160)); d.line([(50, 84), (110, 94)], fill=C('#ffffff', 160))
d.ellipse([60, 30, 128, 78], fill=FERRUGEM3)
for i in range(4):
    d.ellipse([66 + i * 14, 34, 86 + i * 14, 74], fill=FERRUGEM if i % 2 == 0 else FERRUGEM2)
d.line([(70, 36), (118, 36)], fill=AMBAR)
d.ellipse([26, 32, 70, 76], fill=FERRUGEM2)
d.ellipse([28, 34, 64, 70], fill=FERRUGEM)
for x, y in ((34, 30), (44, 26), (54, 28)):
    d.polygon([(x, y + 6), (x + 3, y - 6), (x + 6, y + 6)], fill=AMARELO)
d.polygon([(28, 46), (6, 40), (14, 52)], fill=AMBAR2)
d.polygon([(28, 62), (6, 68), (14, 56)], fill=AMBAR2)
d.ellipse([22, 41, 48, 67], fill=C('#120a0e'))
add('queen', im, 64, 54)
im, d = tela(28, 28)
d.ellipse([2, 2, 25, 25], fill=AMARELO)
d.ellipse([5, 5, 22, 22], fill=AMBAR)
d.ellipse([9, 9, 18, 18], fill=VERMELHO)
d.ellipse([11, 11, 15, 15], fill=C('#2a0606'))
d.ellipse([7, 6, 10, 9], fill=BRANCO)
add('queen_core', im, 14, 14)

# ---------- empacota numa folha (prateleiras) ----------
LARG = 256
ordem = sorted(SPRITES, key=lambda n: -SPRITES[n][0].size[1])
x = y = alt = 0
pos = {}
for n in ordem:
    w, h = SPRITES[n][0].size
    if x + w > LARG:
        x, y, alt = 0, y + alt + 1, 0
    pos[n] = (x, y)
    x += w + 1
    alt = max(alt, h)
folha = Image.new('RGBA', (LARG, y + alt), (0, 0, 0, 0))
mapa = {}
for n, (px, py) in pos.items():
    im, ax, ay = SPRITES[n]
    folha.paste(im, (px, py))
    mapa[n] = [px, py, im.size[0], im.size[1], ax, ay]
os.makedirs(JOGO, exist_ok=True)
folha.save(os.path.join(JOGO, 'sprites.png'))
with open(os.path.join(JOGO, 'sprites.js'), 'w', encoding='utf-8', newline='\n') as f:
    f.write('// Gerado por ferramentas/sprites-enxame/gerar.py. Não edite à mão.\n')
    f.write('// nome: [x, y, largura, altura, âncora x, âncora y] dentro de sprites.png\n')
    f.write('window.SPRITES = { img: "sprites.png", frames: ' + json.dumps(mapa, separators=(',', ':')) + ' };\n')

# ---------- prancha para ver o kit ----------
GRUPOS = [
    ('Nave Andorinha e Núcleo', ['ship_0', 'ship_1', 'module_ring', 'module_red', 'module_blue', 'module_green']),
    ('Inimigos', ['drone_0', 'drone_1', 'dart', 'turret', 'carrier_0', 'carrier_1', 'heavy']),
    ('Mãe-Colmeia', ['boss_body', 'boss_eye', 'boss_lid']),
    ('Cápsulas e tiros', ['cap_red', 'cap_blue', 'cap_green', 'cap_speed', 'shot_pea', 'shot_red', 'shot_blue', 'shot_green', 'ebullet']),
    ('Explosão', ['boom_0', 'boom_1', 'boom_2', 'boom_3']),
    ('Perigos das fases 2 a 8', ['rock_big', 'rock_small', 'shard', 'pod', 'spore', 'mine_0', 'mine_1']),
    ('Chefes das fases 2 a 5', ['serp_head', 'serp_seg', 'crane_body', 'crane_claw', 'heart', 'heart_cell', 'sun', 'sun_eye']),
    ('Chefes das fases 6 a 8', ['ship_hull', 'ship_bridge', 'collector', 'queen', 'queen_core']),
]
ESC = 4
titulo = ImageFont.truetype(os.path.join(FONTES, 'nunito-latin-800-normal.ttf'), 30)
grupo_f = ImageFont.truetype(os.path.join(FONTES, 'nunito-latin-800-normal.ttf'), 20)
nome_f = ImageFont.truetype(os.path.join(FONTES, 'nunito-latin-400-normal.ttf'), 15)
LP = 1200
linhas = []
for g, nomes in GRUPOS:
    fila, lx, la = [], 0, 0
    filas = []
    for n in nomes:
        w, h = SPRITES[n][0].size
        w, h = w * ESC, h * ESC
        cw = max(w, 90)
        if lx + cw > LP - 80 and fila:
            filas.append((fila, la)); fila, lx, la = [], 0, 0
        fila.append((n, cw)); lx += cw + 24; la = max(la, h)
    filas.append((fila, la))
    linhas.append((g, filas))
altura = 90 + sum(50 + sum(la + 40 for _, la in filas) for _, filas in linhas)
pr = Image.new('RGBA', (LP, altura), C('#0b0e1c'))
d = ImageDraw.Draw(pr)
d.text((40, 28), 'Enxame Ferrugem · kit de sprites', font=titulo, fill=AMBAR)
yy = 90
for g, filas in linhas:
    d.text((40, yy), g, font=grupo_f, fill=TEAL)
    yy += 40
    for fila, la in filas:
        xx = 40
        for n, cw in fila:
            im = SPRITES[n][0]
            big = im.resize((im.size[0] * ESC, im.size[1] * ESC), Image.NEAREST)
            d.rectangle([xx - 4, yy - 4, xx + cw + 4, yy + la + 4], fill=C('#141a30'))
            pr.alpha_composite(big, (xx + (cw - big.size[0]) // 2, yy + (la - big.size[1]) // 2))
            d.text((xx, yy + la + 8), n, font=nome_f, fill=C('#a9b3c8'))
            xx += cw + 24
        yy += la + 40
    yy += 10
os.makedirs(ASSETS, exist_ok=True)
pr.convert('RGB').save(os.path.join(ASSETS, 'kit-sprites.png'))
print(f'{len(SPRITES)} sprites · folha {folha.size[0]}x{folha.size[1]}')
