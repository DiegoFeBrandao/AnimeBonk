# Mapas das 12 zonas (minimapa, Tab e M). Entrada: dados/<zona>.txt = amostra do Terrain tirada no Edit
# (cabeçalho: zona n meia-largura-com-margem cores-dos-materiais; depois n linhas de n pares: material + 32 se há
# construção, e diferença de altura em meio stud). A imagem cobre a zona + 160 studs de margem de cada lado
# (Config.MapaMargem). +X à direita, +Z pra baixo. Uso: python -I gerar_mapas.py
import os, sys
import numpy as np
from PIL import Image
B = os.path.dirname(os.path.abspath(__file__))
ALF = {c: i for i, c in enumerate("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/")}
T = 1024
TELHADO = dict(Vila=(176,62,58), Bambuzal=(96,70,48), Templo=(84,74,70), Santuario=(60,48,84), Porto=(150,92,56), Naufragios=(112,78,54), Recife=(226,110,120), Bastiao=(70,92,150), Torneio=(232,150,60), Deserto=(150,92,60), Planeta=(70,40,80), Arena=(236,190,90))

def red(a, m=Image.BICUBIC):
    return np.asarray(Image.fromarray(a.astype(np.float32)).resize((T, T), m), np.float32)

def borra(a, r):
    # gaussiano separável (o GaussianBlur do PIL não aceita float)
    q = int(r * 3) + 1
    g = np.exp(-np.arange(-q, q + 1) ** 2 / (2 * r * r)).astype(np.float32); g /= g.sum()
    for eixo in (0, 1):
        p = np.pad(a.astype(np.float32), [(q, q) if e == eixo else (0, 0) for e in (0, 1)], mode='edge')
        a = sum(w * np.take(p, np.arange(i, i + a.shape[eixo]), axis=eixo) for i, w in enumerate(g))
    return a

def gerar(z):
    lin = open(os.path.join(B, 'dados', z + '.txt'), encoding='utf-8').read().strip().split('\n')
    _, n, L, cores = lin[0].split(' ')
    n, L = int(n), float(L)
    cores = np.array([[0, 0, 0]] + [[int(v) for v in c.split(',')] for c in cores.split(';')], np.float32)
    M = np.zeros((n, n), int); O = np.zeros((n, n), bool); H = np.zeros((n, n), np.float32)
    ini = 0
    for j in range(n):
        l = lin[j + 1]; rec = ini
        for i in range(n):
            m = ALF[l[2 * i]]; rec += ALF[l[2 * i + 1]] - 31
            if i == 0: ini = rec
            O[j, i] = m >= 32; M[j, i] = m % 32; H[j, i] = rec / 2
    agua = M == 1; vazio = M == 0
    M2 = np.where(M >= len(cores), 8, M)
    cor = np.stack([red(cores[M2][..., k]) for k in range(3)], -1)
    cor = np.stack([borra(cor[..., k], 3) for k in range(3)], -1)
    # mais viva e clara que o material do Terrain (o mapa é pequeno na tela)
    media = cor.mean(-1, keepdims=True)
    cor = media + (cor - media) * 1.45
    cor = cor * 1.12 + 14
    k = 2 * L / T
    h = borra(red(np.where(agua | vazio, np.nan_to_num(H), H)), 2)
    gz, gx = np.gradient(h, k)
    cor *= np.clip(1 - (gx + gz) * 0.55, 0.62, 1.3)[..., None]
    alt = np.clip((h - np.percentile(h, 5)) / max(1, np.percentile(h, 95) - np.percentile(h, 5)), 0, 1)
    cor *= (0.9 + 0.2 * alt)[..., None]
    fr = np.clip((borra(np.hypot(gx, gz), 1) - 0.5) / 0.5, 0, 1)[..., None]   # paredões
    cor = cor * (1 - 0.35 * fr)
    a = np.clip((borra(red(agua.astype(np.float32), Image.BILINEAR), 2) - 0.35) / 0.3, 0, 1)
    marg = np.clip(borra(a, 5) * 2.2, 0, 1) * (1 - a)
    cor = cor * (1 - 0.45 * marg[..., None]) + np.array((235, 225, 180)) * 0.45 * marg[..., None]
    fundo = np.clip(borra(a, 14), 0, 1)[..., None]
    azul = np.array((96, 190, 226)) * (1 - fundo) + np.array((44, 122, 190)) * fundo
    cor = cor * (1 - a[..., None]) + azul * a[..., None]
    v = np.clip((borra(red(vazio.astype(np.float32), Image.BILINEAR), 2) - 0.4) / 0.2, 0, 1)[..., None]
    cor = cor * (1 - v) + np.array((150, 196, 236)) * v   # céu (Sky Arena)
    o = np.clip((red(O.astype(np.float32), Image.BILINEAR) - 0.4) / 0.25, 0, 1)
    somb = np.roll(np.roll(borra(o, 2), 4, 0), 4, 1) * (1 - o)
    cor *= (1 - 0.4 * somb)[..., None]
    cor = cor * (1 - 0.8 * o[..., None]) + np.array(TELHADO[z]) * 0.8 * o[..., None]
    # fora da área jogável: escurecido, com linha clara no limite
    yy, xx = np.mgrid[0:T, 0:T]
    d = (np.maximum(abs(xx + .5 - T / 2), abs(yy + .5 - T / 2)) * k) - (L - 160)
    fora = np.clip(d / 4, 0, 1)[..., None]
    cor = cor * (1 - 0.5 * fora)
    Image.fromarray(np.clip(cor, 0, 255).astype(np.uint8)).save(os.path.join(B, 'imagens', 'mapa_' + z + '.png'), optimize=True)

if __name__ == '__main__':
    for z in sys.argv[1:] or list(TELHADO):
        gerar(z); print(z)
