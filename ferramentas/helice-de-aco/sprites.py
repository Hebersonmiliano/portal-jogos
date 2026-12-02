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


def helicoptero():
    m = Modelo()
    for y in (-3, 2):                                   # esquis
        m.caixa(-4, 5, y, y, 0, 0, GRAFITE)
        for x in (-2, 3):
            m.caixa(x, x, y, y, 1, 1, GRAFITE)
    m.elipsoide(1, -.5, 4, 5.5, 3.2, 2.8, CREME)       # cabine
    m.pinta(lambda x, y, z: x in (-1, 0) and z >= 2, FAIXA)
    m.pinta(lambda x, y, z: x >= 4 and z >= 4, VIDRO)
    m.pinta(lambda x, y, z: x >= 6 and z == 3, VIDRO)
    m.caixa(-12, -4, -1, 0, 4, 5, CREME)               # cauda
    m.caixa(-13, -12, -1, 0, 4, 10, FAIXA)              # leme
    m.caixa(-10, -9, -4, 3, 5, 5, CREME)                # estabilizador
    m.caixa(-3, 1, -2, 1, 6, 7, CINZA)                  # motor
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
    m = Modelo()
    a = 1 if passo else -1
    m.caixa(a, a, -2, -2, 0, 2, CINZA_ESC)
    m.caixa(-a, -a, 1, 1, 0, 2, CINZA_ESC)
    m.caixa(-1, 1, -2, 1, 3, 5, COBRE)
    m.caixa(-1, 0, -1, 0, 6, 6, COBRE_CLARO)
    m.caixa(2, 2, -1, 0, 4, 4, '#ff3b2f')
    m.caixa(-1, 0, 2, 2, 4, 4, '#ff3b2f')
    m.caixa(0, 0, -3, -3, 3, 4, CINZA_ESC)              # arma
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


# ---------------------------------------------------------------- pessoas (pixel art 2D)
PESSOA = {
    'acena': ["s.....s", "s.hhh.s", "s.sss.s", "sCCCCCs", ".CCCCC.", ".CCCCC.", "..PPP..", "..P.P..", "..P.P..", "..k.k.."],
    'parada': [".......", "..hhh..", "..sss..", ".CCCCC.", "sCCCCCs", "sCCCCCs", "..PPP..", "..P.P..", "..P.P..", "..k.k.."],
}
PELES = ['#e8b5a0', '#c58c6a', '#8d5a3b']
CABELOS = ['#3a2a1e', '#1e1a18', '#a8702e']
ROUPAS = ['#e2574c', '#3c8ad8', '#f0b33a', '#8b5fd0']


def pessoa(desenho, pele, cabelo, roupa):
    cores = {'s': pele, 'h': cabelo, 'C': roupa, 'P': '#2d3340', 'k': '#16181d'}
    h, w = len(desenho), len(desenho[0])
    img = Image.new('RGBA', (w + 2, h + 2), (0, 0, 0, 0))
    px = img.load()
    for y, linha in enumerate(desenho):
        for x, ch in enumerate(linha):
            if ch in cores:
                px[x + 1, y + 1] = rgb(cores[ch]) + (255,)
    for y in range(h + 2):
        for x in range(w + 2):
            if px[x, y][3]:
                continue
            if any(0 <= x + dx < w + 2 and 0 <= y + dy < h + 2 and px[x + dx, y + dy][3] == 255 for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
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
    add('chefe_0', chefe(False), ruido=.03)
    add('chefe_1', chefe(True), ruido=.03)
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
