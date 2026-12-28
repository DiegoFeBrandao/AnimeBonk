# Dredge, the Fog Diver — chefe da Fase 1

Mapa 2, Terra das Ondas (`TerraDasOndas`). Id do chefe no jogo: `MergulhadorNevoa` (já existe, com modelo provisório de uma forma só).
**Status (2026-12-28):** o Diego já fez no Claude Design; falta enviar os arquivos. Feito antes do pedido de ataque de assinatura, então não tem esse clipe. Nada foi feito no Studio.
**Não usar no visual:** rosto enfaixado, espada gigante com furo ou recorte na lâmina, bandana de vila.

## História
Mergulhador que descia para buscar tesouros no fundo do canal. Um dia a coisa que vive lá embaixo subiu dentro do traje dele.

## Números e ataques (planilha `Bosses_AnimeBonk.xlsx`)
Vida 1400 / 2300, velocidade 5. Todo ataque tem aviso no chão e só acerta com a área cheia. Entre parênteses: aviso / dano.

| Ataque | Clipe | Fase 1 | Fase 2 |
|---|---|---|---|
| Golpe de cutelo | `CleaverSweep` | semicírculo na frente (1,2 s / 25) | semicírculo + linha longa de água (1,2 s / 35) |
| Névoa | `Fog` | círculo grande, reduz a visão por 3 s (1,5 s / 5) | círculo maior + clones de névoa (1,5 s / 10) |
| Investida | `Charge` | linha reta (1,0 s / 30) | duas linhas seguidas; o jogo repete o clipe (1,0 s / 35) |

## Transformação (6 s; começa quando a vida da fase 1 acaba)
| Tempo | Clipe | O que acontece | Efeitos (feitos no Roblox) |
|---|---|---|---|
| 0,0–0,8 s | `Transform` | Leva um golpe no capacete, cambaleia e finca o cutelo no chão para não cair. | Água jorra das juntas e forma uma poça que cresce no chão. |
| 0,8–1,6 s | `Transform` | Agarra o capacete com as duas mãos e se debate; algo empurra por dentro, e o peito e os ombros dão trancos. | Bolhas e luz turquesa piscando dentro do capacete. |
| 1,6–2,3 s | `Transform` | A janela do capacete se solta e voa; ele abre os braços e fica rígido, com a cabeça para o céu. | Jato de água sai da janela aberta; a névoa fecha em volta. |
| 2,3–3,0 s | `Transform` | O traje amolece, desaba de joelhos e afunda na própria poça até sumir. | Névoa cobre a poça e esconde a troca de modelo; silêncio. |
| 3,0–3,6 s | `Emerge` | Totalmente escondido debaixo do chão; só a antena com a lanterna sobe devagar, como isca. | Só a lanterna turquesa aparece na névoa. |
| 3,6–4,2 s | `Emerge` | A lanterna para, e a criatura irrompe de baixo com a boca escancarada. | Explosão de água, a névoa é empurrada para longe. |
| 4,2–4,9 s | `Emerge` | As garras batem no chão, uma de cada vez, e os tentáculos se espalham em volta. | Respingos em cada batida das garras. |
| 4,9–5,6 s | `Emerge` | Ergue o corpo inteiro e ruge, com as nadadeiras abertas. | Onda de água em anel, câmera treme. |
| 5,6–6,0 s | `Emerge` | Assenta exatamente na primeira pose do Idle. | A vida da fase 2 enche. |

Chefe invulnerável e sem atacar durante a cena. O impacto final empurra quem estiver perto, com aviso no chão e sem dano.
O que falta programar é o mesmo do `shirozu.md` (troca de modelo na virada de fase, Qa e botão no Admin).

---

## Prompt 1 — fase 1 (conversa nova no Claude Design)

```
Crie um personagem 3D original, chefe de um jogo Roblox: "Dredge, the Fog Diver". Nome do arquivo: Dredge_Fase1.

ESTILO
- Blocky, estilo avatar R6 do Roblox, igual ao Forgetful_Monk que você já fez: cabeça, tronco, 2 braços e 2 pernas em blocos
  retangulares, cores chapadas em textura-paleta, detalhes como peças de geometria (não pintados).
- Personagem original. NÃO use: rosto enfaixado, espada gigante com furo ou recorte na lâmina, bandana de vila.

QUEM É
Mergulhador que descia para buscar tesouros no fundo do canal. Um dia a coisa que vive lá embaixo subiu dentro do traje dele.

VISUAL
- Largo e pesado, cerca de 3 m de altura. Traje de mergulho antigo de lona verde-escura (#2F4A45) com placas e ombreiras de latão (#B8893B).
- Capacete redondo-quadrado de latão com uma janela frontal e duas laterais; lá dentro só água escura e dois olhos turquesa (#4FE0D0).
- Mangueira de ar cortada saindo do capacete, cinto com pesos de chumbo, botas enormes, cracas e algas nas juntas.
- Na mão direita, um cutelo gigante feito de meia âncora enferrujada, com um pedaço de corrente no cabo.

ANIMAÇÕES (um clipe separado e nomeado para cada)
- Idle (loop, 2 a 3 s): respiração pesada, ombros subindo, mangueira e corrente balançando.
- Walk (loop, cerca de 1,2 s): passos lentos e pesados, arrastando o cutelo.
- Hit (0,4 s): o capacete é jogado para trás e volta.
- CleaverSweep (1,9 s, impacto em 1,2 s): puxa o cutelo para trás com as duas mãos e gira num arco largo na frente.
- Fog (2,1 s, impacto em 1,5 s): se curva, agarra o capacete e abre os braços, soltando a névoa em 1,5 s.
- Charge (1,8 s, impacto em 1,0 s): abaixa, cutelo na frente, treme de força e dispara em 1,0 s com o corpo inclinado.
- Transform (3,0 s, não é loop), a cena mais importante:
  0,0 a 0,8 s: leva um golpe no capacete, cambaleia e finca o cutelo no chão para não cair.
  0,8 a 1,6 s: agarra o capacete com as duas mãos e se debate; algo empurra por dentro, e o peito e os ombros dão trancos.
  1,6 a 2,3 s: a janela do capacete se solta e voa; ele abre os braços e fica rígido, com a cabeça para o céu.
  2,3 a 3,0 s: o traje amolece, desaba de joelhos e afunda na própria poça até sumir.

OSSOS
Root, Body (filho do Root; é ele que sobe e afunda), Torso, Head, Window, Arm_L, Arm_R, Leg_L, Leg_R, Cleaver, Hose_01 a Hose_03 e Chain. A janela e o cutelo precisam de osso próprio.

REGRAS TÉCNICAS (se alguma não for possível, me avise qual e por quê, em vez de adaptar em silêncio)
- GLB com textura embutida: um Dredge_Fase1_Base.glb (malha + esqueleto em repouso) e um Dredge_Fase1_<Animacao>.glb por animação.
- Até 5.000 triângulos. Malhas fechadas, com volume, normais para fora. Todas as cores em textura (não só cor de material).
- glTF puro: metros, eixo Y para cima, frente virada para +Z, pivô no chão, no centro. Transformações aplicadas.
- Toda animação em ossos, com keyframes gravados a 30 fps: sem IK, constraints nem shape keys. NÃO anime a escala dos ossos (o Roblox
  ignora): para sumir, mova o osso Body para baixo do chão.
- Osso Root sempre parado na origem. Ossos com rotação 0 e escala 1 no repouso (T-pose ou A-pose). Até 4 ossos por vértice.
- Loops perfeitos no Idle e no Walk. Todo clipe começa no tempo 0; todos, menos o Transform, começam e terminam na pose do Idle.
- Animações no lugar: quem desloca o chefe pelo mapa é o jogo.
- Não inclua partículas, brilhos, luzes nem câmeras: os efeitos serão feitos no Roblox. Entregue uma ficha .json de efeitos por
  clipe: o que aparece, cores em hex, tamanho em metros, de qual osso nasce, quando começa e quanto dura.
- Inclua um manifest.json: triângulos, tamanho em metros, lista de ossos e, por clipe, duração, se é loop e o segundo do impacto.
```

## Prompt 2 — fase 2 (colar na MESMA conversa, depois do prompt 1)

```
Agora crie a segunda forma do mesmo chefe: um monstro abissal que vivia dentro do traje de mergulho. Nome do arquivo: Dredge_Fase2.
Siga o mesmo estilo e TODAS as regras técnicas do Dredge_Fase1 (mude só o limite: até 8.000 triângulos).

ESTILO
- A mesma linguagem blocky do Forgetful_Monk: formas grossas e retangulares, cores chapadas. Nada liso nem realista.

VISUAL
- Criatura do fundo do mar, cerca de 5 m de altura, curvada, com corpo azul-petróleo (#123B46) e barriga clara (#7FB8AE).
- Cabeça larga de peixe abissal, boca enorme com dentes em blocos, uma antena com lanterna turquesa (#4FE0D0) na testa.
- Braços compridos com garras, nadadeiras rasgadas nas costas e, no lugar das pernas, seis tentáculos grossos.
- O traje ficou nele: capacete de latão quebrado como ombreira, lona rasgada na cintura e o cutelo de âncora preso num tentáculo. Tem que dar para ver que é o mesmo personagem.

ANIMAÇÕES
- Idle (loop, cerca de 3 s): corpo sobe e desce, tentáculos se mexendo, lanterna balançando com atraso.
- Walk (loop, cerca de 1,2 s): se arrasta com os tentáculos, garras apoiando no chão.
- Hit (0,4 s): a cabeça recua e volta.
- CleaverSweep (1,9 s, impacto em 1,2 s): o tentáculo ergue o cutelo e bate de cima para baixo com violência.
- Fog (2,1 s, impacto em 1,5 s): enche o peito, a lanterna treme, e abre a boca soltando a névoa.
- Charge (1,8 s, impacto em 1,0 s): recolhe os tentáculos e se lança para a frente de boca aberta.
- Death (2,5 s, não é loop): se ergue, se contorce e desaba; termina caído no chão.
- Emerge (3,0 s, não é loop), a continuação do Transform da fase 1:
  0,0 a 0,6 s: totalmente escondido debaixo do chão; só a antena com a lanterna sobe devagar, como isca.
  0,6 a 1,2 s: a lanterna para, e a criatura irrompe de baixo com a boca escancarada.
  1,2 a 1,9 s: as garras batem no chão, uma de cada vez, e os tentáculos se espalham em volta.
  1,9 a 2,6 s: ergue o corpo inteiro e ruge, com as nadadeiras abertas.
  2,6 a 3,0 s: assenta exatamente na primeira pose do Idle.

OSSOS
Root, Body (filho do Root), Torso, Head, Jaw, Lure_01 e Lure_02, Arm_L, Arm_R, Claw_L, Claw_R, Fin_L, Fin_R, seis tentáculos com 2 ossos cada e Cleaver.
```
