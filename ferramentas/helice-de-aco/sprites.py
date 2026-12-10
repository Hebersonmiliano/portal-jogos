#!/usr/bin/env python3
"""Gera os sprites de Hélice de Aço a partir de pequenos modelos de voxels (cubinhos).

Cada modelo é montado com caixas, cilindros e elipsoides. O programa desenha os
cubinhos na mesma projeção isométrica do jogo (1 bloco do mapa = 8 voxels) e
junta tudo numa folha de sprites.

Saída: jogos/helice-de-aco/sprites.js  (window.SPRITES = {img, s})
       e uma prévia ampliada em ferramentas/helice-de-aco/previa-sprites.png

Uso:  python ferramentas/helice-de-aco/sprites.py      (precisa de Pillow)
"""
import base64, io, json, math, os, random
from PIL import Image

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
SAIDA_JS = os.path.join(RAIZ, 'jogos', 'helice-de-aco', 'sprites.js')
PREVIA = os.path.join(os.path.dirname(__file__), 'previa-sprites.png')
CONTORNO = (18, 14, 12, 255)


def rgb(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def tom(c, f):
    if f < 0:
        return tuple(max(0, int(v * (1 + f))) for v in c)
    return tuple(min(255, int(v + (255 - v) * f)) for v in c)


# ---------------------------------------------------------------- modelos
class Modelo(dict):
    """Dicionário (x, y, z) -> cor '#rrggbb'. x aponta para a frente do objeto."""

    def caixa(self, x0, x1, y0, y1, z0, z1, cor):
        for x in range(x0, x1 + 1):
            for y in range(y0, y1 + 1):
                for z in range(z0, z1 + 1):
                    self[(x, y, z)] = cor
        return self

    def elipsoide(self, cx, cy, cz, rx, ry, rz, cor):
        for x in range(math.floor(cx - rx), math.ceil(cx + rx) + 1):
            for y in range(math.floor(cy - ry), math.ceil(cy + ry) + 1):
                for z in range(math.floor(cz - rz), math.ceil(cz + rz) + 1):
                    if ((x + .5 - cx) / rx) ** 2 + ((y + .5 - cy) / ry) ** 2 + ((z + .5 - cz) / rz) ** 2 <= 1:
                        self[(x, y, z)] = cor
        return self

    def cilindro(self, cx, cy, r, z0, z1, cor):
        for x in range(math.floor(cx - r), math.ceil(cx + r) + 1):
            for y in range(math.floor(cy - r), math.ceil(cy + r) + 1):
                if (x + .5 - cx) ** 2 + (y + .5 - cy) ** 2 <= r * r:
                    for z in range(z0, z1 + 1):
                        self[(x, y, z)] = cor
        return self

    def pinta(self, cond, cor):
        for k in list(self):
            if cond(*k):
                self[k] = cor
        return self


def girar(m, a):
    """Gira o modelo em torno do eixo vertical (amostragem do vizinho mais próximo)."""
    if a == 0:
        return m
    ca, sa = math.cos(a), math.sin(a)
    raio = max(math.hypot(x + .5, y + .5) for x, y, _ in m) + 1
    R = math.ceil(raio)
    zs = sorted({k[2] for k in m})
    out = Modelo()
    for z in zs:
        for ox in range(-R, R + 1):
            for oy in range(-R, R + 1):
                px, py = ox + .5, oy + .5
                k = (math.floor(ca * px + sa * py), math.floor(-sa * px + ca * py), z)
                if k in m:
                    out[(ox, oy, z)] = m[k]
    return out


# Máscara de um cubinho: 4x4 pixels, T = topo, L = face esquerda (+y), R = face direita (+x)
MASCARA = [(1, 0, 'T'), (2, 0, 'T'), (0, 1, 'T'), (1, 1, 'T'), (2, 1, 'T'), (3, 1, 'T'),
           (0, 2, 'L'), (1, 2, 'L'), (2, 2, 'R'), (3, 2, 'R'),
           (0, 3, 'L'), (1, 3, 'L'), (2, 3, 'R'), (3, 3, 'R')]


def desenhar(m, ruido=.04, contorno=True):
    """Desenha o modelo e devolve (imagem, ancora_x, ancora_y).
    A âncora é o pixel do ponto (0, 0, 0) do mundo: o centro do objeto no chão."""
    pix = {}
    for (x, y, z), cor in sorted(m.items(), key=lambda kv: (kv[0][0] + kv[0][1] + kv[0][2], kv[0][2])):
        base = rgb(cor)
        j = random.Random(x * 73856093 ^ y * 19349663 ^ z * 83492791).uniform(-ruido, ruido)
        base = tom(base, j)
        faces = {'T': tom(base, .14), 'L': base, 'R': tom(base, -.24)}
        # sombreado extra: face de cima mais escura quando há algo logo acima
        sx, sy = (x - y) * 2, (x + y) - (z + 1) * 2
        for dx, dy, f in MASCARA:
            pix[(sx - 2 + dx, sy + dy)] = faces[f]
    xs = [p[0] for p in pix]
    ys = [p[1] for p in pix]
    pad = 1 if contorno else 0
    x0, y0 = min(xs) - pad, min(ys) - pad
    w, h = max(xs) - x0 + 1 + pad, max(ys) - y0 + 1 + pad
    img = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    px = img.load()
    for (x, y), c in pix.items():
        px[x - x0, y - y0] = c + (255,)
    if contorno:
        borda = []
        for y in range(h):
            for x in range(w):
                if px[x, y][3]:
                    continue
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < w and 0 <= ny < h and px[nx, ny][3] == 255:
                        borda.append((x, y))
                        break
        for x, y in borda:
            px[x, y] = CONTORNO
    return img, -x0, -y0


# ---------------------------------------------------------------- paleta
CREME, FAIXA, VIDRO, GRAFITE = '#ece6d4', '#2bb3a6', '#8fdcf6', '#4b4f58'
COBRE, COBRE_ESC, COBRE_CLARO = '#b8692f', '#6b3a1f', '#d8873f'
CINZA, CINZA_ESC, CINZA_CLARO = '#7c7f88', '#3a3d44', '#a3a7ae'
VERMELHO, OLIVA = '#d23b2f', '#58603f'


def helicoptero(corpo=CREME, faixa=FAIXA, vidro=VIDRO, motor=CINZA, camuflagem=None, armas=None, asas=None):
    """Helicóptero do jogador. Libélula (padrão), Jararaca (exército) e Fênix (secreto) mudam cores e peças."""
    m = Modelo()
    for y in (-3, 2):                                   # esquis
        m.caixa(-4, 5, y, y, 0, 0, GRAFITE)
        for x in (-2, 3):
            m.caixa(x, x, y, y, 1, 1, GRAFITE)
    m.elipsoide(1, -.5, 4, 5.5, 3.2, 2.8, corpo)       # cabine
    m.caixa(-12, -4, -1, 0, 4, 5, corpo)               # cauda
    m.caixa(-10, -9, -4, 3, 5, 5, corpo)                # estabilizador
    if camuflagem:                                      # manchas de camuflagem
        m.pinta(lambda x, y, z: (x * 7 + y * 5 + z * 3) % 11 < 3, camuflagem[0])
        m.pinta(lambda x, y, z: (x * 3 - y * 7 + z * 5) % 13 < 2, camuflagem[1])
    m.pinta(lambda x, y, z: x in (-1, 0) and z >= 2, faixa)
    m.pinta(lambda x, y, z: x >= 4 and z >= 4, vidro)
    m.pinta(lambda x, y, z: x >= 6 and z == 3, vidro)
    m.caixa(-13, -12, -1, 0, 4, 10, faixa)              # leme
    m.caixa(-3, 1, -2, 1, 6, 7, motor)                  # motor
    if armas:                                           # casulos de foguetes nas laterais
        for y in (-5, 4):
            m.caixa(-1, 3, y, y, 3, 4, armas)
            m[(4, y, 3)] = m[(4, y, 4)] = GRAFITE
        m.caixa(-1, 0, -4, 3, 4, 4, armas)
    if asas:                                            # asas curtas e turbinas douradas
        for y in (-6, -5, 4, 5):
            m.caixa(-3, 0, y, y, 5, 5, asas)
        for y in (-6, 5):
            m.caixa(-5, -4, y, y, 4, 6, faixa)
    m.caixa(-1, 0, -1, 0, 8, 8, GRAFITE)                # mastro
    m[(-13, 1, 7)] = GRAFITE                            # rotor de cauda
    m[(-13, 1, 8)] = GRAFITE
    return m


def jipe():
    m = Modelo()
    for x in (-3, 2):
        for y in (-3, 2):
            m.caixa(x, x + 1, y, y, 0, 1, CINZA_ESC)
    m.caixa(-4, 4, -2, 1, 1, 2, COBRE)
    m.caixa(-2, 0, -2, 1, 3, 3, COBRE_CLARO)
    m.caixa(4, 4, -2, 1, 2, 2, '#ffcf5a')               # faróis
    m.pinta(lambda x, y, z: x == 4 and y in (-1, 0) and z == 2, COBRE)
    return m


def barco():
    m = Modelo()
    for x in range(-6, 8):
        meia = 3 if x < 3 else max(0, 3 - (x - 2))
        m.caixa(x, x, -meia, meia - 1, 0, 1, '#5d6470')
        m.caixa(x, x, -meia, meia - 1, 2, 2, '#8a919c')
    m.caixa(-4, -1, -2, 1, 3, 4, COBRE)
    m.caixa(-3, -2, -2, 1, 5, 5, COBRE_CLARO)
    m.caixa(3, 4, -1, 0, 3, 3, CINZA_ESC)               # canhão
    m.caixa(5, 6, 0, 0, 3, 3, CINZA_ESC)
    return m


def drone():
    m = Modelo()
    m.elipsoide(0, 0, 1.5, 2.2, 2.2, 1.6, COBRE)
    for dx, dy in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
        for t in range(2, 4):
            m[(dx * t if dx > 0 else dx * t - 1, dy * t if dy > 0 else dy * t - 1, 2)] = CINZA_ESC
        cx, cy = dx * 4.5, dy * 4.5
        m.cilindro(cx, cy, 1.6, 2, 2, '#c9cdd4')
    m[(2, 0, 1)] = m[(2, -1, 1)] = '#ff3b2f'
    return m


def sentinela(passo):
    """Soldado-robô da Legião: pernas, tronco blindado, cabeça com visor vermelho e fuzil apontado para a frente (+x)."""
    m = Modelo()
    a = 1 if passo else 0
    m.caixa(-1 + a, -1 + a, -2, -2, 0, 3, CINZA_ESC)          # perna esquerda
    m.caixa(0 - a, 0 - a, 1, 1, 0, 3, CINZA_ESC)              # perna direita
    m.caixa(-1, 0, -2, 1, 4, 4, '#4a4e57')                    # cintura
    m.caixa(-1, 0, -2, 1, 5, 8, COBRE)                        # tronco
    m.caixa(-1, -1, -2, 1, 6, 8, COBRE_ESC)                   # costas (mochila)
    m.caixa(-1, 0, -3, -3, 7, 8, COBRE_CLARO)                 # ombreiras
    m.caixa(-1, 0, 2, 2, 7, 8, COBRE_CLARO)
    m.caixa(-1, 0, -1, 0, 9, 10, '#d8873f')                   # cabeça
    m.caixa(0, 0, -1, 0, 10, 10, '#ff3b2f')                   # visor
    m.caixa(1, 3, 1, 1, 6, 6, CINZA_ESC)                      # fuzil
    m[(1, 2, 6)] = '#2a2d33'
    return m


def torre():
    m = Modelo().caixa(-4, 3, -4, 3, 0, 2, '#6c6e76')
    m.pinta(lambda x, y, z: z == 2 and (x in (-4, 3) or y in (-4, 3)), '#8a8d96')
    m.cilindro(0, 0, 2.6, 3, 4, COBRE)
    m.cilindro(0, 0, 1.6, 5, 5, COBRE_CLARO)
    return m


def lancador():
    m = Modelo()
    for x in (-3, 2):
        for y in (-4, 3):
            m.caixa(x, x + 1, y, y, 0, 0, CINZA_ESC)
    m.caixa(-4, 4, -3, 2, 1, 1, OLIVA)
    m.caixa(2, 4, -3, 2, 2, 2, '#6c7550')
    return m


def antena():
    m = Modelo().caixa(-2, 1, -2, 1, 0, 1, CINZA)
    for z in range(2, 14):
        r = 1 if z < 8 else 0
        for x, y in ((-r - 1, -r - 1), (r, -r - 1), (-r - 1, r), (r, r)) if r else ((0, 0), (-1, -1)):
            m[(x, y, z)] = CINZA_CLARO
        if z % 3 == 0 and r:
            m.caixa(-r - 1, r, -r - 1, r, z, z, CINZA)
    m.elipsoide(1.5, 1.5, 11, .9, 2.2, 2.2, COBRE)
    m.caixa(-1, 0, -1, 0, 14, 14, CINZA_ESC)
    return m


def gerador():
    m = Modelo().caixa(-7, 6, -5, 4, 0, 4, '#8a4d26')
    m.pinta(lambda x, y, z: z == 2 and (x in (-7, 6) or y in (-5, 4)), '#6b3a1f')
    m.pinta(lambda x, y, z: x == 6 and -2 <= y <= 1 and z <= 3, '#3a2414')
    for cx in (-4, 0, 4):
        m.cilindro(cx, 0, 1.4, 5, 7, '#5a5f69')
        m.cilindro(cx, 0, 1.0, 8, 8, '#62f0ff')
    return m


def armazem():
    m = Modelo().caixa(-6, 5, -4, 3, 0, 5, '#7a4a2c')
    m.caixa(-6, 5, -3, 2, 6, 6, '#8d5a36').caixa(-6, 5, -1, 0, 7, 7, '#9c6740')
    m.pinta(lambda x, y, z: x == 5 and -1 <= y <= 0 and z <= 3, '#2a1a10')
    m.pinta(lambda x, y, z: y == 3 and x in (-3, 2) and z == 3, '#ffb13d')
    return m


def casa(cor_teto):
    m = Modelo().caixa(-3, 2, -3, 2, 0, 3, '#efe4cc')
    for i, z in enumerate(range(4, 7)):
        m.caixa(-4 + i, 3 - i, -4 + i, 3 - i, z, z, cor_teto)
    m.pinta(lambda x, y, z: y == 2 and x in (-2, 0) and z == 2, '#5b88a8')
    m.pinta(lambda x, y, z: x == 2 and y in (-1, 0) and z <= 2, '#7a4a2c')
    return m


def farol():
    m = Modelo()
    for z in range(0, 21):
        m.cilindro(0, 0, 3.6 - z * .04, z, z, VERMELHO if (z // 4) % 2 == 0 else '#efe7d6')
    m.cilindro(0, 0, 4.2, 21, 21, CINZA_ESC)
    m.cilindro(0, 0, 2.6, 22, 23, '#cfe8ff')
    m.cilindro(0, 0, 3.0, 24, 24, '#252a33')
    m.cilindro(0, 0, 1.5, 25, 25, '#252a33')
    m.pinta(lambda x, y, z: z < 2 and x + y > 3, '#7c7f88')
    return m


def hangar():
    m = Modelo().caixa(-8, 7, -11, 10, 0, 5, '#cfd6dd')
    m.pinta(lambda x, y, z: z == 4, FAIXA)
    for i, z in enumerate(range(6, 9)):
        m.caixa(-7 + i * 2, 6 - i * 2, -11, 10, z, z, '#b8c0c8')
    m.pinta(lambda x, y, z: x == 7 and -6 <= y <= 5 and z <= 3, '#5b6470')
    m.pinta(lambda x, y, z: y == 10 and x in (-5, -1, 3) and z == 2, VIDRO)
    return m


def galao():
    m = Modelo().caixa(-1, 0, -1, 0, 0, 2, '#ffd23f')
    m[(0, 0, 3)] = '#c0392b'
    m.pinta(lambda x, y, z: z == 1, '#e0b52a')
    return m


def municao():
    m = Modelo().caixa(-2, 1, -1, 0, 0, 1, '#3c8f4a')
    m.pinta(lambda x, y, z: z == 1 and x in (-1, 0), '#e9f5d0')
    return m


def kit():
    m = Modelo().caixa(-2, 1, -2, 1, 0, 1, '#f2f2f2')
    m.pinta(lambda x, y, z: z == 1 and ((x in (-1, 0)) or (y in (-1, 0))), '#d9372b')
    m.pinta(lambda x, y, z: z == 1 and x in (-2, 1) and y in (-2, 1), '#f2f2f2')
    return m


def palmeira(var):
    rnd = random.Random(var)
    m = Modelo()
    altura = 7 + var
    topo = (0, 0)
    for z in range(altura):
        x = round(z * z / (26 + var * 8))
        m[(x, 0, z)] = '#8a6a44' if z % 2 else '#7a5a38'
        topo = (x, 0)
    tx, ty = topo
    for k in range(7):
        a = k / 7 * math.tau + var
        verde = '#2f8a3c' if k % 2 else '#3fa64a'
        for t in range(1, 5):
            z = altura + 1 - (t * t) // 6
            m[(tx + round(math.cos(a) * t), ty + round(math.sin(a) * t), z)] = verde
    m[(tx, ty, altura)] = '#5a3d22'
    m[(tx + 1, ty, altura - 1)] = '#5a3d22'
    return m


def pedra(var):
    m = Modelo().elipsoide(0, 0, 1, 3 + var, 2.4, 2, '#857c88')
    m.pinta(lambda x, y, z: z >= 2, '#9d95a0')
    return m


def chefe(aberto):
    m = Modelo().caixa(-12, 11, -12, 11, 0, 5, COBRE_ESC)
    m.pinta(lambda x, y, z: z == 5 and (x + y) % 6 == 0, '#4e2a16')
    m.pinta(lambda x, y, z: z == 2 and (x in (-12, 11) or y in (-12, 11)) and (x + y) % 3 == 0, '#a0a3aa')
    m.caixa(-8, 7, -8, 7, 6, 11, COBRE)
    m.caixa(-6, 5, -6, 5, 12, 12, COBRE_CLARO)
    # núcleo no peito: face +y (esquerda na tela), centro x=0, z=9
    for x in range(-3, 3):
        for z in range(7, 12):
            if (x + .5) ** 2 + (z - 9) ** 2 <= 6.5:
                if aberto:
                    m[(x, 7, z)] = '#ffffff' if (x + .5) ** 2 + (z - 9) ** 2 <= 2 else '#7dffc9'
                else:
                    m[(x, 7, z)] = '#6e7280' if z == 9 else CINZA_ESC
    # olhos: face +x
    for y in (-4, -3, 2, 3):
        m[(7, y, 10)] = '#ffb13d'
    return m



# ---------------------------------------------------------------- Fase 2: Legião Naval e porto
ACO, ACO_ESC, ACO_CLARO, ALERTA = '#5d7a86', '#36474f', '#8aa4ae', '#f0c22e'


def caranguejo(passo):
    """Estivador-caranguejo: anda de lado no porto e atira com o canhão das costas."""
    m = Modelo()
    for i, y in enumerate((-4, -3, 2, 3)):
        for k, x in enumerate((-2, 0, 2)):
            up = (k + i + passo) % 2
            m.caixa(x, x, y, y, up, 1 + up, ACO_ESC)
    m.elipsoide(0, 0, 3, 3.4, 3.8, 1.7, ACO)
    m.pinta(lambda x, y, z: z >= 4 and (x + y) % 4 == 0, ALERTA)
    for y in (-4, 3):                                   # garras
        m.caixa(3, 4, y, y, 2, 3, ACO_CLARO)
        m[(5, y, 3)] = ACO_CLARO
    m.caixa(2, 2, -1, -1, 4, 5, ACO_ESC); m.caixa(2, 2, 0, 0, 4, 5, ACO_ESC)
    m[(2, -1, 6)] = m[(2, 0, 6)] = '#ff3b2f'            # olhos
    m.caixa(-2, 0, 0, 0, 5, 5, '#2a2d33'); m.caixa(1, 2, 0, 0, 5, 5, '#2a2d33')
    return m


def gaivota(asa):
    """Gaivota-robô: drone com asas que bate e mergulha."""
    m = Modelo()
    m.elipsoide(0, 0, 2, 3, 1.2, 1.1, '#e6e9ee')
    m[(3, 0, 2)] = m[(4, 0, 2)] = ALERTA                # bico
    m[(2, 0, 3)] = m[(2, -1, 3)] = '#ff3b2f'
    for s in (-1, 1):
        for t in range(1, 7):
            z = 2 + (t // 2 if asa else -(t // 3))
            y = s * (t + 1) if s > 0 else s * (t + 1)
            m.caixa(-1, 0, y, y, z, z, '#c9cdd4' if t < 5 else ACO_ESC)
    m.caixa(-4, -3, -1, 0, 2, 2, ACO_ESC)              # cauda
    return m


def aerobarco():
    """Aerobarco-patrulha: saia preta, convés de aço e hélice grande atrás."""
    m = Modelo()
    m.elipsoide(0, 0, 1, 7, 4.2, 1.3, '#23262b')
    m.caixa(-5, 5, -3, 2, 2, 2, ACO)
    m.pinta(lambda x, y, z: z == 2 and y in (-3, 2) and x % 2 == 0, ALERTA)
    m.caixa(-1, 3, -2, 1, 3, 4, ACO_CLARO)
    m.caixa(2, 3, -2, 1, 4, 4, '#8fdcf6')
    m.caixa(4, 5, 0, 0, 3, 3, '#2a2d33')               # metralhadora
    m.caixa(-6, -6, -4, 3, 3, 9, ACO_ESC)              # aro da hélice
    m.caixa(-6, -6, -2, 1, 5, 7, '#9aa3a8')
    m.pinta(lambda x, y, z: x == -6 and -3 <= y <= 2 and 4 <= z <= 8 and (y + z) % 3 != 0, '#9aa3a8')
    return m


def lancha():
    """Lancha-bomba: pequena, rápida, vermelha, com um barril de explosivo."""
    m = Modelo()
    for x in range(-4, 6):
        w = 2 if x < 3 else (1 if x < 5 else 0)
        m.caixa(x, x, -w, w - 1 if w else 0, 0, 1, '#b8302a')
    m.pinta(lambda x, y, z: z == 1 and x < 2, '#2a2d33')
    m.cilindro(-1, 0, 1.3, 2, 3, ALERTA)
    m.pinta(lambda x, y, z: z == 3 and (x + y) % 2 == 0, '#2a2d33')
    return m


def mina():
    m = Modelo().elipsoide(0, 0, 2, 2.4, 2.4, 2.2, '#2a2d33')
    for x, y, z in ((3, 0, 2), (-3, 0, 2), (0, 3, 2), (0, -3, 2), (0, 0, 5)):
        m[(x, y, z)] = '#a3a7ae'
    m[(0, 0, 6)] = '#ff3b2f'
    return m


def boia():
    """Boia-canhão: boia listrada com uma torreta em cima."""
    m = Modelo()
    for z in range(0, 3):
        m.cilindro(0, 0, 3.2 - z * .4, z, z, '#e0702a' if z % 2 == 0 else '#f2efe6')
    m.caixa(-1, 1, -1, 1, 3, 4, ACO_ESC)
    m.caixa(2, 4, 0, 0, 4, 4, '#2a2d33')
    m[(0, 0, 5)] = ALERTA
    return m


def guindaste():
    """Guindaste-canhão do porto: torre amarela treliçada, lança comprida e gancho."""
    m = Modelo()
    m.caixa(-3, 2, -3, 2, 0, 2, ACO_ESC)
    for z in range(3, 18):
        for x, y in ((-1, -1), (0, -1), (-1, 0), (0, 0)):
            if (x + y + z) % 2 == 0 or z % 4 == 0:
                m[(x, y, z)] = ALERTA
    m.caixa(-1, 0, -1, 0, 18, 19, '#c9a024')
    m.caixa(1, 10, -1, -1, 19, 19, ALERTA)
    m.pinta(lambda x, y, z: z == 19 and y == -1 and x > 0 and x % 3 == 0, '#2a2d33')
    m.caixa(-5, -2, -1, 0, 18, 20, ACO)                # contrapeso
    for z in range(13, 19):
        m[(9, -1, z)] = '#2a2d33'
    m.caixa(8, 10, -2, 0, 11, 12, '#b8302a')           # gancho com carga explosiva
    m.caixa(0, 0, 1, 1, 18, 18, '#8fdcf6')             # cabine
    return m


def plataforma():
    """Plataforma de mísseis no mar: quatro pernas, convés e caixas de mísseis."""
    m = Modelo()
    for x, y in ((-4, -4), (3, -4), (-4, 3), (3, 3)):
        m.cilindro(x + .5, y + .5, 1.1, 0, 6, '#7c7f88')
    m.caixa(-6, 5, -6, 5, 7, 8, ACO_ESC)
    m.pinta(lambda x, y, z: z == 8 and (x in (-6, 5) or y in (-6, 5)) and (x + y) % 2 == 0, ALERTA)
    m.caixa(-3, 2, -3, 2, 9, 10, ACO)
    for y in (-2, 0):
        m.caixa(-2, 2, y, y + 1, 11, 11, '#b8302a')
        m[(2, y, 11)] = m[(2, y + 1, 11)] = '#f2f2f2'
    return m


def container(cor):
    m = Modelo().caixa(-6, 5, -2, 1, 0, 4, cor)
    m.pinta(lambda x, y, z: x % 2 == 0 and z < 4, '#' + ''.join(f'{v:02x}' for v in tom(rgb(cor), -.18)))
    m.pinta(lambda x, y, z: x == 5 and z < 4, '#' + ''.join(f'{v:02x}' for v in tom(rgb(cor), -.35)))
    return m


def galpao():
    m = Modelo().caixa(-7, 6, -5, 4, 0, 5, '#7d8b93')
    m.pinta(lambda x, y, z: (x + 100) % 2 == 0 and z < 5, '#6c7a82')
    for i, z in enumerate(range(6, 8)):
        m.caixa(-7, 6, -4 + i * 2, 3 - i * 2, z, z, '#95a3ab')
    m.pinta(lambda x, y, z: x == 6 and -2 <= y <= 1 and z <= 3, '#2a2d33')
    m.pinta(lambda x, y, z: y == 4 and x in (-4, 2) and z == 3, ALERTA)
    return m


def arbusto(var):
    rnd = random.Random(40 + var)
    m = Modelo()
    for _ in range(4 + var):
        m.elipsoide(rnd.uniform(-2, 2), rnd.uniform(-2, 2), rnd.uniform(1, 2.5), rnd.uniform(1.4, 2.2), rnd.uniform(1.4, 2.2), 1.5,
                    rnd.choice(['#5a6e3a', '#4c6034', '#6b7f44']))
    if var:
        m[(0, 0, 5)] = '#c96a8a'
    return m


def basalto(var):
    """Colunas de basalto: pedras escuras em prismas de alturas diferentes."""
    rnd = random.Random(60 + var)
    m = Modelo()
    for cx, cy in ((0, 0), (2, -1), (-2, 1), (1, 2), (-1, -2))[:3 + var * 2]:
        hgt = rnd.randint(2, 6 + var)
        m.cilindro(cx, cy, 1.2, 0, hgt, '#3f3b44')
        m.cilindro(cx, cy, 1.2, hgt, hgt, '#5c5763')
    return m


# ---------------------------------------------------------------- Fase 3: Legião Térmica e usina
FERRO, FERRO_ESC, BRASA, CALOR, AMARELO_Q = '#4a3f3a', '#2a2422', '#c8321e', '#ff7a1a', '#ffd23f'
COBRE3, TESLA = '#c77a3a', '#7fd8ff'


def salamandra(passo):
    """Salamandra de lava: robô comprido e baixo, com costas em brasa; anda até em cima da lava."""
    m = Modelo()
    m.elipsoide(0, 0, 2, 4.2, 1.6, 1.2, FERRO)
    m.elipsoide(4.4, 0, 2.2, 1.6, 1.2, 1, FERRO_ESC)                 # cabeça
    for x in range(-7, -3):
        m.caixa(x, x, -1 if x > -6 else 0, 0, 1, 2 if x > -6 else 1, FERRO)   # cauda
    m.pinta(lambda x, y, z: z >= 3 and x % 2 == 0 and x < 3, CALOR)
    m.pinta(lambda x, y, z: z >= 3 and x % 2 != 0 and x < 3, BRASA)
    for i, (x, y) in enumerate(((2, -2), (2, 2), (-2, -2), (-2, 2))):
        up = (i + passo) % 2
        m.caixa(x, x, y if y < 0 else y - 1, y if y < 0 else y - 1, up, 1 + up, FERRO_ESC)
        m[(x + (1 if up else -1), y if y < 0 else y - 1, 0)] = FERRO_ESC
    m[(6, -1, 3)] = m[(6, 0, 3)] = AMARELO_Q                        # olhos
    m[(6, 0, 2)] = m[(6, -1, 2)] = BRASA
    return m


def tatu(bola):
    """Tatu blindado: rola como uma bola de placas e abre para atirar."""
    m = Modelo()
    if bola:
        m.elipsoide(0, 0, 3, 3.2, 3.2, 3.1, '#6d6a66')
        m.pinta(lambda x, y, z: (x + 100) % 2 == 0, '#55524f')
        m.pinta(lambda x, y, z: z >= 5 and x % 4 == 0, CALOR)
        return m
    m.elipsoide(0, 0, 2, 4, 3, 2.6, '#6d6a66')
    m.pinta(lambda x, y, z: (x + 100) % 2 == 0 and z >= 2, '#55524f')
    m.pinta(lambda x, y, z: z <= 1, FERRO_ESC)
    m.elipsoide(4, 0, 1.6, 1.4, 1.2, 1.1, '#8a8580')                 # cabeça
    m[(5, -1, 2)] = m[(5, 0, 2)] = '#ff3b2f'
    m.caixa(-1, 1, -1, 0, 5, 5, FERRO_ESC)                           # canhão nas costas
    m.caixa(2, 4, -1, 0, 5, 5, '#2a2d33')
    m[(1, -1, 6)] = CALOR
    return m


def mariposa(asa):
    """Mariposa-drone: atraída pela luz do helicóptero; asas largas com olhos laranja."""
    m = Modelo()
    m.elipsoide(0, 0, 2, 2.6, 1, 1, '#5a4e44')
    m[(3, 0, 2)] = m[(3, -1, 2)] = AMARELO_Q
    for s in (-1, 1):
        for t in range(1, 6):
            z = 2 + (1 if asa and t > 2 else 0) + (1 if asa and t > 4 else 0) - (0 if asa else (1 if t > 3 else 0))
            y = s * (t + 1) if s > 0 else -(t + 1)
            for x in range(-2 + (t > 3), 3 - (t > 4)):
                m[(x, y, z)] = '#b9ab98' if (x + t) % 3 else '#9c8e7c'
        m[(0, s * 4 if s > 0 else -4, 2 + (1 if asa else 0))] = CALOR
    return m


def canhao():
    """Canhão de vapor: caldeira com um cano grosso que dispara bolas de vapor fervente."""
    m = Modelo()
    m.caixa(-4, 3, -3, 2, 0, 2, FERRO_ESC)
    m.cilindro(-1.5, -.5, 2.4, 3, 7, '#6d6a66')
    m.pinta(lambda x, y, z: z == 5, COBRE3)
    for x in range(0, 6):
        m.caixa(x, x, -1, 0, 6 + x // 2, 7 + x // 2, '#3a3534')
    m.caixa(6, 6, -1, 0, 9, 10, CALOR)
    m.caixa(-3, -2, 1, 2, 8, 10, '#8a8580')
    return m


def tesla():
    """Torre tesla: bobinas de cobre e uma esfera que solta raios em quem chega perto."""
    m = Modelo()
    m.caixa(-3, 2, -3, 2, 0, 1, FERRO_ESC)
    m.cilindro(-.5, -.5, 1.3, 2, 13, '#5a5f69')
    for z in range(3, 13, 2):
        m.cilindro(-.5, -.5, 2.1, z, z, COBRE3)
    m.elipsoide(-.5, -.5, 16, 2.4, 2.4, 2.2, TESLA)
    m.pinta(lambda x, y, z: z >= 17 and (x + y) % 2 == 0, '#d6f6ff')
    return m


def holofote():
    """Torre de holofote: pernas de treliça e um farol amarelo que varre o chão."""
    m = Modelo()
    for x, y in ((-2, -2), (1, -2), (-2, 1), (1, 1)):
        for z in range(0, 14):
            if z % 3 != 2 or (x < 0 and y < 0):
                m[(x, y, z)] = '#5a5650'
    m.caixa(-2, 1, -2, 1, 14, 14, FERRO_ESC)
    m.caixa(-1, 1, -1, 0, 15, 17, '#6d6a66')
    m.caixa(2, 2, -1, 0, 15, 17, AMARELO_Q)
    m[(0, 0, 18)] = '#ff3b2f'
    return m


def bomba_magma():
    """Bomba de magma: dois pistões gigantes que empurram lava para o vulcão (objetivo)."""
    m = Modelo()
    m.caixa(-6, 5, -5, 4, 0, 2, '#55524f')
    m.pinta(lambda x, y, z: z == 2 and (x in (-6, 5) or y in (-5, 4)) and (x + y) % 2 == 0, ALERTA)
    for cx in (-3, 2):
        m.cilindro(cx, -.5, 2.2, 3, 12, '#6d6a66')
        m.cilindro(cx, -.5, 1.2, 13, 15, '#a3a7ae')
        m.pinta(lambda x, y, z, cx=cx: z in (6, 9) and abs(x + .5 - cx) < 2.4, COBRE3)
    m.caixa(-1, 0, -2, 1, 3, 8, FERRO_ESC)
    m.caixa(-1, 0, -3, -3, 4, 7, CALOR)                              # janela do núcleo em brasa
    m.caixa(-1, 0, -3, -3, 5, 6, AMARELO_Q)
    m.caixa(-5, 4, 2, 3, 3, 4, BRASA)                                # cano de lava
    return m


def tanque():
    """Tanque de resfriamento: cilindro listrado com escada; guarda suprimentos."""
    m = Modelo()
    m.cilindro(0, 0, 3.4, 0, 9, '#c9ccd0')
    m.pinta(lambda x, y, z: z in (3, 6), '#2f7fb8')
    m.cilindro(0, 0, 3.4, 10, 10, '#a3a7ae')
    m.cilindro(0, 0, 1, 11, 11, '#6d6a66')
    for z in range(0, 10):
        m[(3, 1, z)] = '#3a3d44'
    return m


def chamine():
    """Torre de resfriamento da usina: concreto em forma de ampulheta."""
    m = Modelo()
    for z in range(0, 24):
        t = abs(z - 15) / 15
        r = 3.4 + 2.6 * t * t
        m.cilindro(0, 0, r, z, z, '#8d8f93' if z % 6 else '#7a7c80')
    m.cilindro(0, 0, 3.2, 23, 23, '#2a2422')
    m.pinta(lambda x, y, z: z in (4, 5) and x > 0 and abs(y) < 1, BRASA)
    return m


def tronco(var):
    """Árvore queimada pelas cinzas: tronco preto com galhos secos."""
    m = Modelo()
    alt = 8 + var * 3
    m.caixa(0, 0, 0, 0, 0, alt, '#2a2422')
    for z, dx, dy in ((alt - 3, 1, 0), (alt - 1, -1, 0), (alt - 5 + var, 0, 1), (alt, 0, -1)):
        for k in range(1, 3 + var):
            m[(dx * k, dy * k, z + k // 2)] = '#3a3130'
    m[(0, 0, 0)] = m[(1, 0, 0)] = '#1c1716'
    return m


def cristal(var):
    """Cristais geotérmicos: prismas finos que brilham no escuro."""
    rnd = random.Random(80 + var)
    m = Modelo()
    for cx, cy in ((0, 0), (1, -1), (-1, 1), (1, 1))[:2 + var * 2]:
        hgt = rnd.randint(3, 6 + var * 2)
        for z in range(0, hgt + 1):
            m[(cx, cy, z)] = '#5ff0e0' if z < hgt else '#d6fff8'
    m.pinta(lambda x, y, z: z < 2, '#2f8a86')
    return m


def forja(aberto):
    """Forja Viva (chefe da Fase 3): fornalha gigante blindada que vive no lago de lava."""
    m = Modelo()
    m.elipsoide(0, 0, 5, 8, 7, 5, FERRO)
    m.pinta(lambda x, y, z: (x * 3 + y * 5 + z * 7) % 11 == 0, BRASA)
    m.pinta(lambda x, y, z: z <= 1, FERRO_ESC)
    for cy in (-3, 2):                                               # chaminés
        m.cilindro(-3, cy + .5, 1.4, 9, 15, '#3a3534')
        m.cilindro(-3, cy + .5, 1.4, 16, 16, CALOR)
    for s in (-1, 1):                                                # pinças
        y = 7 if s > 0 else -8
        m.caixa(3, 9, y, y + (1 if s > 0 else 1), 3, 5, '#6d6a66')
        m.caixa(9, 11, y - 1, y + 2, 3, 6, FERRO_ESC)
    porta = AMARELO_Q if aberto else '#3a3534'
    m.caixa(7, 8, -2, 1, 3, 8, porta)                                # porta da fornalha
    if aberto:
        m.caixa(7, 8, -1, 0, 4, 7, '#fff4c0')
    else:
        m.pinta(lambda x, y, z: x == 8 and -2 <= y <= 1 and z in (4, 6), '#6d6a66')
    m[(7, -3, 9)] = m[(7, 2, 9)] = '#ff3b2f'                         # olhos
    return m


def nucleo_ardente():
    """Núcleo Ardente: o coração da Forja, que voa depois que a carcaça quebra."""
    m = Modelo()
    m.elipsoide(0, 0, 4, 3.6, 3.6, 3.6, CALOR)
    m.pinta(lambda x, y, z: (x * x + y * y + (z - 4) ** 2) < 5, AMARELO_Q)
    m.pinta(lambda x, y, z: z in (4,) , FERRO_ESC)
    m.pinta(lambda x, y, z: x == 0 and z in (3, 5), FERRO_ESC)
    return m

# ---------------------------------------------------------------- Fase 4: Guarda do Núcleo (fortaleza de metal)
BRANCO4, PRATA4, GRAFITE4, CIANO4, MAGENTA4 = '#d6dde3', '#9aa3ad', '#2c3038', '#3ff0ff', '#ff3fa8'


def aranha(passo):
    """Aranha-robô: corpo prateado com olho magenta e oito pernas finas."""
    m = Modelo()
    m.elipsoide(0, 0, 3, 2.6, 2.4, 1.4, PRATA4)
    m.pinta(lambda x, y, z: z >= 4, BRANCO4)
    m[(2, 0, 3)] = m[(2, -1, 3)] = MAGENTA4
    for s in (-1, 1):
        for k, x in enumerate((-2, -1, 0, 1)):
            up = (k + passo + (s > 0)) % 2
            y0 = 2 if s > 0 else -3
            m[(x, y0 + s, 3)] = GRAFITE4
            m[(x, y0 + 2 * s, 2 + up)] = GRAFITE4
            m[(x, y0 + 3 * s, up)] = GRAFITE4
    return m


def vigia():
    """Olho-vigia: esfera branca que flutua e mira um laser."""
    m = Modelo().elipsoide(0, 0, 2, 2.4, 2.4, 2.4, BRANCO4)
    m.pinta(lambda x, y, z: z == 2, PRATA4)
    m.caixa(2, 2, -1, 0, 2, 3, CIANO4)
    m[(3, -1, 2)] = m[(3, 0, 3)] = GRAFITE4
    for y in (-3, 2):
        m.caixa(-1, 0, y, y, 2, 2, GRAFITE4)
    return m


def emissor():
    """Emissor de laser: mastro alto com um anel ciano que gira o raio."""
    m = Modelo()
    m.caixa(-2, 1, -2, 1, 0, 1, GRAFITE4)
    m.cilindro(-.5, -.5, 1.1, 2, 12, PRATA4)
    m.pinta(lambda x, y, z: z in (5, 9), GRAFITE4)
    m.cilindro(-.5, -.5, 2.2, 13, 13, CIANO4)
    m.cilindro(-.5, -.5, 1.1, 14, 15, MAGENTA4)
    return m


def hovertanque():
    """Tanque flutuante: casco branco, torre com canhão de plasma e luz ciano embaixo."""
    m = Modelo()
    m.elipsoide(0, 0, 2, 6, 4, 1.6, BRANCO4)
    m.pinta(lambda x, y, z: z <= 1, GRAFITE4)
    m.pinta(lambda x, y, z: z == 1 and (abs(y) >= 3 or abs(x) >= 5), CIANO4)
    m.caixa(-2, 1, -2, 1, 4, 5, PRATA4)
    m.caixa(2, 6, -1, 0, 5, 5, GRAFITE4)
    m[(6, -1, 5)] = m[(6, 0, 5)] = MAGENTA4
    return m


def nanodrone():
    m = Modelo().elipsoide(0, 0, 1, 1.3, 1.3, 1, MAGENTA4)
    m[(1, 0, 1)] = CIANO4
    m[(0, 1, 2)] = m[(0, -2, 2)] = GRAFITE4
    return m


def portal():
    """Portal-fábrica: um arco que monta aranhas novas."""
    m = Modelo()
    m.caixa(-3, 2, -5, 4, 0, 1, GRAFITE4)
    for y in (-5, 4):
        m.caixa(-1, 0, y, y, 2, 12, PRATA4)
    m.caixa(-1, 0, -5, 4, 13, 13, PRATA4)
    m.pinta(lambda x, y, z: z == 13 and y % 2 == 0, MAGENTA4)
    for y in range(-4, 4):
        for z in range(2, 13):
            if (y + z) % 3:
                m[(0, y, z)] = CIANO4
    return m


def pilone():
    """Pilone de escudo: obelisco escuro com faixas ciano e um cristal no topo."""
    m = Modelo()
    for z in range(0, 18):
        r = 2.4 - z * .08
        m.cilindro(-.5, -.5, r, z, z, GRAFITE4 if z % 4 else CIANO4)
    m.elipsoide(-.5, -.5, 20, 1.4, 1.4, 2.2, CIANO4)
    m.pinta(lambda x, y, z: z >= 21, '#c8ffff')
    return m


def jaula(aberta):
    """Jaula onde a equipe da base está presa."""
    m = Modelo()
    m.caixa(-3, 2, -3, 2, 0, 0, GRAFITE4)
    for x in (-3, -1, 1, 2):
        for y in (-3, 2):
            if aberta and (x + y) % 3 == 0:
                continue
            m.caixa(x, x, y, y, 1, 3 if aberta else 7, PRATA4)
    for y in (-1, 1):
        for x in (-3, 2):
            if not aberta:
                m.caixa(x, x, y, y, 1, 7, PRATA4)
    if not aberta:
        m.caixa(-3, 2, -3, 2, 8, 8, GRAFITE4)
        m[(0, 0, 9)] = MAGENTA4
    return m


def servidor(desligado):
    """Servidor da Guarda: armário com luzes; desligado pelo EMP."""
    m = Modelo().caixa(-2, 1, -2, 1, 0, 11, GRAFITE4)
    led = '#4a4f58' if desligado else CIANO4
    m.pinta(lambda x, y, z: x == 1 and z % 2 == 1 and z < 11 and y != -2, led)
    m.pinta(lambda x, y, z: y == 1 and z % 3 == 0 and z < 11 and x != -2, '#4a4f58' if desligado else MAGENTA4)
    m.caixa(-2, 1, -2, 1, 12, 12, PRATA4)
    return m


def mente(aberto):
    """O Núcleo (chefe final): esfera gigante sobre um pedestal, com um olho que abre."""
    m = Modelo()
    m.cilindro(0, 0, 5, 0, 2, GRAFITE4)
    m.cilindro(0, 0, 3.5, 3, 4, PRATA4)
    m.elipsoide(0, 0, 11, 6.5, 6.5, 6.5, BRANCO4)
    m.pinta(lambda x, y, z: z == 11 or (x + y) % 7 == 0, PRATA4)
    if aberto:
        m.elipsoide(5.2, 0, 11, 1.6, 3.4, 3.4, MAGENTA4)
        m.elipsoide(6, 0, 11, 1, 1.8, 1.8, CIANO4)
        m.caixa(7, 7, -1, 0, 10, 11, '#ffffff')
    else:
        m.caixa(5, 6, -3, 2, 11, 11, GRAFITE4)
    return m


def orbe():
    m = Modelo().elipsoide(0, 0, 2, 2, 2, 2, MAGENTA4)
    m.pinta(lambda x, y, z: z == 2, BRANCO4)
    m[(1, 0, 3)] = CIANO4
    return m


def painel(var):
    """Painel solar inclinado."""
    m = Modelo()
    for x in range(-3, 3):
        for y in range(-2, 2):
            z = 2 + (x + 3) // 2
            m[(x, y, z)] = '#1f3a6a' if (x + y) % 2 else '#28508a'
    m.caixa(-1, 0, -1, 0, 0, 2, PRATA4)
    if var:
        m.pinta(lambda x, y, z: z >= 4 and y == -2, CIANO4)
    return m


def cubo(var):
    """Pilha de módulos de metal."""
    m = Modelo().caixa(-2, 1, -2, 1, 0, 3, PRATA4)
    m.pinta(lambda x, y, z: z == 2, CIANO4 if var else MAGENTA4)
    if var:
        m.caixa(-1, 1, -1, 1, 4, 6, '#7d8590')
    return m


def poste():
    m = Modelo().caixa(0, 0, 0, 0, 0, 9, PRATA4)
    m.caixa(0, 1, 0, 0, 10, 10, GRAFITE4)
    m[(1, 0, 9)] = CIANO4
    return m


def emp():
    """Carga EMP: caixa listrada com luz azul (item para o guincho)."""
    m = Modelo().caixa(-1, 1, -1, 1, 0, 2, '#f0c22e')
    m.pinta(lambda x, y, z: (x + z) % 2 == 0, '#2a2d33')
    m[(0, 0, 3)] = CIANO4
    return m

# ---------------------------------------------------------------- Fase 5: Legião das Dunas (deserto)
BRONZE5, AREIA5, FERRUGEM5, VERDE5, PRETO5 = '#c08a3e', '#e2c07a', '#9a4a2a', '#b8f04a', '#2b2520'


def escorpiao(passo):
    """Escorpião-robô: corpo de bronze, garras na frente e ferrão verde levantado."""
    m = Modelo()
    m.elipsoide(0, 0, 2, 2.6, 1.8, 1.2, BRONZE5)
    m.pinta(lambda x, y, z: z >= 3, '#d9a65a')
    for s in (-1, 1):
        m.caixa(3, 4, 2 * s - (s < 0), 2 * s - (s < 0), 1, 2, FERRUGEM5)
        m[(5, 2 * s - (s < 0) + (0 if s > 0 else 0), 2)] = PRETO5
        for k, x in enumerate((-1, 0, 1)):
            up = (k + passo) % 2
            yy = 2 if s > 0 else -3
            m[(x, yy, 1 + up)] = PRETO5
            m[(x, yy + s, up)] = PRETO5
    for k in range(5):
        m[(-3 - min(k, 2), 0, 3 + k)] = BRONZE5
    m[(-4, 0, 8)] = m[(-3, 0, 8)] = VERDE5
    return m


def verme_cab():
    """Cabeça do verme de areia: boca redonda com dentes de metal."""
    m = Modelo().elipsoide(0, 0, 2, 2.2, 2.2, 2.2, FERRUGEM5)
    m.pinta(lambda x, y, z: z >= 3, '#b5653a')
    m.caixa(2, 2, -1, 0, 1, 3, PRETO5)
    m[(2, -2, 2)] = m[(2, 1, 2)] = '#e8e0d0'
    m[(2, -1, 4)] = m[(2, 0, 4)] = VERDE5
    return m


def verme_seg():
    m = Modelo().elipsoide(0, 0, 2, 1.8, 1.8, 1.8, '#8a4426')
    m.pinta(lambda x, y, z: z == 2, BRONZE5)
    return m


def abutre(asa):
    """Abutre-drone: corpo escuro e asas de placas."""
    m = Modelo().elipsoide(0, 0, 1, 1.6, 1, 1, '#4a3a30')
    m[(2, 0, 1)] = m[(2, -1, 1)] = '#e0c060'
    m[(2, 0, 2)] = '#ff3b2f'
    for s in (-1, 1):
        for k in range(1, 5):
            y = k * s - (s < 0)
            m[(0, y, 1 + (asa if k > 1 else 0))] = '#6a5040' if k < 4 else BRONZE5
            m[(-1, y, 1 + (asa if k > 1 else 0))] = '#5a4434'
    return m


def espelho():
    """Torre-espelho solar: mastro e um disco espelhado que concentra o sol."""
    m = Modelo()
    m.caixa(-2, 1, -2, 1, 0, 1, '#6a5a4a')
    m.cilindro(-.5, -.5, 1, 2, 12, '#a89070')
    for y in range(-4, 4):
        for z in range(12, 20):
            if (y + .5) ** 2 + (z - 15.5) ** 2 < 15:
                m[(1, y, z)] = '#e8f4ff' if (y + z) % 3 else '#a8d8ff'
                m[(0, y, z)] = '#7a6a5a'
    m[(2, -1, 16)] = m[(2, 0, 15)] = '#ffffff'
    return m


def carreta():
    """Carreta-robô da caravana: caçamba cheia de peças roubadas."""
    m = Modelo()
    m.caixa(-5, 4, -2, 1, 1, 3, '#7a5a3a')
    m.caixa(2, 4, -2, 1, 4, 6, BRONZE5)
    m[(5, -1, 5)] = m[(5, 0, 5)] = '#ffe080'
    m.caixa(-5, 1, -2, 1, 4, 4, '#5a4030')
    for x, y in ((-4, -2), (-3, 0), (-1, -1), (0, 0), (-2, -2)):
        m[(x, y, 5)] = ['#9aa3ad', '#c9452f', '#3c8ad8'][(x - y) % 3]
    for x in (-4, -1, 2):
        for y in (-3, 2):
            m.caixa(x, x + 1, y, y, 0, 1, PRETO5)
    return m


def tenda(var):
    """Tenda dos exploradores."""
    m = Modelo()
    cor, cor2 = ('#d9c7a0', '#b09870') if var else ('#c9553a', '#a03f2a')
    for z in range(0, 7):
        w = 3 - z * .45
        for x in range(-4, 4):
            for y in range(-4, 4):
                if abs(y + .5) <= w:
                    m[(x, y, z)] = cor if y >= 0 else cor2
    m.caixa(4, 4, -1, 0, 0, 3, PRETO5)
    return m


def cacto(var):
    m = Modelo()
    alto = 9 if var else 6
    m.caixa(0, 0, 0, 0, 0, alto, '#4f8a3a')
    m.caixa(-1, -1, 0, 0, 0, alto - 1, '#3f7a30')
    if var:
        m.caixa(1, 2, 0, 0, 4, 4, '#4f8a3a'); m.caixa(2, 2, 0, 0, 5, 7, '#4f8a3a')
        m.caixa(-3, -2, 0, 0, 3, 3, '#3f7a30'); m.caixa(-3, -3, 0, 0, 4, 6, '#3f7a30')
    else:
        m.caixa(1, 2, 0, 0, 3, 3, '#4f8a3a'); m.caixa(2, 2, 0, 0, 4, 5, '#4f8a3a')
        m[(0, 0, alto + 1)] = '#ff6fa0'
    return m


def mesa(var):
    """Pedra vermelha em camadas."""
    m = Modelo()
    for z in range(0, 6 if var else 4):
        r = 2.4 - z * .25
        m.cilindro(-.5, -.5, r, z, z, '#b0603a' if z % 2 else '#c87048')
    return m


def cranio():
    m = Modelo().elipsoide(0, 0, 1, 1.6, 1.2, 1, '#e8e0cc')
    m[(1, -1, 1)] = m[(1, 0, 1)] = PRETO5
    for y in (-2, 1):
        m[(-1, y, 2)] = m[(-2, y, 3)] = '#d8d0bc'
    return m


def poco():
    """Poço do oásis com telhadinho."""
    m = Modelo()
    m.cilindro(-.5, -.5, 2.2, 0, 3, '#a89070')
    m.cilindro(-.5, -.5, 1.3, 3, 3, '#3a6a8a')
    for x in (-2, 1):
        m.caixa(x, x, -1, -1, 4, 8, '#6a4a30')
    m.caixa(-3, 2, -2, 1, 9, 9, '#c9553a')
    return m


def moinho():
    """Moinho de vento de metal (decoração fixa)."""
    m = Modelo()
    for z in range(0, 22):
        r = 2 - z * .07
        for x in (-r, r):
            for y in (-r, r):
                m[(round(x), round(y), z)] = '#8a7a6a'
    m.caixa(-1, 0, -1, 0, 22, 23, '#6a5a4a')
    for k in range(-5, 6):
        m[(1, k, 23)] = '#d8d0c0'
        m[(1, 0, 23 + k)] = '#d8d0c0'
    return m


def vermerei(boca):
    """Verme-Rei (chefe): cabeça enorme com placas e uma boca que abre."""
    m = Modelo().elipsoide(0, 0, 5, 5, 5, 5, FERRUGEM5)
    m.pinta(lambda x, y, z: (x + z) % 4 == 0, '#b5653a')
    m.pinta(lambda x, y, z: z >= 8, BRONZE5)
    if boca:
        m.elipsoide(4.5, 0, 5, 1.2, 3.2, 3.2, '#1a0e08')
        for a in range(8):
            import math
            y = round(3.4 * math.cos(a * math.pi / 4)); z = 5 + round(3.4 * math.sin(a * math.pi / 4))
            m[(5, y, z)] = '#f0e8d8'
        m[(4, 0, 5)] = VERDE5
    else:
        m.caixa(5, 5, -1, 0, 4, 6, PRETO5)
    m[(3, -3, 8)] = m[(3, 2, 8)] = VERDE5
    return m


def reiseg():
    m = Modelo().elipsoide(0, 0, 3, 3.4, 3.4, 3.4, '#8a4426')
    m.pinta(lambda x, y, z: z == 3 or z == 4, BRONZE5)
    m.pinta(lambda x, y, z: z >= 6 and (x + y) % 3 == 0, '#d9a65a')
    return m


# ---------------------------------------------------------------- Fase 6: Legião Glacial (geleira polar)
GELO6, NEVE6, GRAF6, CIANO6, LARANJA6 = '#9fd4f2', '#eef5fb', '#2c3440', '#7ff2ff', '#ff8a2a'


def pinguim(passo):
    """Pinguim-robô: corpo grafite, barriga branca, olho ciano e pés laranja."""
    m = Modelo().elipsoide(0, 0, 3, 1.8, 1.8, 3, GRAF6)
    m.pinta(lambda x, y, z: x >= 1 and z <= 4, NEVE6)
    m[(2, 0, 5)] = m[(2, -1, 5)] = CIANO6
    m[(2, 0, 4)] = m[(3, 0, 4)] = '#f0b040'
    for s in (-1, 1):
        y = 2 if s > 0 else -3
        m[(0, y, 2 + passo)] = m[(-1, y, 2 + passo)] = GRAF6
        m[(1 if passo else 0, s if s > 0 else -1, 0)] = '#f0b040'
    return m


def morsa():
    """Morsa-tanque: corpo de aço gordo, presas brancas e um canhão de gelo nas costas."""
    m = Modelo().elipsoide(0, 0, 2, 4, 2.6, 2.4, '#6a7480')
    m.pinta(lambda x, y, z: z >= 3, '#7f8a96')
    m.elipsoide(4, 0, 3, 1.6, 1.8, 1.6, '#7f8a96')
    for y in (-1, 1):
        yy = y if y > 0 else -1
        m[(5, yy, 1)] = m[(5, yy, 0)] = '#f4f4ee'
    m[(5, -1, 4)] = m[(5, 0, 4)] = CIANO6
    m.caixa(-2, 0, -1, 0, 5, 6, GRAF6)
    m.caixa(1, 3, -1, 0, 6, 6, GELO6)
    return m


def coruja(asa):
    """Coruja-drone das neves."""
    m = Modelo().elipsoide(0, 0, 1, 1.5, 1.2, 1.4, '#e6eef4')
    m[(1, 0, 2)] = m[(1, -1, 2)] = '#ffd23f'
    m[(1, 0, 1)] = GRAF6
    for s in (-1, 1):
        for k in range(1, 5):
            y = k * s - (s < 0)
            m[(0, y, 1 + (asa if k > 1 else 0))] = '#d0dce6' if k < 4 else '#8aa0b4'
            m[(-1, y, 1 + (asa if k > 1 else 0))] = '#b8c8d6'
    return m


def criocanhao():
    """Criocanhão: torre que atira bolas de gelo."""
    m = Modelo()
    m.caixa(-3, 2, -3, 2, 0, 2, '#4a5868')
    m.cilindro(-.5, -.5, 2.4, 3, 6, '#5f6f80')
    m.pinta(lambda x, y, z: z == 6, '#7f90a0')
    for k in range(6):
        m.caixa(1 + k, 2 + k, -1, 0, 6 + k, 7 + k, GRAF6)
    m.caixa(7, 7, -1, 0, 12, 12, CIANO6)
    for x, y in ((-2, -2), (1, -2), (-2, 1), (1, 1)):
        m[(x, y, 7)] = GELO6
    return m


def bloco(vazio):
    """Bloco de gelo com um patrulheiro preso dentro."""
    m = Modelo()
    for x in range(-3, 3):
        for y in range(-3, 3):
            for z in range(0, 7):
                borda = x in (-3, 2) or y in (-3, 2) or z in (0, 6)
                frente = (x == 2 or y == 2) and 0 < z < 6 and -3 < x < 2 + (y != 2) and -3 < y < 2 + (x != 2)
                if borda and not (frente and (x + y + z) % 2):
                    m[(x, y, z)] = '#cfeaff' if (x + y + z) % 3 else '#a6d4f2'
    if not vazio:
        m.caixa(-1, 1, -1, 0, 1, 2, LARANJA6)
        m.caixa(0, 0, -1, 0, 3, 4, '#3a4a5a')
    return m


def motoneve():
    """Motoneve laranja dos patrulheiros (aliados)."""
    m = Modelo()
    m.caixa(-3, 3, -2, 1, 0, 0, '#3a3f48')
    m.caixa(-2, 2, -1, 0, 1, 2, LARANJA6)
    m.caixa(3, 4, -2, 1, 0, 1, '#d8dde2')
    m.caixa(-1, 0, -1, 0, 3, 4, '#2f5fa8')
    m[(1, -1, 3)] = m[(1, 0, 3)] = '#ffd23f'
    m[(-1, -1, 5)] = m[(-1, 0, 5)] = LARANJA6
    m[(0, 0, 5)] = '#f0c8a0'
    return m


def urso(boca):
    """Urso-Glacial (chefe): urso polar de aço com placas de gelo e boca que abre."""
    m = Modelo().elipsoide(0, 0, 6, 6.5, 4, 4.5, '#d8e2ea')
    m.pinta(lambda x, y, z: (x + z) % 5 == 0, '#b8c8d6')
    m.pinta(lambda x, y, z: z >= 9, '#eef4f8')
    for x in (-4, 3):
        for y in (-3, 2):
            m.caixa(x, x + 1, y, y + 1, 0, 3, '#9aa8b6')
    m.elipsoide(7, 0, 8, 2.8, 2.6, 2.6, '#e2eaf0')
    m[(6, -3, 10)] = m[(6, 2, 10)] = '#c8d4de'
    m[(9, -1, 9)] = m[(9, 0, 9)] = CIANO6
    m[(10, 0, 8)] = m[(10, -1, 8)] = GRAF6
    if boca:
        m.caixa(9, 10, -1, 0, 6, 7, '#18222c')
        m[(10, -1, 7)] = m[(10, 0, 7)] = '#ffffff'
    for k in range(4):
        m[(-2 + k * 2, 0, 11)] = GELO6
    return m


def pinheiro(var):
    m = Modelo()
    m.caixa(0, 0, 0, 0, 0, 2, '#5a4030')
    alto = 10 if var else 8
    for z in range(2, alto):
        r = (alto - z) * .45 + .4
        for x in range(-3, 4):
            for y in range(-3, 4):
                if (x) ** 2 + (y) ** 2 <= r * r:
                    m[(x, y, z)] = '#f2f8ff' if z % 2 == 0 and x + y >= 0 else '#2f5a44'
    m[(0, 0, alto)] = '#f2f8ff'
    return m


def iglu():
    m = Modelo()
    for x in range(-4, 5):
        for y in range(-4, 5):
            for z in range(0, 5):
                if x * x + y * y + (z * 1.1) ** 2 <= 17 and x * x + y * y + (z * 1.1) ** 2 >= 9:
                    m[(x, y, z)] = '#f2f8ff' if (z + (x if z % 2 else y)) % 3 else '#c8dcec'
    m.caixa(4, 5, -1, 0, 0, 2, '#d8e6f2')
    m.caixa(5, 5, -1, 0, 0, 1, '#2a3440')
    return m


def estacao():
    """Estação Aurora: prédio de pesquisa laranja sobre pernas, com antena."""
    m = Modelo()
    for x in (-5, 4):
        for y in (-3, 2):
            m.caixa(x, x, y, y, 0, 2, '#4a5260')
    m.caixa(-5, 4, -3, 2, 3, 8, '#e06a2a')
    m.pinta(lambda x, y, z: z == 8, '#eef4f8')
    m.caixa(-4, 3, -3, 2, 5, 5, '#c85a22')
    for x in (-3, 0, 3):
        m[(x, 2, 6)] = m[(x, -3, 6)] = '#8fe0ff'
    m.caixa(-4, -4, 0, 0, 9, 15, '#9aa3ad')
    m[(-4, 0, 16)] = '#ff3b2f'
    m.elipsoide(2, 0, 10, 1.6, 1.6, 1, '#d8dde2')
    return m


def aquecedor():
    """Mastro aquecedor: lâmpada laranja que derrete o gelo do rotor."""
    m = Modelo()
    m.caixa(-1, 0, -1, 0, 0, 0, '#4a5260')
    m.caixa(0, 0, 0, 0, 1, 9, '#7a8490')
    m.caixa(-1, 1, -1, 1, 10, 11, '#ff8a2a')
    m[(0, 0, 12)] = '#ffd27a'
    return m


def iceberg(var):
    m = Modelo()
    alto = 7 if var else 5
    for x in range(-5, 5):
        for y in range(-4, 4):
            for z in range(0, alto):
                r = 4.6 - z * .55 + ((x * 7 + y * 3 + var) % 3) * .3
                if x * x * .7 + y * y <= r * r:
                    m[(x, y, z)] = '#f4faff' if z >= alto - 2 else ('#cfeaff' if (x + z) % 2 else '#b0dcf4')
    return m


# ---------------------------------------------------------------- Fase 7: Legião do Pântano
MUSGO7, LODO7, ROXO7, AMAR7, MAD7 = '#4f6a3a', '#3a3f2a', '#b05aff', '#ffd23f', '#7a5a3a'


def jacare():
    """Jacaré-robô: corpo comprido e baixo, placas nas costas e olhos amarelos."""
    m = Modelo()
    m.caixa(-6, 4, -1, 1, 0, 1, '#3f5a34')
    m.caixa(-8, -7, 0, 0, 0, 1, '#3f5a34')
    m.caixa(5, 8, -1, 1, 0, 0, '#4a6a3c')
    m.caixa(5, 6, -1, 1, 1, 1, '#4a6a3c')
    for x in range(-6, 5, 2):
        m[(x, 0, 2)] = '#2c3e26'
    m[(5, -1, 2)] = m[(5, 1, 2)] = AMAR7
    for x in (8, 7):
        m[(x, -1, 1)] = m[(x, 1, 1)] = '#e8e8d8'
    for x, y in ((-4, -2), (-4, 2), (2, -2), (2, 2)):
        m[(x, y, 0)] = '#2c3e26'
    return m


def sapo(pulo):
    """Sapo-robô: corpo atarracado, olhos vermelhos grandes e pernas de mola."""
    m = Modelo().elipsoide(0, 0, 2 + pulo, 2.2, 2, 1.6, '#5f8a3a')
    m.pinta(lambda x, y, z: x >= 1 and z <= 1 + pulo, '#c8d890')
    for y in (-2, 1):
        m[(1, y, 4 + pulo)] = '#ff3b2f'
        m[(1, y, 3 + pulo)] = '#2a2a2a'
    for y in (-3, 2):
        if pulo:
            m.caixa(-3, -2, y, y, 0, 1, '#4a6a2c')
        else:
            m.caixa(-2, 0, y, y, 0, 0, '#4a6a2c')
    return m


def mosquito(asa):
    m = Modelo().elipsoide(0, 0, 1, 1.4, .8, .8, '#3a3438')
    m[(2, 0, 1)] = m[(3, 0, 1)] = m[(4, 0, 0)] = '#c8c0b0'
    m[(1, 0, 2)] = '#ff3b2f'
    for s in (-1, 1):
        for k in (1, 2):
            m[(-1 + asa, k * s - (s < 0), 2)] = '#b8e0ff'
    return m


def draga():
    """Draga de lama: barcaça com braço de guindaste e um cano que cospe lodo."""
    m = Modelo()
    m.caixa(-5, 5, -3, 2, 0, 2, '#5a4a3a')
    m.pinta(lambda x, y, z: z == 2, '#6a5a48')
    m.caixa(-4, -1, -2, 1, 3, 6, '#8a7040')
    m.caixa(-3, -2, -1, 0, 7, 7, MAD7)
    m[(-3, -1, 6)] = m[(-3, 0, 6)] = AMAR7
    for k in range(6):
        m[(0 + k, 0, 4 + k)] = '#4a4f58'
        m[(0 + k, -1, 4 + k)] = '#4a4f58'
    m.caixa(6, 6, -1, 0, 6, 9, '#3a3438')
    m.caixa(3, 4, 1, 2, 3, 3, '#5a6a3a')
    return m


def interferidor():
    """Torre de interferência: bloqueia o rádio da Base com luzes roxas."""
    m = Modelo()
    m.caixa(-2, 1, -2, 1, 0, 1, '#3a3d46')
    m.caixa(-1, 0, -1, 0, 2, 13, '#5a5d66')
    for z in (5, 9, 13):
        m.caixa(-2, 1, -2, 1, z, z, '#4a4d56')
    m.elipsoide(1, -.5, 15, 1.2, 2.4, 2.4, '#c8ccd2')
    m[(2, -1, 15)] = m[(2, 0, 15)] = ROXO7
    m[(-1, -1, 14)] = ROXO7
    return m


def garca(bico):
    """Garça-Trovão (chefe): garça de ferro com pernas compridas, pescoço em S e bico de lança."""
    m = Modelo()
    for y in (-2, 1):
        m.caixa(-1, 0, y, y, 0, 9, '#5a5d66')
        m.caixa(-1, 1, y, y, 0, 0, '#3a3d46')
    m.elipsoide(-1, -.5, 13, 5, 3, 3, '#d8dde2')
    m.pinta(lambda x, y, z: z >= 15, '#eef2f4')
    m.pinta(lambda x, y, z: x <= -4, '#8a90a0')
    for k in range(6):
        m.caixa(3 + (k > 2), 4 + (k > 2), -1, 0, 15 + k, 15 + k, '#d8dde2')
    m.elipsoide(5, -.5, 22, 1.8, 1.4, 1.4, '#eef2f4')
    m[(6, -1, 23)] = m[(6, 0, 23)] = '#3fd8ff'
    if bico:
        for k in range(5):
            m[(7 + k, -1, 23 + (k > 2))] = AMAR7
            m[(7 + k, 0, 21 - (k > 2))] = AMAR7
    else:
        for k in range(6):
            m[(7 + k, -1, 22)] = m[(7 + k, 0, 22)] = AMAR7
    for k in range(3):
        m[(-2 + k, -.5 if False else 0, 17)] = '#3fd8ff'
    return m


def mangue(var):
    """Árvore de mangue com raízes em arco."""
    m = Modelo()
    for a in range(4):
        dx, dy = ((2, 0), (-2, 0), (0, 2), (0, -2))[a]
        m[(dx, dy, 0)] = m[(dx // 2, dy // 2, 1)] = '#5a4030'
    m.caixa(0, 0, 0, 0, 1, 5 + var, '#5a4030')
    m.elipsoide(0, 0, 7 + var, 3.2 + var * .6, 3.2 + var * .6, 2, '#2f5a30')
    m.pinta(lambda x, y, z: z >= 8 + var and (x + y) % 2 == 0, '#3f7a3a')
    return m


def palafita():
    """Casa de palafita: madeira sobre estacas, telhado de palha."""
    m = Modelo()
    for x in (-4, 3):
        for y in (-3, 2):
            m.caixa(x, x, y, y, 0, 3, '#5a4030')
    m.caixa(-4, 3, -3, 2, 4, 4, MAD7)
    m.caixa(-3, 2, -2, 1, 5, 8, '#9a7448')
    m[(2, 0, 6)] = m[(2, -1, 6)] = '#2a1c10'
    for z in range(9, 13):
        w = 13 - z
        m.caixa(-4, 3, -w, w - 1, z, z, '#c8a860')
    m.caixa(4, 6, -1, 0, 4, 4, MAD7)
    return m


def pararraio():
    """Para-raios: mastro alto com ponta de cobre."""
    m = Modelo()
    m.caixa(-1, 0, -1, 0, 0, 0, '#4a4f58')
    m.caixa(0, 0, 0, 0, 1, 16, '#9aa3ad')
    m[(0, 0, 17)] = m[(0, 0, 18)] = '#d8843a'
    m[(1, 0, 12)] = m[(-1, 0, 12)] = '#9aa3ad'
    return m


# ---------------------------------------------------------------- Fase 8: Cidadela das Nuvens
OURO8, METAL8, ESC8, VERM8 = '#e0b040', '#8a8fa0', '#3a3d4a', '#ff3b2f'


def dirigivel():
    """Dirigível Esperança: balão comprido listrado, cabine embaixo e lemes atrás."""
    m = Modelo().elipsoide(0, 0, 14, 15, 5, 5, '#efe6d2')
    m.pinta(lambda x, y, z: (x + 15) // 5 % 2 == 1 and z >= 11, '#c8503a')
    m.pinta(lambda x, y, z: x >= 12, '#d8cdb4')
    for z in range(15, 23):
        m[(-14, 0, z - 4)] = '#c8503a'
    m.caixa(-15, -12, 0, 0, 16, 19, '#c8503a')
    m.caixa(-15, -12, -5, 5, 14, 14, '#c8503a')
    m.caixa(-5, 4, -2, 1, 5, 7, '#7a5a3a')
    m.caixa(-4, 3, -2, 1, 6, 6, '#8fdcf6')
    m.pinta(lambda x, y, z: z == 6 and x % 2 == 0 and -5 <= x <= 4 and y in (-2, 1), '#8fdcf6')
    for y in (-3, 2):
        m.caixa(-6, -6, y, y, 5, 6, '#4a4f58')
        m[(-7, y, 6)] = m[(-7, y, 5)] = '#c9cdd4'
    m[(5, 0, 6)] = '#ffd23f'
    return m


def ilhota():
    """Ilhota que cai: pedra flutuante com grama, heliponto e uma barraca."""
    m = Modelo()
    for z in range(-16, 1):
        r = 7.5 * (1 - (-z / 17) ** 1.4) + .5
        m.cilindro(0, 0, r, z, z, '#7a6a5a' if z > -6 else '#5a4e46')
    m.cilindro(0, 0, 7.5, 0, 0, '#6aa05a')
    m.cilindro(0, 0, 7, 1, 1, '#7ab86a')
    m.cilindro(1, 1, 3.2, 2, 2, '#4a4f58')
    for k in (-1, 0, 1):
        m[(1 + k, 0, 2)] = m[(0, 0 + k, 2)] = m[(2, 0 + k, 2)] = '#ffd23f'
    m.caixa(-6, -4, -5, -3, 2, 4, '#e0702a')
    m.caixa(-6, -4, -4, -4, 5, 5, '#e0702a')
    m.caixa(4, 5, -6, -5, 2, 3, '#9a7448')
    m[(-1, -6, 2)] = m[(-1, -6, 3)] = '#5a4030'
    m[(-1, -6, 4)] = '#ff3b2f'
    return m


def gaiola():
    """Gaiola dourada pendurada, com dois prisioneiros dentro."""
    m = Modelo()
    m.cilindro(0, 0, 3.2, 0, 0, '#9a7428')
    for a in range(6):
        x, y = round(3.2 * math.cos(a * math.tau / 6 + .3) - .5), round(3.2 * math.sin(a * math.tau / 6 + .3) - .5)
        m.caixa(x, x, y, y, 1, 8, OURO8)
    m.cilindro(0, 0, 3.2, 9, 9, OURO8)
    m.pinta(lambda x, y, z: z == 9 and abs(x + .5) < 2 and abs(y + .5) < 2, '#9a7428')
    m.cilindro(0, 0, 1.6, 10, 10, OURO8)
    m[(0, 0, 11)] = m[(-1, -1, 11)] = '#9a7428'
    for x, y, roupa in ((0, 1, '#e0702a'), (1, -1, '#3c8ad8')):
        m.caixa(x, x, y, y, 1, 2, '#3a4256')
        m.caixa(x, x, y, y, 3, 4, roupa)
        m[(x, y, 5)] = '#e8b5a0'
        m[(x, y, 6)] = '#5a3a2a'
    return m


def balaomina(luz):
    """Balão-mina: mina espinhosa presa a um balãozinho vermelho."""
    m = Modelo().elipsoide(0, 0, 5, 3, 3, 3, '#4a4d58')
    for d in ((4, 0, 5), (-4, 0, 5), (0, 4, 5), (0, -4, 5), (0, 0, 9), (0, 0, 1)):
        m[d] = '#c9cdd4'
    m[(3, 0, 6)] = VERM8 if luz else '#7a2a24'
    m[(0, 0, 9)] = m[(0, 0, 10)] = '#5a5d66'
    m.elipsoide(0, 0, 14, 3, 3, 3.4, '#c84a4a')
    m.pinta(lambda x, y, z: z >= 16 and x >= 0, '#e87a6a')
    return m


def gaviaoferro():
    """Gavião-de-ferro: pássaro de metal de asas largas e bico dourado."""
    m = Modelo().elipsoide(0, 0, 2, 4, 1.6, 1.4, METAL8)
    m.elipsoide(4, 0, 3, 1.6, 1.2, 1.2, '#a8aebb')
    m[(6, 0, 3)] = m[(7, 0, 2)] = OURO8
    m[(5, -1, 4)] = m[(5, 0, 4)] = VERM8
    for y in range(2, 9):
        x0 = -1 - (y - 2) // 2
        m.caixa(x0, x0 + 2, y, y, 2, 2, '#6a6f7e')
        m.caixa(x0, x0 + 2, -y - 1, -y - 1, 2, 2, '#6a6f7e')
    m.caixa(-6, -5, -2, 1, 2, 2, '#5a5f6e')
    m.pinta(lambda x, y, z: abs(y + .5) >= 7.5, '#c9cdd4')
    return m


def torrecanhao():
    """Torre-canhão das bordas: base de pedra e canhão duplo dourado."""
    m = Modelo().cilindro(0, 0, 3.4, 0, 3, '#6a6470')
    m.cilindro(0, 0, 3.6, 3, 3, '#4a4652')
    m.cilindro(0, 0, 2.6, 4, 7, METAL8)
    m.cilindro(0, 0, 2.4, 8, 8, '#a8aebb')
    for y in (-1, 0):
        m.caixa(2, 8, y * 2, y * 2, 6, 6, ESC8)
        m[(8, y * 2, 6)] = OURO8
    m[(1, -1, 8)] = m[(1, 0, 8)] = VERM8
    return m


def engrenagem(giro):
    """Engrenagem voadora: roda dentada girando com um olho no meio."""
    m = Modelo().cilindro(0, 0, 3.6, 2, 3, '#b08a3a')
    m.cilindro(0, 0, 1.6, 2, 3, ESC8)
    for a in range(8):
        ang = a * math.tau / 8 + giro * math.tau / 16
        x, y = round(4.6 * math.cos(ang) - .5), round(4.6 * math.sin(ang) - .5)
        m.caixa(x, x, y, y, 2, 3, OURO8)
    m.elipsoide(0, 0, 4.5, 1.2, 1.2, 1.2, '#ff7a2a')
    m[(0, 0, 5)] = '#fff0a0'
    return m


def doca():
    """Doca do dirigível: mastro de amarração com anel no topo."""
    m = Modelo().caixa(-3, 2, -3, 2, 0, 1, '#5a5f69')
    for x in (-2, 1):
        for y in (-2, 1):
            m.caixa(x, x, y, y, 2, 16, '#8a8fa0')
    for z in (6, 11, 16):
        m.caixa(-2, 1, -2, 1, z, z, '#6a6f7e')
    m.cilindro(-.5, -.5, 2.6, 18, 18, OURO8)
    m.caixa(-1, 0, -1, 0, 17, 19, '#4a4f58')
    m[(-1, -1, 20)] = '#7be08a'
    return m


def posto():
    """Posto de combustível no céu: plataforma com tanque amarelo e bomba."""
    m = Modelo().caixa(-4, 3, -4, 3, 0, 0, '#5a5f69')
    m.pinta(lambda x, y, z: (x + y) % 4 == 0, '#ffd23f')
    m.cilindro(-1.5, -.5, 2, 1, 6, '#f0c22e')
    m.cilindro(-1.5, -.5, 2, 7, 7, '#c9a020')
    m[(-2, -1, 5)] = m[(-1, -1, 5)] = '#ff3b2f'
    m.caixa(2, 3, 1, 2, 1, 4, '#c9452f')
    m[(2, 1, 4)] = '#e8e8d8'
    return m


def cidadela():
    """Cidadela da Legião: castelo de metal com torres, engrenagens douradas e um olho vermelho."""
    m = Modelo()
    m.caixa(-16, 15, -16, 15, 0, 3, '#4a4652')
    m.caixa(-13, 12, -13, 12, 4, 15, '#5f6372')
    m.pinta(lambda x, y, z: z in (8, 9) and (x + y) % 3 == 0, '#ff7a2a')
    for cx, cy in ((-12, -12), (11, -12), (-12, 11), (11, 11)):
        m.cilindro(cx + .5, cy + .5, 3.4, 4, 24, '#6a6f7e')
        m.cilindro(cx + .5, cy + .5, 4, 25, 26, ESC8)
        m.cilindro(cx + .5, cy + .5, 2, 27, 30, VERM8)
        m[(cx, cy, 31)] = OURO8
    m.cilindro(0, 0, 8, 16, 30, '#787d8e')
    m.cilindro(0, 0, 9, 31, 32, ESC8)
    m.cilindro(0, 0, 5, 33, 42, '#8a8fa0')
    m.elipsoide(0, 0, 44, 5, 5, 4, '#5a5f6e')
    m.elipsoide(5, 0, 37, 1.8, 2.4, 2.4, VERM8)
    m[(6, -1, 37)] = m[(6, 0, 37)] = '#ffd0a0'
    for a in range(12):
        ang = a * math.tau / 12
        x, y = round(9.5 * math.cos(ang) - .5), round(9.5 * math.sin(ang) - .5)
        m.caixa(x, x, y, y, 24, 26, OURO8)
    m.caixa(13, 15, -2, 1, 4, 10, '#2a2a30')
    m.pinta(lambda x, y, z: x == 15 and -2 <= y <= 1 and 4 <= z <= 10, '#2a2a30')
    for z in range(46, 52):
        m[(0, 0, z)] = '#a8aebb'
    m[(0, 0, 52)] = VERM8
    return m


def cerejeira(var):
    """Árvore das ilhas do céu: tronco fino e copa rosada."""
    m = Modelo().caixa(0, 0, 0, 0, 0, 5 + var, '#6a4a3a')
    m.elipsoide(0, 0, 8 + var, 3.4 - var * .4, 3.4 - var * .4, 2.4, '#e88ab0')
    m.pinta(lambda x, y, z: z >= 9 + var and (x + y) % 2 == 0, '#f6b8d0')
    m.pinta(lambda x, y, z: z <= 7 + var and x < 0, '#c86a90')
    return m


def cristalceu(var):
    """Pedra com cristais lilases que flutuam."""
    m = Modelo().elipsoide(0, 0, 1, 2.6, 2.2, 1.6, '#7a6e80')
    m.caixa(0, 0, 0, 0, 3, 6 + var * 2, '#b89aff')
    m.caixa(1, 1, -1, -1, 3, 4 + var, '#d8c4ff')
    m[(0, 0, 9 + var * 2)] = '#e8dcff'
    m[(-1, 1, 8 + var)] = '#b89aff'
    return m


# ---------------------------------------------------------------- Fase 8, Ato 2


def canhaoaliado():
    """Canhão aliado: base larga, cano comprido apontado para a Cidadela e 3 encaixes de bateria."""
    m = Modelo().cilindro(0, 0, 5, 0, 2, '#4a5a4a')
    m.cilindro(0, 0, 5.4, 3, 3, '#3a4a3a')
    m.caixa(-3, 2, -3, 2, 4, 8, '#5f7a5a')
    m.caixa(-2, 1, -2, 1, 9, 9, '#7a9a72')
    for k in range(12):
        m.caixa(2 + k, 3 + k, -1, 0, 8 + k // 2, 9 + k // 2, '#8a96a0' if k < 10 else '#ffd23f')
    m.cilindro(14, -.5, 1.6, 13, 15, '#5a6470')
    for i, y in enumerate((-4, -1, 2)):
        m.caixa(-5, -4, y, y + 1, 3, 6, '#2a2f36')
        m[(-5, y, 7)] = '#7be08a'
    return m


def bateria():
    """Bateria do canhão: bloco amarelo com faixa preta e polos de cobre."""
    m = Modelo().caixa(-2, 1, -2, 1, 0, 5, '#f0c22e')
    m.caixa(-2, 1, -2, 1, 2, 2, '#2a2a30')
    m[(-1, -1, 6)] = '#d8843a'
    m[(0, 0, 6)] = '#d8843a'
    m[(1, -2, 4)] = '#7be08a'
    return m


def casaantiga():
    """Casa antiga da cidade de baixo: pedra cinza, telhado azul escuro e janelas acesas."""
    m = Modelo().caixa(-5, 4, -4, 3, 0, 9, '#8a8a90')
    m.pinta(lambda x, y, z: z in (4, 5) and (x + y) % 3 == 0 and (x in (-5, 4) or y in (-4, 3)), '#ffcf6a')
    m.caixa(-1, 0, 3, 3, 0, 3, '#4a3a2a')
    for z in range(10, 14):
        w = 13 - z
        m.caixa(-5, 4, -w - 1, w, z, z, '#3a4a6a')
    m.caixa(2, 3, -2, -1, 12, 15, '#6a6a70')
    return m


def torreantiga():
    """Torre do relógio da cidade de baixo."""
    m = Modelo().caixa(-3, 2, -3, 2, 0, 22, '#7a7a82')
    m.pinta(lambda x, y, z: z % 6 == 0, '#5a5a62')
    m.cilindro(-.5, -.5, 2.2, 16, 18, '#e8e0c0')
    m[(2, -1, 17)] = m[(2, 0, 17)] = '#2a2a30'
    for z in range(23, 29):
        w = 3 - (z - 23) // 2
        m.caixa(-w, w - 1, -w, w - 1, z, z, '#3a4a6a')
    m[(-1, -1, 29)] = '#ffd23f'
    return m

# ---------------------------------------------------------------- pessoas (pixel art 2D)
PESSOA = {
    'acena': ["s.....s", "s.hhh.s", "s.sos.s", "sCCCCCs", ".CCcCC.", ".CcccC.", "..PPP..", "..P.P..", "..P.P..", ".kk.kk."],
    'parada': [".......", "..hhh..", "..sos..", ".CCCCC.", "sCCcCCs", "sCcccCs", "..PPP..", "..P.P..", "..P.P..", ".kk.kk."],
}
PELES = ['#e8b5a0', '#c58c6a', '#8d5a3b']
CABELOS = ['#3a2a1e', '#1e1a18', '#a8702e']
ROUPAS = ['#e2574c', '#3c8ad8', '#f0b33a', '#8b5fd0']


def pessoa(desenho, pele, cabelo, roupa):
    cores = {'s': pele, 'o': '#1e1a18', 'h': cabelo, 'C': roupa, 'c': '#' + ''.join(f'{v:02x}' for v in tom(rgb(roupa), -.25)), 'P': '#3a4256', 'k': '#5a3d22'}
    h, w = len(desenho), len(desenho[0])
    img = Image.new('RGBA', (w + 2, h + 2), (0, 0, 0, 0))
    px = img.load()
    for y, linha in enumerate(desenho):
        for x, ch in enumerate(linha):
            if ch in cores:
                px[x + 1, y + 1] = rgb(cores[ch]) + (255,)
    borda = [(x, y) for y in range(h + 2) for x in range(w + 2) if not px[x, y][3] and
             any(0 <= x + dx < w + 2 and 0 <= y + dy < h + 2 and px[x + dx, y + dy][3] == 255 for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))]
    for x, y in borda:
        px[x, y] = CONTORNO
    return img, (w + 2) // 2, h + 1


# ---------------------------------------------------------------- montagem
def main():
    sprites = []  # (nome, imagem, ax, ay)

    def add(nome, modelo, **kw):
        img, ax, ay = desenhar(modelo, **kw)
        sprites.append((nome, img, ax, ay))

    def direcoes(nome, modelo, n):
        for i in range(n):
            add(f'{nome}_{i}', girar(modelo, i * math.tau / n))

    direcoes('heli', helicoptero(), 16)
    direcoes('heliexe', helicoptero('#5f6b3a', '#c9b26a', '#e0b84a', '#4a5230', camuflagem=('#3f4a26', '#8a8452'), armas='#3a3f2a'), 16)
    direcoes('helifen', helicoptero('#25222b', '#ffc24b', '#ff7a4a', '#3a3542', asas='#c9302c'), 16)
    direcoes('jipe', jipe(), 8)
    direcoes('barco', barco(), 8)
    add('drone', drone())
    add('sentinela_0', sentinela(0))
    add('sentinela_1', sentinela(1))
    add('torre', torre())
    add('lancador', lancador())
    add('antena', antena())
    add('gerador', gerador())
    add('armazem', armazem())
    add('casa_0', casa('#c25a3c'))
    add('casa_1', casa('#a8453a'))
    add('farol', farol())
    add('hangar', hangar(), ruido=.02)
    add('galao', galao())
    add('muni', municao())
    add('kit', kit())
    for v in range(3):
        add(f'palma_{v}', palmeira(v))
    for v in range(2):
        add(f'pedra_{v}', pedra(v))
    # Fase 2
    add('caranguejo_0', caranguejo(0))
    add('caranguejo_1', caranguejo(1))
    add('gaivota_0', gaivota(0))
    add('gaivota_1', gaivota(1))
    direcoes('aerobarco', aerobarco(), 8)
    direcoes('lancha', lancha(), 8)
    add('mina', mina())
    add('boia', boia())
    add('guindaste', guindaste())
    add('plataforma', plataforma())
    for i, cor in enumerate(('#c9452f', '#2f7fb8', '#3f9a5a')):
        add(f'container_{i}', container(cor))
    add('galpao', galpao(), ruido=.02)
    for v in range(2):
        add(f'arbusto_{v}', arbusto(v))
        add(f'basalto_{v}', basalto(v))
    add('chefe_0', chefe(False), ruido=.03)
    add('chefe_1', chefe(True), ruido=.03)
    # Fase 3
    add('salamandra_0', salamandra(0))
    add('salamandra_1', salamandra(1))
    add('tatu_0', tatu(False))
    add('tatu_1', tatu(True))
    add('mariposa_0', mariposa(0))
    add('mariposa_1', mariposa(1))
    add('canhao', canhao())
    add('tesla', tesla())
    add('holofote', holofote())
    add('bomba', bomba_magma())
    add('tanque', tanque(), ruido=.02)
    add('chamine', chamine(), ruido=.02)
    for v in range(2):
        add(f'tronco_{v}', tronco(v))
        add(f'cristal_{v}', cristal(v))
    add('forja_0', forja(False), ruido=.03)
    add('forja_1', forja(True), ruido=.03)
    add('nucleo', nucleo_ardente(), ruido=.03)
    for i, pele in enumerate(PELES[:2]):
        for quadro, nome in enumerate(('parada', 'acena')):
            img, ax, ay = pessoa(PESSOA[nome], pele, '#f0c22e', '#e0702a')
            sprites.append((f'tecnico_{i}_{quadro}', img, ax, ay))
    # Fase 5
    add('escorpiao_0', escorpiao(0))
    add('escorpiao_1', escorpiao(1))
    add('verme_cab', verme_cab())
    add('verme_seg', verme_seg())
    add('abutre_0', abutre(0))
    add('abutre_1', abutre(1))
    add('espelho', espelho())
    add('carreta', carreta())
    add('moinho', moinho())
    add('poco', poco())
    add('cranio', cranio())
    add('vermerei_0', vermerei(False), ruido=.02)
    add('vermerei_1', vermerei(True), ruido=.02)
    add('reiseg', reiseg(), ruido=.02)
    for v in range(2):
        add(f'tenda_{v}', tenda(v))
        add(f'cacto_{v}', cacto(v))
        add(f'mesa_{v}', mesa(v))
    for i, pele in enumerate(PELES[1:]):
        for quadro, nome in enumerate(('parada', 'acena')):
            img, ax, ay = pessoa(PESSOA[nome], pele, '#c9a25a', '#e0cfa0')
            sprites.append((f'explorador_{i}_{quadro}', img, ax, ay))
    # Fase 6
    add('pinguim_0', pinguim(0))
    add('pinguim_1', pinguim(1))
    add('morsa', morsa())
    add('coruja_0', coruja(0))
    add('coruja_1', coruja(1))
    add('criocanhao', criocanhao())
    add('bloco', bloco(False))
    add('bloco_vazio', bloco(True))
    direcoes('motoneve', motoneve(), 8)
    direcoes('urso', urso(False), 8)
    direcoes('ursoboca', urso(True), 8)
    for v in range(2):
        add(f'pinheiro_{v}', pinheiro(v))
        add(f'iceberg_{v}', iceberg(v))
    add('iglu', iglu())
    add('estacao', estacao(), ruido=.02)
    add('aquecedor', aquecedor())
    for i, pele in enumerate(PELES[:2]):
        for quadro, nome in enumerate(('parada', 'acena')):
            img, ax, ay = pessoa(PESSOA[nome], pele, '#e9eef2', '#d8452f')
            sprites.append((f'cientista_{i}_{quadro}', img, ax, ay))
    # Fase 7
    direcoes('jacare', jacare(), 8)
    add('sapo_0', sapo(0))
    add('sapo_1', sapo(1))
    add('mosquito_0', mosquito(0))
    add('mosquito_1', mosquito(1))
    add('draga', draga())
    add('interferidor', interferidor())
    direcoes('garca', garca(False), 8)
    direcoes('garcabico', garca(True), 8)
    direcoes('heligav', helicoptero('#3f6f4a', '#f0d070', '#8fdcf6', '#2f3a30'), 16)
    for v in range(2):
        add(f'mangue_{v}', mangue(v))
    add('palafita', palafita())
    add('pararraio', pararraio())
    for i, pele in enumerate(PELES[1:]):
        for quadro, nome in enumerate(('parada', 'acena')):
            img, ax, ay = pessoa(PESSOA[nome], pele, '#e8d090', '#3f8a5a')
            sprites.append((f'ribeirinho_{i}_{quadro}', img, ax, ay))
    # Fase 8
    direcoes('dirigivel', dirigivel(), 8)
    add('ilhota', ilhota())
    add('gaiola', gaiola())
    add('balaomina_0', balaomina(0))
    add('balaomina_1', balaomina(1))
    direcoes('gaviaoferro', gaviaoferro(), 8)
    direcoes('torrecanhao', torrecanhao(), 8)
    add('engrenagem_0', engrenagem(0))
    add('engrenagem_1', engrenagem(1))
    add('doca', doca())
    add('posto', posto())
    add('cidadela', cidadela(), ruido=.02)
    for v in range(2):
        add(f'cerejeira_{v}', cerejeira(v))
        add(f'cristalceu_{v}', cristalceu(v))
    for i, pele in enumerate(PELES):
        for quadro, nome in enumerate(('parada', 'acena')):
            img, ax, ay = pessoa(PESSOA[nome], pele, '#5a3a2a', '#c8603a')
            sprites.append((f'aeronauta_{i}_{quadro}', img, ax, ay))
    # Fase 8, Ato 2
    direcoes('canhaoaliado', canhaoaliado(), 8)
    add('bateria', bateria())
    add('casaantiga', casaantiga())
    add('torreantiga', torreantiga())
    # Fase 4
    add('aranha_0', aranha(0))
    add('aranha_1', aranha(1))
    add('vigia', vigia())
    add('emissor', emissor())
    add('hovertanque', hovertanque())
    add('nanodrone', nanodrone())
    add('portal', portal())
    add('pilone', pilone())
    add('jaula_0', jaula(False))
    add('jaula_1', jaula(True))
    add('servidor_0', servidor(False))
    add('servidor_1', servidor(True))
    add('mente_0', mente(False), ruido=.02)
    add('mente_1', mente(True), ruido=.02)
    add('orbe', orbe())
    for v in range(2):
        add(f'painel_{v}', painel(v))
        add(f'cubo_{v}', cubo(v))
    add('poste', poste())
    add('emp', emp())
    for i, pele in enumerate(PELES[:2]):
        for quadro, nome in enumerate(('parada', 'acena')):
            img, ax, ay = pessoa(PESSOA[nome], pele, '#e6e9ee', '#2f6fd0')
            sprites.append((f'equipe_{i}_{quadro}', img, ax, ay))
    for i, pele in enumerate(PELES):
        for j, roupa in enumerate(ROUPAS):
            for quadro, nome in enumerate(('parada', 'acena')):
                img, ax, ay = pessoa(PESSOA[nome], pele, CABELOS[(i + j) % 3], roupa)
                sprites.append((f'pessoa_{i}_{j}_{quadro}', img, ax, ay))

    # empacotar em prateleiras
    largura = 512
    ordem = sorted(sprites, key=lambda s: -s[1].height)
    x = y = altura_prat = 0
    pos = {}
    for nome, img, ax, ay in ordem:
        if x + img.width > largura:
            x, y = 0, y + altura_prat + 1
            altura_prat = 0
        pos[nome] = (x, y)
        x += img.width + 1
        altura_prat = max(altura_prat, img.height)
    folha = Image.new('RGBA', (largura, y + altura_prat + 1), (0, 0, 0, 0))
    atlas = {}
    for nome, img, ax, ay in sprites:
        px, py = pos[nome]
        folha.paste(img, (px, py))
        atlas[nome] = [px, py, img.width, img.height, ax, ay]

    buf = io.BytesIO()
    folha.save(buf, 'PNG', optimize=True)
    dados = base64.b64encode(buf.getvalue()).decode()
    with open(SAIDA_JS, 'w', encoding='utf-8', newline='\n') as f:
        f.write('// Gerado por ferramentas/helice-de-aco/sprites.py — não edite à mão.\n')
        f.write('window.SPRITES={img:"data:image/png;base64,' + dados + '",\ns:' + json.dumps(atlas, separators=(',', ':')) + '};\n')
    fundo = Image.new('RGBA', folha.size, (90, 168, 75, 255))
    fundo.alpha_composite(folha)
    fundo.resize((folha.width * 2, folha.height * 2), Image.NEAREST).save(PREVIA)
    print(f'{len(sprites)} sprites, folha {folha.width}x{folha.height}, {len(buf.getvalue()) // 1024} KB')


if __name__ == '__main__':
    main()
