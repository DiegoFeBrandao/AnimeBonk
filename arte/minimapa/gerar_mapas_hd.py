# Mapas HD das 12 zonas (minimapa, Tab e M), 2026-12-20. Entrada: dados_hd/<zona>.bin.gz (ver amostra_hd.lua + juntar_hd.js).
# Saída: imagens_hd/<zona>_<linha><coluna>.png, K x K pedaços de 1024 com sobreposição de 2*ALCANCE studs (assim o
# minimapa sempre cabe inteiro num pedaço só). Cobre a zona + 160 de margem. +X à direita, +Z pra baixo.
# Uso: python -I gerar_mapas_hd.py [zonas]
import gzip, json, math, os, random, struct, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
B = os.path.dirname(os.path.abspath(__file__))
ALCANCE = 160; PX = 1024; SS = 2
TELHADO = dict(Vila=(196,66,58), Bambuzal=(120,84,54), Templo=(88,84,96), Santuario=(74,60,108), Porto=(190,98,58), Naufragios=(132,92,62), Recife=(232,118,128), Bastiao=(62,98,178), Torneio=(238,150,56), Deserto=(168,102,64), Planeta=(96,50,108), Arena=(238,194,92))
COPA = {'Cerejeira': (244,150,186), 'ArvoreRoxa': (138,78,186), 'ArvoreSagrada': (52,126,58), 'Arvore': (70,148,62), 'CopaIlha': (90,176,80)}
PREDIO = {'Casa','Taverna','Barraca','Cabana','CasaArvore','Portao','Tenda','Merchant'}
TORRE = {'Torre','TorreForte','Dojo','Castelo','Pagode','QuartelGeral','Farol','Farol2','Poco'}
BARCO = {'Galeao','Naufragio','Casco'}
MALHA = {'BarrilCaixote':(170,116,62),'Estatua':(186,188,194),'Torii':None,'Sapo':(96,170,84),'Canhao':(62,64,74),'Cristal':(236,96,206),'CristalRoxo':(170,96,240),
 'CoralGrande':(246,112,132),'RochaCoral':(196,120,150),'Concha':(248,214,196),'CogumelosGigantes':(214,74,70),'MonteKunoichi':(196,170,146),'MonteAnciao':(196,170,146),
 'MonteGuerreira':(196,170,146),'MonteEncapuzado':(196,170,146),'Arquibancada':(214,190,150),'Guindaste':(140,96,60),'Catapulta':(128,88,56),'CarrocaTombada':(128,88,56),
 'Carroca':(150,102,62),'Sino':(204,160,70),'DemonioAcorrentado':(120,40,54),'EstatuaDragao':(90,170,160),'EstatuaRaposa':(206,196,184),'EstatuaSerpente':(206,206,196),
 'RuinaMusgo':(132,146,108),'MuroQuebrado':(176,164,148),'Pilar':(236,228,206),'Invocar_Guardiao':(150,140,160),'BambuGigante':None}
PULA = {'Vitoria','AguaAlien','Alga','PisoCeleste','Nuvem'}
LUZ = np.array((-.5,.75,-.45)); LUZ = LUZ / np.linalg.norm(LUZ)

def cor(c, f): return tuple(int(max(0, min(255, v * f))) for v in c)
def viva(c):
    m = sum(c) / 3
    return tuple(max(0, min(255, m + (v - m) * 1.3) * 1.06 + 8) for v in c)
def borra(a, r): # PIL só borra 8 bits: gaussiano separável em float
    q = int(r * 3) + 1
    g = np.exp(-np.arange(-q, q + 1) ** 2 / (2 * r * r)).astype(np.float32); g /= g.sum()
    for e in (0, 1):
        p = np.pad(a, [(q, q) if k == e else (0, 0) for k in (0, 1)], mode='edge')
        a = sum(w * (p[i:i + a.shape[0]] if e == 0 else p[:, i:i + a.shape[1]]) for i, w in enumerate(g))
    return a
def casco(p):
    p = sorted(set(p))
    if len(p) < 3: return p
    def meio(p):
        r = []
        for q in p:
            while len(r) > 1 and (r[-1][0]-r[-2][0])*(q[1]-r[-2][1]) - (r[-1][1]-r[-2][1])*(q[0]-r[-2][0]) <= 0: r.pop()
            r.append(q)
        return r
    return meio(p)[:-1] + meio(p[::-1])[:-1]

def ler(z):
    d = gzip.open(os.path.join(B, 'dados_hd', z + '.bin.gz')).read()
    n, h = struct.unpack('<II', d[:8])
    M = np.frombuffer(d, np.uint8, n * n, 8).reshape(n, n)
    D = np.frombuffer(d, np.uint8, 2 * h * h, 8 + n * n).astype(int).reshape(2, h, h)
    H = np.cumsum(D[0] + 256 * D[1], 1) & 0xFFFF
    H = (np.where(H > 32767, H - 65536, H) / 4).astype(np.float32)
    l = d[8 + n * n + 2 * h * h:].decode().split('\n')
    return M, H, json.loads(l[0]), [p.split(' ') for p in l[1:]]

def gerar(z):
    M, H, J, P = ler(z); L = J['L']; rnd = random.Random(z); rng = np.random.default_rng(1)
    K = 3 if J['meia'] > 400 else 2
    lado = (2 * L + (K - 1) * 2 * ALCANCE) / K     # studs por pedaço
    e = PX / lado                                   # px por stud
    T = int(round(2 * L * e)); k = 1 / e
    red = lambda a, m=Image.BICUBIC: np.asarray(Image.fromarray(a.astype(np.float32)).resize((T, T), m), np.float32)
    # ---- terreno: bordas de material lisas
    soma = np.zeros((T, T, 3), np.float32); peso = np.zeros((T, T), np.float32)
    nomes = ['Vazio'] + [c[0] for c in J['cores']]; base = [(150,196,236)] + [tuple(int(c[1][i:i+2], 16) for i in (0,2,4)) for c in J['cores']]
    mask = {}; sat = .85 if z == 'Planeta' else 1.5   # o vermelho do Planeta esconderia os ícones
    for i, nm in enumerate(nomes):
        if not (M == i).any(): continue
        w = np.clip(borra(red(M == i, Image.BILINEAR), 1.3), 0, 1); mask[nm] = w
        if nm == 'Water': continue
        w4 = w ** 5 + (1e-9 if nm != 'Vazio' else 0); m = sum(base[i]) / 3
        c = np.array([m + (v - m) * sat for v in base[i]]) * 1.16 + 12 if i else np.array(base[i])
        soma += w4[..., None] * c; peso += w4
    C = soma / peso[..., None]
    g = borra(rng.standard_normal((T, T)).astype(np.float32), 1.2) * 4 + borra(rng.standard_normal((T, T)).astype(np.float32), 9) * 22
    C *= (1 + 0.035 * g)[..., None]
    zero = np.zeros((T, T), np.float32); agua = mask.get('Water', zero); vazio = mask.get('Vazio', zero)
    h = borra(red(H), 1.5); gz, gx = np.gradient(h, k)
    seco = np.clip(1 - vazio * 2, 0, 1) * np.clip(1 - agua * 2, 0, 1)
    C *= (1 + seco * (np.clip(1 - (gx + gz) * .5, .62, 1.28) - 1))[..., None]
    lo, hi = np.percentile(h, 5), np.percentile(h, 95)
    C *= (.9 + .2 * np.clip((h - lo) / max(1, hi - lo), 0, 1))[..., None]
    fr = np.clip((np.hypot(gx, gz) - .6) / .6, 0, 1) * seco
    C *= (1 - .35 * fr)[..., None]
    a = np.clip((agua - .42) / .16, 0, 1); fundo = borra(a, 16)
    praia = np.clip(borra(a, 4) * 2, 0, 1) * (1 - a)
    C = C * (1 - .4 * praia[..., None]) + np.array((240,228,182)) * .4 * praia[..., None]
    f = np.clip((fundo - .4) / .6, 0, 1)[..., None]
    azul = np.array((104,204,226)) * (1 - f) + np.array((44,126,196)) * f
    azul = azul + (g * 1.6)[..., None]
    esp = (np.clip(1 - abs(borra(a, 2.5) - .82) / .1, 0, 1) * a)[..., None]
    azul = azul * (1 - .55 * esp) + 255 * .55 * esp
    C = C * (1 - a[..., None]) + azul * a[..., None]
    # ---- objetos (SS x maior, depois reduz)
    G = T * SS; es = e * SS
    obj = Image.new('RGBA', (G, G), (0,0,0,0)); D = ImageDraw.Draw(obj)
    som = Image.new('L', (G, G), 0); S = ImageDraw.Draw(som)
    nh = H.shape[0]
    chao = lambda x, zz: H[min(nh-1, max(0, int((zz + L) / (2*L) * nh))), min(nh-1, max(0, int((x + L) / (2*L) * nh)))]
    tela = lambda x, zz: ((x + L) * es, (zz + L) * es)
    itens = []
    for q in P:
        nm = J['nomes'][int(q[0]) - 1]
        if nm in PULA: continue
        v = [float(s) for s in q[3:]]; c0 = np.array(v[:3]); R = np.array(v[3:12]).reshape(3, 3) / 99; s = np.array(v[12:]) / 4
        ext = abs(R[0]) * s[0] + abs(R[1]) * s[1] + abs(R[2]) * s[2]
        if abs(c0[0]) > L + 40 or abs(c0[2]) > L + 40 or c0[1] - ext[1] > 330: continue
        topo = c0[1] + ext[1]
        if topo < chao(c0[0], c0[2]) - .5: continue
        itens.append((topo, nm, q[1], tuple(int(q[2][i:i+2], 16) for i in (0,2,4)), c0, R, s, ext))
    itens.sort(key=lambda i: i[0])
    lw = max(1, int(round(.55 * es)))
    def pol(pts, c, borda=None): D.polygon(pts, fill=c, outline=borda, width=lw) if borda else D.polygon(pts, fill=c)
    def circ(x, y, r, c, borda=None): D.ellipse((x-r, y-r, x+r, y+r), fill=c, outline=borda, width=lw if borda else 1)
    for topo, nm, tp, c, c0, R, s, ext in itens:
        x, y = tela(c0[0], c0[2]); d = min(26, max(1.5, (topo - chao(c0[0], c0[2])) * .32)) * es
        def ponto(a, b): # canto no plano da peça em pé (a = X local, b = Z local)
            p = c0 + R[0] * a + R[2] * b; return tela(p[0], p[2])
        arv = next((t for t in ('Cerejeira','ArvoreRoxa','ArvoreSagrada','CopaIlha','Arvore') if nm.startswith(t)), None)
        if tp == 'M' and nm == 'ArvoreQueimada':
            r = ext[0] * .8 * es; b = rnd.random() * 6
            for i in range(7):
                an = b + i * .9; D.line((x, y, x + math.cos(an) * r, y + math.sin(an) * r), fill=(66,48,42), width=int(1.6 * es))
            circ(x, y, 2 * es, (48,34,30)); S.ellipse((x - r*.4, y - r*.4, x + r, y + r), fill=90); continue
        if arv:
            r = min(ext[0], ext[2]) * .92 * es; b = cor(COPA[arv], rnd.uniform(.88, 1.1))
            S.ellipse((x - r + d*.6, y - r + d*.6, x + r + d*.6, y + r + d*.6), fill=255)
            lob = [(x + math.cos(i * 1.05 + r) * r * .48, y + math.sin(i * 1.05 + r) * r * .48, r * .56) for i in range(6)]
            for X, Y, q in lob: circ(X, Y, q + lw, cor(b, .5))
            for X, Y, q in lob: circ(X, Y, q, cor(b, .84))
            for X, Y, q in lob: circ(X - q*.2, Y - q*.2, q * .66, b)
            circ(x - r*.2, y - r*.2, r * .42, cor(b, 1.16)); continue
        if nm == 'Palmeira' or (nm == 'Bambu' and tp == 'M'):
            r = max(ext[0], ext[2]) * es * (1 if nm == 'Palmeira' else .8); b = (84,168,74) if nm == 'Palmeira' else (136,186,84)
            b = cor(b, rnd.uniform(.88, 1.1)); a0 = rnd.random() * 6; nf = 8 if nm == 'Palmeira' else 6
            S.ellipse((x - r*.7 + d*.6, y - r*.7 + d*.6, x + r*.7 + d*.6, y + r*.7 + d*.6), fill=200)
            for i in range(nf):
                an = a0 + i * 2 * math.pi / nf; cx, cy = math.cos(an), math.sin(an); w = r * .2
                pol([(x, y), (x + cx*r*.5 - cy*w, y + cy*r*.5 + cx*w), (x + cx*r, y + cy*r), (x + cx*r*.5 + cy*w, y + cy*r*.5 - cx*w)], cor(b, 1.12 if cx + cy < 0 else .82), cor(b, .45))
            circ(x, y, r * .13, cor(b, .6)); continue
        if tp == 'M' and nm in BARCO:
            lz = s[2] >= s[0]; A, W = (s[2], s[0]) if lz else (s[0], s[2]); W = min(W, A * .34); A *= .95
            f = lambda a, b: ponto(b, a) if lz else ponto(a, b)
            forma = [(-1,0),(-.62,.8),(0,1),(.6,.95),(1,.6),(1,-.6),(.6,-.95),(0,-1),(-.62,-.8)]
            pt = [f(a * A, b * W) for a, b in forma]; pol(pt, (96,62,40), (48,30,22))
            S.polygon([(X + d*.5, Y + d*.5) for X, Y in pt], fill=220)
            pol([f(a * A * .9, b * W * .72) for a, b in forma], (186,134,84))
            for t in (-.45, .1, .6):
                pol([f(A*t - A*.05, -W*1.3), f(A*t + A*.07, -W*1.15), f(A*t + A*.07, W*1.15), f(A*t - A*.05, W*1.3)], (244,236,214) if nm == 'Galeao' else (190,178,156), (96,80,64))
            continue
        if tp == 'M' and (nm in PREDIO or nm in TORRE):
            q = .94; t = TELHADO[z] if nm not in ('Barraca','Merchant','Tenda') else (240,196,70)
            a, b = s[0] * q, s[2] * q; qt = [ponto(-a,-b), ponto(a,-b), ponto(a,b), ponto(-a,b)]
            S.polygon([(X + d*.5, Y + d*.5) for X, Y in qt], fill=255)
            def face(p, f=1): # clara virada pro noroeste
                mx, my = sum(i[0] for i in p) / len(p) - x, sum(i[1] for i in p) / len(p) - y; m = math.hypot(mx, my) or 1
                pol(p, cor(t, f * (.98 - .26 * (mx + my) / m / 1.41)), cor(t, .42))
            if nm in TORRE:
                for fr in ((1, .62, .3) if nm != 'Torre' else (1, .55)):
                    for i in range(4):
                        o = [(-a,-b),(a,-b),(a,b),(-a,b)]; u, w = o[i], o[(i+1) % 4]; face([ponto(u[0]*fr, u[1]*fr), ponto(w[0]*fr, w[1]*fr), (x, y)], 1.16 - .16 * fr)
            elif a >= b: face([ponto(-a,-b), ponto(a,-b), ponto(a,0), ponto(-a,0)]); face([ponto(-a,b), ponto(a,b), ponto(a,0), ponto(-a,0)])
            else: face([ponto(-a,-b), ponto(-a,b), ponto(0,b), ponto(0,-b)]); face([ponto(a,-b), ponto(a,b), ponto(0,b), ponto(0,-b)])
            continue
        if tp == 'M' and MALHA.get(nm): c = MALHA[nm]
        elif tp == 'M' and c == (163,162,165): c = (176,160,140)
        c = viva(c)
        deitado = abs(R[0][1]) < .7
        if tp == 'B' and s[0] == s[1] == s[2] and s[0] > 6 and nm not in ('Pedra','Rochedo','RochaBase') or (tp == 'C' and not deitado) or (tp == 'M' and max(s[0], s[2]) / max(.1, min(s[0], s[2])) < 1.9):
            r = (s[1] if tp == 'C' else (s[0] + s[2]) / 2 * .85) * es
            if r < 1: continue
            S.ellipse((x - r + d*.5, y - r + d*.5, x + r + d*.5, y + r + d*.5), fill=230)
            circ(x, y, r, cor(c, .86 if tp != 'C' else 1), cor(c, .5))
            if tp != 'C': circ(x - r*.25, y - r*.25, r*.5, cor(c, 1.14))
            continue
        # caixa girada: faces voltadas pra cima, com a luz do noroeste
        cant = {(i,j,l): c0 + R[0]*s[0]*i + R[1]*s[1]*j + R[2]*s[2]*l for i in (-1,1) for j in (-1,1) for l in (-1,1)}
        hu = casco([tela(p[0], p[2]) for p in cant.values()])
        if len(hu) < 3: continue
        S.polygon([(X + d*.5, Y + d*.5) for X, Y in hu], fill=210)
        pol(hu, cor(c, .5), cor(c, .5))
        for ei in range(3):
            for sg in (-1, 1):
                n = R[ei] * sg
                if n[1] < .05: continue
                o = [i for i in range(3) if i != ei]; pt = []
                for u, w in ((-1,-1),(1,-1),(1,1),(-1,1)):
                    t = [0,0,0]; t[ei] = sg; t[o[0]] = u; t[o[1]] = w; p = cant[tuple(t)]; pt.append(tela(p[0], p[2]))
                pol(pt, cor(c, .52 + .62 * max(0, float(n @ LUZ))))
    som = np.asarray(som.filter(ImageFilter.GaussianBlur(1.1 * es)).resize((T, T), Image.BOX), np.float32) / 255
    C *= (1 - .42 * som)[..., None]
    o = np.asarray(obj.resize((T, T), Image.BOX), np.float32); al = o[..., 3:] / 255
    # BOX mistura com o preto transparente: desfaz a pré-multiplicação só do alfa
    C = C * (1 - al) + np.minimum(o[..., :3], 255) * al
    # fora da área jogável: escurecido, com uma linha clara no limite
    yy, xx = np.mgrid[0:T, 0:T]; dd = np.maximum(abs(xx + .5 - T/2), abs(yy + .5 - T/2)) * k - J['meia']
    C *= (1 - .5 * np.clip(dd / 3, 0, 1))[..., None]
    im = Image.fromarray(np.clip(C, 0, 255).astype(np.uint8)).filter(ImageFilter.UnsharpMask(1.2, 60, 2))
    for j in range(K):
        for i in range(K):
            p = lado - 2 * ALCANCE; X, Y = round(i * p * e), round(j * p * e)
            im.crop((X, Y, X + PX, Y + PX)).save(os.path.join(B, 'imagens_hd', f'{z}_{j+1}{i+1}.png'), optimize=True)
    im.save(os.path.join(os.environ.get('INTEIRO', B), f'{z}_inteiro.png')) if 'INTEIRO' in os.environ else None
    return T, K, round(e, 3)

if __name__ == '__main__':
    for z in sys.argv[1:] or list(TELHADO): print(z, *gerar(z), flush=True)
