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
