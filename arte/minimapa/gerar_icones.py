# Folha de ícones do mapa: 6 x 4 células de 170 px (1020 x 680), desenhos claros sobre fundo transparente (o disco
# colorido da categoria é desenhado pela UI). A ordem é a de Client/Util/IconesMapa. Uso: python -I gerar_icones.py
import os, math
from PIL import Image, ImageDraw, ImageFilter
B = os.path.dirname(os.path.abspath(__file__)); C = 170; S = 4
BR = (255, 255, 255, 255); ES = (28, 24, 44, 255); OU = (255, 216, 92, 255); VM = (255, 92, 92, 255); VD = (126, 232, 120, 255); AZ = (130, 220, 255, 255); MA = (186, 120, 70, 255); RX = (206, 150, 255, 255)
def P(*v): return [(x * S * C / 100, y * S * C / 100) for x, y in v]
class D:
    def __init__(s, d): s.d = d
    def pol(s, c, *v): s.d.polygon(P(*v), fill=c)
    def el(s, c, x, y, rx, ry=None): ry = ry or rx; a, b = P((x - rx, y - ry), (x + rx, y + ry)); s.d.ellipse(a + b, fill=c)
    def ret(s, c, x0, y0, x1, y1, r=0): a, b = P((x0, y0), (x1, y1)); s.d.rounded_rectangle(a + b, radius=r * S * C / 100, fill=c)
    def lin(s, c, w, *v):
        p = P(*v); w2 = w * S * C / 100; s.d.line(p, fill=c, width=int(w2), joint='curve')
        for x, y in (p[0], p[-1]): s.d.ellipse((x - w2 / 2, y - w2 / 2, x + w2 / 2, y + w2 / 2), fill=c)
    def arco(s, c, w, x, y, r, a0, a1): s.lin(c, w, *[(x + r * math.cos(math.radians(a0 + (a1 - a0) * i / 24)), y + r * math.sin(math.radians(a0 + (a1 - a0) * i / 24))) for i in range(25)])
def estrela(x, y, r, n=5, f=.45, g=-90): return [(x + (r if i % 2 == 0 else r * f) * math.cos(math.radians(g + i * 180 / n)), y + (r if i % 2 == 0 else r * f) * math.sin(math.radians(g + i * 180 / n))) for i in range(2 * n)]
def bau(d, corpo, faixa):
    d.ret(corpo, 18, 46, 82, 80, 5); d.ret(corpo, 18, 24, 82, 52, 14); d.ret(ES, 18, 45, 82, 50); d.ret(faixa, 27, 25, 34, 80); d.ret(faixa, 66, 25, 73, 80); d.ret(faixa, 43, 41, 57, 60, 3); d.el(ES, 50, 50, 3)
def Altar(d): d.pol(OU, (14, 34), (32, 50), (50, 18), (68, 50), (86, 34), (78, 72), (22, 72)); d.ret(OU, 22, 75, 78, 83, 3); d.el(VM, 50, 58, 6)
def Portal(d): d.arco(BR, 9, 50, 50, 33, 0, 300); d.arco(RX, 9, 50, 50, 19, 120, 420); d.el(BR, 50, 50, 7)
def Mercador(d): d.pol(OU, (36, 30), (64, 30), (72, 16), (50, 24), (28, 16)); d.el(OU, 50, 60, 31, 27); d.ret(MA, 34, 30, 66, 37, 3); d.lin(ES, 6, (58, 50), (44, 50), (44, 60), (57, 60), (57, 71), (42, 71)); d.lin(ES, 5, (50, 45), (50, 76))
def Bau(d): bau(d, MA, OU)
def BauGratis(d): bau(d, (90, 190, 110, 255), BR); d.pol(OU, *estrela(76, 24, 17))
def CursedAltar(d): d.pol(RX, (50, 10), (66, 36), (62, 54), (50, 60), (38, 54), (34, 36)); d.pol(BR, (50, 28), (57, 42), (50, 54), (43, 42)); d.ret(BR, 24, 62, 76, 71, 2); d.ret(BR, 32, 71, 68, 88, 2)
def WarDrum(d): d.ret(VM, 20, 36, 80, 74); d.el(VM, 50, 74, 30, 12); d.el(BR, 50, 36, 30, 12); d.lin(OU, 4, (22, 50), (36, 80), (50, 54), (64, 80), (78, 50)); d.lin(MA, 6, (30, 10), (46, 34)); d.lin(MA, 6, (72, 10), (56, 34))
def GoldVein(d): d.pol((150, 150, 165, 255), (12, 80), (24, 42), (46, 26), (74, 36), (88, 80)); d.pol(OU, (30, 70), (38, 50), (48, 58), (44, 74)); d.pol(OU, (56, 52), (68, 44), (74, 60), (62, 72)); d.pol(OU, (44, 40), (54, 34), (56, 46))
def ChallengeTotem(d):
    d.lin(BR, 8, (22, 20), (70, 72)); d.lin(BR, 8, (78, 20), (30, 72)); d.lin(OU, 8, (58, 78), (76, 60)); d.lin(OU, 8, (42, 78), (24, 60)); d.lin(MA, 8, (70, 72), (80, 84)); d.lin(MA, 8, (30, 72), (20, 84))
def GreedShrine(d): [d.el(c, x, y, 18, 9) or None for x, y, c in ((34, 80, OU), (66, 80, OU), (34, 69, (240, 180, 50, 255)), (66, 69, (240, 180, 50, 255)), (50, 58, OU), (50, 47, (240, 180, 50, 255)), (50, 36, OU))]; d.pol(BR, *estrela(74, 24, 14, 4, .3))
def Fruta(d): d.el(AZ, 50, 58, 30); d.arco((60, 130, 220, 255), 6, 50, 58, 17, 0, 250); d.lin(MA, 6, (50, 30), (54, 14)); d.pol(VD, (54, 22), (78, 12), (70, 30))
def Pachinko(d):
    d.ret(BR, 12, 28, 88, 74, 8)
    for x in (27, 50, 73):
        d.ret(ES, x - 9, 36, x + 9, 66, 3); d.lin(OU, 5, (x - 4, 43), (x + 5, 43), (x - 1, 59))
def ShadowTwin(d): d.el(ES, 64, 34, 14); d.pol(ES, (42, 84), (48, 52), (80, 52), (88, 84)); d.el(BR, 40, 32, 14); d.pol(BR, (14, 84), (22, 50), (58, 50), (66, 84))
def SealedRuins(d): d.ret(BR, 16, 18, 84, 28, 2); d.ret(BR, 22, 28, 35, 84); d.ret(BR, 65, 28, 78, 84); d.ret(OU, 40, 48, 60, 66, 3); d.arco(OU, 5, 50, 48, 7, 180, 360); d.el(ES, 50, 57, 3.5)
def SleepyCat(d): d.pol(BR, (20, 48), (22, 16), (42, 32), (58, 32), (78, 16), (80, 48)); d.el(BR, 50, 56, 31, 27); d.arco(ES, 4, 37, 52, 7, 20, 160); d.arco(ES, 4, 63, 52, 7, 20, 160); d.pol(VM, (45, 63), (55, 63), (50, 69))
def HealingBerry(d): d.el(VM, 35, 62, 20); d.el(VM, 65, 62, 20); d.pol(VD, (50, 40), (22, 30), (48, 14), (78, 28)); d.ret(BR, 46, 50, 54, 76); d.ret(BR, 37, 59, 63, 67)
def CursedChest(d): bau(d, (120, 70, 170, 255), VM); d.el(BR, 50, 34, 17, 15); d.ret(BR, 41, 42, 59, 54, 2); d.el(ES, 43, 35, 4.5); d.el(ES, 57, 35, 4.5); d.ret(ES, 48, 46, 52, 54)
def BeastCage(d):
    d.arco(BR, 7, 50, 46, 32, 180, 360); d.ret(BR, 14, 44, 86, 51, 2); d.ret(BR, 14, 78, 86, 86, 2)
    d.el(OU, 41, 64, 4.5); d.el(OU, 59, 64, 4.5)
    for x in (18, 34, 50, 66, 82): d.lin(BR, 5, (x, 46 if x in (18, 82) else 24), (x, 82))
def SpringMushroom(d): d.ret(BR, 38, 50, 62, 86, 8); d.pol(VM, *[(50 + 38 * math.cos(math.radians(t)), 54 + 38 * math.sin(math.radians(t))) for t in range(180, 361, 6)]); d.el(BR, 36, 38, 6); d.el(BR, 62, 34, 7); d.el(BR, 50, 22, 4)
def TradeMirror(d): d.el(OU, 50, 42, 27, 33); d.el(AZ, 50, 42, 20, 26); d.lin(BR, 5, (42, 42), (54, 26)); d.lin(BR, 5, (48, 52), (60, 36)); d.ret(OU, 45, 74, 55, 90, 3)
def ChakraStone(d): d.pol(AZ, (50, 8), (70, 34), (62, 86), (38, 86), (30, 34)); d.pol(BR, (50, 8), (50, 86), (38, 86), (30, 34)); d.pol(AZ, (18, 50), (28, 62), (24, 86), (12, 84)); d.pol(AZ, (82, 50), (72, 62), (76, 86), (88, 84))
def ForgetfulMonk(d): d.el((255, 214, 176, 255), 50, 40, 22); d.pol(OU, (14, 36), (50, 6), (86, 36)); d.pol(BR, (18, 90), (30, 62), (70, 62), (82, 90)); d.lin(VM, 5, (36, 64), (50, 82), (64, 64))
def Seta(d): d.pol(BR, (50, 8), (84, 88), (50, 70), (16, 88))
ORDEM = [Altar, Portal, Mercador, Bau, BauGratis, CursedAltar, WarDrum, GoldVein, ChallengeTotem, GreedShrine, Fruta, Pachinko, ShadowTwin, SealedRuins, SleepyCat, HealingBerry, CursedChest, BeastCage, SpringMushroom, TradeMirror, ChakraStone, ForgetfulMonk, Seta]
folha = Image.new('RGBA', (6 * C, 4 * C), (0, 0, 0, 0))
for i, f in enumerate(ORDEM):
    im = Image.new('RGBA', (C * S, C * S), (0, 0, 0, 0)); f(D(ImageDraw.Draw(im)))
    im = im.resize((C, C), Image.LANCZOS)
    m = im.getchannel('A').filter(ImageFilter.MaxFilter(11 if f is Seta else 7)).filter(ImageFilter.GaussianBlur(.8))   # contorno escuro
    c = Image.new('RGBA', (C, C), (28, 24, 44, 255)); c.putalpha(m); c.alpha_composite(im)
    folha.paste(c, ((i % 6) * C, (i // 6) * C))
folha.save(os.path.join(B, 'imagens', 'icones_mapa.png'), optimize=True)
