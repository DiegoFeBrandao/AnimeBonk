# Magoro, Lord of the Endless War — chefe da Fase 1

Fase Final, Vale do Fim (`ValeDoFim`). **Status (2026-12-28):** 3ª versão, com visual próprio; aguardando os modelos do Diego. Nada feito no Studio. 
Ideia de partida: lenda da guerra entre clãs que vira um deus (linha do Madara). Visual original do jogo: não voltar ao desenho do personagem da referência (o Claude Design recusa).

## Golpes
Vida 3000 / 5000, velocidade 6. É o chefe final da Fase 1: o mais imponente de todos. Os 3 primeiros da fase 1 vêm da planilha; **os outros são proposta minha, ajustar no teste.** Entre parênteses: aviso / dano.
Pedido do Diego: a transformação muda as skills; só uma é reaproveitada, evoluída. Regras de luta em `combate.md`.

| Fase 1 | Clipe | Área |
|---|---|---|
| Lança de energia | `WarLance` | linha reta (1,0 s / 40) |
| Terremoto | `Earthquake` | anéis em volta (2,0 s / 30) |
| Teleporte | `Flicker` | círculo no destino + 3 marcas (1,5 s / 25) |
| **Seis Estandartes** (assinatura) | `SixBanners` | 6 bandeiras caem em círculos, e depois linhas de fogo ligam uma à outra (2,0 s e 3,4 s / 50) |

| Fase 2 | Clipe | Área |
|---|---|---|
| Tremor Divino | `GodQuake` | evolução do terremoto: anel + rachaduras de fogo que ficam no chão (2,0 s / 35) |
| Gancho de Corrente | `ChainHook` | NOVO: linha longa que puxa o jogador; logo depois vem o machado na frente (1,0 s e 2,0 s / 20 e 45) |
| Martelo do Trovão | `ThunderHammer` | NOVO: salta e cai no jogador, com anel depois do impacto (1,6 s e 2,1 s / 45) |
| Roda de Lâminas | `BladeWheel` | NOVO: 4 setores giram como hélice; seguir o vão entre eles (1,2, 1,8, 2,4 e 3,0 s / 30) |
| **A Última Guerra** (assinatura) | `LastWar` | chuva de lanças em faixas, 4 ondas; a faixa segura muda de lugar a cada onda (2,5, 3,5, 4,5 e 5,5 s / 60) |

Nas duas fases, com movimentos diferentes: `Combo` (3 golpes na fase 1; 4 na fase 2; o último atrasado), `Delayed` (arma, congela, acerta) e
`Exposed` (2 s de brecha).

## Transformação (6 s; começa quando a vida da fase 1 acaba; chefe invulnerável)
| Tempo | Clipe | O que acontece | Efeitos (feitos no Roblox) |
|---|---|---|---|
| 0,0–0,8 s | `Transform` | Leva o golpe final e a alabarda se parte; ele olha os pedaços e começa a gargalhar. | Som de metal quebrando. |
| 0,8–1,6 s | `Transform` | Finca as duas metades no chão, abre os braços, e as bandeiras pegam fogo dourado uma por uma. | Fogo dourado sobe das bandeiras. |
| 1,6–2,3 s | `Transform` | A armadura se solta em placas, a tatuagem de tigre brilha, e ele sobe no ar de peito aberto. | O céu fica cor de brasa; tambores de guerra tocam. |
| 2,3–3,0 s | `Transform` | Cruza os braços, fecha os olhos e desce reto pelo chão, em chamas, até sumir. | Uma coluna de fogo esconde a troca; os tambores param. |
| 3,0–3,6 s | `Emerge` | Totalmente escondido debaixo do chão. | Silêncio e brasas no ar. |
| 3,6–4,4 s | `Emerge` | As seis mãos saem uma a uma em volta, no ritmo de tambores, e se apoiam no chão. | Uma batida de tambor por mão. |
| 4,4–5,0 s | `Emerge` | Empurra e ergue o corpo inteiro para fora de uma vez. | Pedras e fogo voam. |
| 5,0–5,6 s | `Emerge` | As armas aparecem em cada mão, a roda de fogo acende atrás e ele gargalha para o céu. | Roda de fogo explode em anel dourado; câmera treme. |
| 5,6–6,0 s | `Emerge` | Assenta exatamente na primeira pose do Idle. | A vida da fase 2 enche. |

---

## Prompt 1 — fase 1 (conversa nova no Claude Design, com o Forgetful_Monk anexado)

```
Crie um personagem 3D original para o meu jogo de Roblox, um chefe com tema de anime ninja: "Magoro, Lord of the Endless War". Nome do arquivo: Magoro_Fase1.

ESTILO
- Blocky, estilo avatar R6 do Roblox, igual ao Forgetful_Monk anexado: cabeça, tronco, 2 braços e 2 pernas em blocos
  retangulares, cores chapadas em textura-paleta, detalhes como peças de geometria (não pintados).
- Jogo para todas as idades: sem sangue e sem violência gráfica. Golpes de fantasia, com poses exageradas.

QUEM É
General ninja que venceu seis clãs e guarda a bandeira de cada um nas costas. A guerra acabou há décadas; ele se recusa a parar.

VISUAL
- Veterano enorme, cerca de 3,3 m, uns 60 anos, peito largo. Pele queimada de sol, cabelo grisalho raspado dos lados com coque alto, barba trançada com anéis de ouro, cicatriz atravessando o nariz. Olhos verdes e sorriso de quem gosta de lutar.
- Armadura de laca preta (#1A1A1F) com ouro envelhecido (#C59A3A) e cordões verde-jade (#2E8B74), um ombro de fora com tatuagem de tigre, pele de tigre branco na cintura.
- SEIS BANDEIRAS DE GUERRA rasgadas presas nas costas, abertas em leque, cada uma de uma cor e com um desenho geométrico próprio.
- Alabarda gigante de duas mãos, lâmina larga dourada com dentes e um cordão jade no cabo.

LUTA (o combate é difícil e baseado em ler o corpo do chefe e desviar na hora certa; vale para TODOS os ataques)
- Cada ataque tem uma preparação com silhueta própria: só de olhar a pose, de longe e de cima, dá para saber qual golpe vem.
- Preparação lenta e clara, golpe muito rápido (no máximo 0,15 s da pose armada até o impacto) e recuperação pesada depois
  (0,4 s ou mais), em que ele ainda não consegue agir.
- Os segundos de impacto indicados abaixo são exatos: o jogo usa esses tempos para acertar o jogador.
- O corpo inteiro participa do golpe: pés, quadril, tronco e só então o braço. Nada de mexer só o braço.

ANIMAÇÕES (um clipe separado e nomeado para cada)
- Idle (loop, 3 s): alabarda apoiada no chão, bandeiras ao vento, peito cheio.
- Walk (loop, cerca de 1,1 s): marcha pesada de general, alabarda no ombro.
- Hit (0,4 s): o tronco recua com o golpe e volta.
- WarLance (1,6 s, impacto em 1,0 s): gira a alabarda, recua o braço e estoca, lançando a energia em 1,0 s.
- Earthquake (2,7 s, impacto em 2,0 s): ergue a alabarda com as duas mãos, segura no alto e racha o chão em 2,0 s.
- Flicker (2,2 s, impacto em 1,5 s): se enrola numa bandeira e afunda (0 a 0,4 s), fica oculto, e sai girando a alabarda em 1,5 s.
- SixBanners (4,4 s, impactos em 2,0 s e 3,4 s), ATAQUE DE ASSINATURA: arranca as seis bandeiras das costas num gesto só, joga para o alto e baixa o braço em 2,0 s; bate a alabarda no chão em 3,4 s; as bandeiras voltam às costas.
- Combo (3,0 s, impactos em 0,8 s, 1,4 s e 2,3 s): corte da direita (0,8 s), pancada com o cabo (1,4 s), gira a alabarda acima da cabeça, segura, e desce com tudo (2,3 s). A pausa antes do último golpe tem que enganar quem desvia cedo.
- Delayed (2,4 s, impacto em 1,8 s): apoia a alabarda no ombro e chama o jogador com a mão, rindo; para; o corte sai em 1,8 s.
- Exposed (2,0 s), a brecha para o jogador bater: se apoia na alabarda, um joelho no chão, rindo sem fôlego. Volta à pose do Idle no fim.
- Transform (3,0 s, não é loop), a cena mais importante:
  0,0 a 0,8 s: leva o golpe final e a alabarda se parte; ele olha os pedaços e começa a gargalhar.
  0,8 a 1,6 s: finca as duas metades no chão, abre os braços, e as bandeiras pegam fogo dourado uma por uma.
  1,6 a 2,3 s: a armadura se solta em placas, a tatuagem de tigre brilha, e ele sobe no ar de peito aberto.
  2,3 a 3,0 s: cruza os braços, fecha os olhos e desce reto pelo chão, em chamas, até sumir.

OSSOS
Root, Body (filho do Root), Torso, ChestPlate, Head, Beard, Arm_L, Arm_R, Hand_L, Hand_R, Shoulder_L, Leg_L, Leg_R, Pelt, Halberd, HalberdBlade e Banner_01 a Banner_06. As bandeiras, a placa do peito e a lâmina precisam se soltar.

REGRAS TÉCNICAS (se alguma não for possível, me avise qual e por quê, em vez de adaptar em silêncio)
- GLB com textura embutida: um Magoro_Fase1_Base.glb (malha + esqueleto em repouso) e um Magoro_Fase1_<Animacao>.glb por animação.
- Até 6.000 triângulos. Malhas fechadas, com volume, normais para fora. Todas as cores em textura (não só cor de material).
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
Agora crie a segunda forma do mesmo chefe: o deus da guerra: um colosso de seis braços feito de laca preta e fogo dourado, com a arma de cada clã que ele venceu. Nome do arquivo: Magoro_Fase2.
Siga o mesmo estilo e TODAS as regras técnicas do Magoro_Fase1 (mude só o limite: até 12.000 triângulos).

VISUAL
- Gigante divino, cerca de 6 m, corpo de laca preta (#1A1A1F) com veias de ouro derretido (#F0B93A). Ainda é o mesmo homem: coque, barba trançada (agora de fogo dourado) e a cicatriz.
- SEIS BRAÇOS, cada um com uma arma e um pano da cor de uma das bandeiras: martelo, corrente com gancho, espada larga, lança, machado e escudo.
- Dois rostos de tigre em metal dourado nos ombros. Tatuagem de tigre acesa em jade no peito.
- Atrás dele, uma roda de fogo com as seis bandeiras como raios. Pele de tigre branco na cintura.

LUTA
- Valem as mesmas regras de LUTA da fase 1, com mais peso e força. Os golpes desta fase são NOVOS: não reaproveite as animações
  da fase 1.

ANIMAÇÕES
- Idle (loop, cerca de 3 s): os seis braços se movem como ondas, a roda de fogo girando devagar.
- Walk (loop, cerca de 1,2 s): passos que fazem o chão tremer, braços armados em guarda.
- Hit (0,4 s): a cabeça recua e volta.
- GodQuake (2,7 s, impacto em 2,0 s): ergue os seis braços juntos e bate todas as armas no chão.
- ChainHook (2,7 s, impactos em 1,0 s e 2,0 s): lança a corrente com o braço de baixo, puxa com o corpo todo, e desce o machado em 2,0 s.
- ThunderHammer (3,0 s, impactos em 1,6 s e 2,1 s): agacha, salta alto com o martelo, cai batendo em 1,6 s, e o escudo bate no chão em 2,1 s.
- BladeWheel (3,8 s, impactos em 1,2 s, 1,8 s, 2,4 s e 3,0 s): abre os seis braços e gira o tronco, um quarto de volta a cada golpe.
- LastWar (6,5 s, impactos em 2,5 s, 3,5 s, 4,5 s e 5,5 s), ATAQUE DE ASSINATURA: ergue as seis armas ao céu e ruge (0 a 2,0 s); baixa um par de braços a cada onda, e na última baixa todos juntos.
- Combo (3,5 s, impactos em 0,8 s, 1,3 s, 1,8 s e 2,8 s): espada (0,8 s), lança (1,3 s), escudada (1,8 s), ergue martelo e machado juntos, segura, e desce com os dois (2,8 s). A pausa antes do último golpe tem que enganar quem desvia cedo.
- Delayed (2,6 s, impacto em 2,0 s): os seis braços se armam para trás e a roda de fogo para de girar; tudo congela; ataca com todos em 2,0 s.
- Exposed (2,0 s), a brecha para o jogador bater: a roda de fogo apaga e os braços caem pesados; ele se apoia nas armas, de joelhos; a roda acende no fim. Volta à pose do Idle no fim.
- Death (2,5 s, não é loop): se ergue, cambaleia e desaba; termina caído no chão.
- Emerge (3,0 s, não é loop), a continuação do Transform da fase 1:
  0,0 a 0,6 s: totalmente escondido debaixo do chão.
  0,6 a 1,4 s: as seis mãos saem uma a uma em volta, no ritmo de tambores, e se apoiam no chão.
  1,4 a 2,0 s: empurra e ergue o corpo inteiro para fora de uma vez.
  2,0 a 2,6 s: as armas aparecem em cada mão, a roda de fogo acende atrás e ele gargalha para o céu.
  2,6 a 3,0 s: assenta exatamente na primeira pose do Idle.

OSSOS
Root, Body (filho do Root), Hips, Torso, Head, Beard, seis braços com 2 ossos cada (Arm_01 a Arm_06), Hammer, Chain_01 a Chain_03, Sword, Spear, Axe, Shield, FireWheel, Leg_L, Leg_R, Foot_L, Foot_R e Pelt.
```
