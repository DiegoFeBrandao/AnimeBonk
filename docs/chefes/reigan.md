# Reigan, Voice of the Six — chefe da Fase 1

Mapa 4, Esconderijo da Akatsuki (`EsconderijoAkatsuki`). **Status (2026-12-28):** 3ª versão, com visual próprio; aguardando os modelos do Diego. Nada feito no Studio. 
Ideia de partida: líder que controla a gravidade e comanda seis corpos (linha do Pain). Visual original do jogo: não voltar ao desenho do personagem da referência (o Claude Design recusa).

## Golpes
Vida 1600 / 2600, velocidade 4. Os 3 primeiros da fase 1 vêm da planilha; **os outros são proposta minha, ajustar no teste.** Entre parênteses: aviso / dano.
Pedido do Diego: a transformação muda as skills; só uma é reaproveitada, evoluída. Regras de luta em `combate.md`.

| Fase 1 | Clipe | Área |
|---|---|---|
| Puxão gravitacional | `GravityPull` | círculo grande que puxa ao centro (1,5 s / 10) |
| Empurrão | `GravityPush` | anel que empurra (1,5 s / 15) |
| Disparo de máscaras | `MaskShot` | 2 linhas (1,0 s / 20) |
| **Peso do Céu** (assinatura) | `HeavensWeight` | arena em xadrez: metade das casas esmaga, depois a outra metade (2,4 s e 3,4 s / 35) |

| Fase 2 | Clipe | Área |
|---|---|---|
| Gravidade Zero | `ZeroGravity` | evolução do puxão: puxa de mais longe e ergue quem ficar no centro por 1 s (1,5 s / 15) |
| Fúria | `MaskOfRage` | NOVO: a Raiva atravessa a arena em linha larga e volta (1,0 e 2,0 s / 30) |
| Lamento | `MaskOfSorrow` | NOVO: 6 lágrimas caem em círculos e deixam poças que atrasam (1,2 s / 15) |
| Dança | `MaskOfJoy` | NOVO: 3 giros em volta, cada um com anel maior que o anterior (0,9, 1,5 e 2,1 s / 20) |
| **Seis Vereditos** (assinatura) | `SixVerdicts` | a arena vira um relógio de 6 fatias; cada máscara acerta a sua, em ordem, e as duas últimas juntas (de 2,0 a 4,5 s / 45) |

Nas duas fases, com movimentos diferentes: `Combo` (3 golpes na fase 1; 4 na fase 2; o último atrasado), `Delayed` (arma, congela, acerta) e
`Exposed` (2 s de brecha).

## Transformação (6 s; começa quando a vida da fase 1 acaba; chefe invulnerável)
| Tempo | Clipe | O que acontece | Efeitos (feitos no Roblox) |
|---|---|---|---|
| 0,0–0,8 s | `Transform` | Leva um golpe, a maquiagem borra e ele congela, ofendido. | As luzes da arena diminuem. |
| 0,8–1,6 s | `Transform` | Coloca as máscaras no rosto uma depois da outra, e o corpo muda de pose a cada emoção. | A cor da luz muda com cada máscara. |
| 1,6–2,3 s | `Transform` | Arranca todas de uma vez, joga para o alto e abre os braços; elas ficam paradas no ar. | As gotas de chuva param no ar. |
| 2,3–3,0 s | `Transform` | Faz a reverência final de teatro e afunda reto no chão até sumir. | Uma cortina de chuva fecha e esconde a troca; silêncio. |
| 3,0–3,6 s | `Emerge` | Todos escondidos debaixo do chão. | Só o som da chuva. |
| 3,6–4,4 s | `Emerge` | Os seis sobem um a um, já na pose da sua emoção. | Um foco de luz da cor da máscara a cada ator. |
| 4,4–5,0 s | `Emerge` | Reigan sobe no meio e continua até flutuar acima deles. | A chuva se abre como cortina. |
| 5,0–5,6 s | `Emerge` | Ele estica os dedos, os fios de luz ligam em cada ator, e os seis se armam de uma vez. | Onda violeta em anel; câmera treme. |
| 5,6–6,0 s | `Emerge` | Assentam exatamente na primeira pose do Idle. | A vida da fase 2 enche. |

---

## Prompt 1 — fase 1 (conversa nova no Claude Design, com o Forgetful_Monk anexado)

```
Crie um personagem 3D original para o meu jogo de Roblox, um chefe com tema de anime ninja: "Reigan, Voice of the Six". Nome do arquivo: Reigan_Fase1.

ESTILO
- Blocky, estilo avatar R6 do Roblox, igual ao Forgetful_Monk anexado: cabeça, tronco, 2 braços e 2 pernas em blocos
  retangulares, cores chapadas em textura-paleta, detalhes como peças de geometria (não pintados).
- Jogo para todas as idades: sem sangue e sem violência gráfica. Golpes de fantasia, com poses exageradas.

QUEM É
Ator de teatro que virou mestre ninja. Fala por seis máscaras, uma para cada emoção, e dobra a gravidade como quem mexe no palco.

VISUAL
- Homem alto e elegante, cerca de 3 m, postura de ator. Pele oliva, cabelo verde-escuro liso (#1F3B33) até os ombros, metade preso num coque com um pente dourado. Olhos cor de mel, risco de maquiagem vermelha embaixo de cada um.
- Quimono de teatro branco e violeta (#6B3FA0), com um ombro só coberto, mangas muito compridas e faixa dourada larga com laço grande nas costas.
- SEIS MÁSCARAS DE TEATRO flutuando em círculo atrás dele, bem diferentes: raiva (vermelha), tristeza (azul), alegria (amarela), medo (roxa), calma (branca) e orgulho (dourada).
- Colar comprido de contas de pedra que flutuam sem encostar no corpo. Leque fechado na mão direita, usado como bastão.

LUTA (o combate é difícil e baseado em ler o corpo do chefe e desviar na hora certa; vale para TODOS os ataques)
- Cada ataque tem uma preparação com silhueta própria: só de olhar a pose, de longe e de cima, dá para saber qual golpe vem.
- Preparação lenta e clara, golpe muito rápido (no máximo 0,15 s da pose armada até o impacto) e recuperação pesada depois
  (0,4 s ou mais), em que ele ainda não consegue agir.
- Os segundos de impacto indicados abaixo são exatos: o jogo usa esses tempos para acertar o jogador.
- O corpo inteiro participa do golpe: pés, quadril, tronco e só então o braço. Nada de mexer só o braço.

ANIMAÇÕES (um clipe separado e nomeado para cada)
- Idle (loop, 3 s): pose de teatro, manga balançando, máscaras girando devagar atrás dele.
- Walk (loop, cerca de 1,1 s): desliza com passinhos curtos de palco, tronco imóvel.
- Hit (0,4 s): o tronco recua com o golpe e volta.
- GravityPull (2,1 s, impacto em 1,5 s): enrola a manga no braço, girando, e puxa com força para si em 1,5 s.
- GravityPush (2,1 s, impacto em 1,5 s): gira uma volta com as mangas abertas e para batendo o pé no chão em 1,5 s.
- MaskShot (1,6 s, impacto em 1,0 s): aponta o leque; duas máscaras vão para a frente e disparam, com recuo.
- HeavensWeight (4,2 s, impactos em 2,4 s e 3,4 s), ATAQUE DE ASSINATURA: ergue os braços devagar, contas e máscaras subindo com ele (0 a 2,0 s); baixa a mão direita em 2,4 s e a esquerda em 3,4 s, como quem fecha uma cortina.
- Combo (3,0 s, impactos em 0,8 s, 1,4 s e 2,3 s): golpe com o leque fechado (0,8 s), chicotada com a manga (1,4 s), abre o leque no alto, segura, e bate para baixo (2,3 s). A pausa antes do último golpe tem que enganar quem desvia cedo.
- Delayed (2,4 s, impacto em 1,8 s): faz pose de estátua com o leque aberto na frente do rosto, e para; fecha o leque com um estalo em 1,8 s.
- Exposed (2,0 s), a brecha para o jogador bater: as máscaras caem no chão; ele cobre o rosto com a manga, de joelhos. Volta à pose do Idle no fim.
- Transform (3,0 s, não é loop), a cena mais importante:
  0,0 a 0,8 s: leva um golpe, a maquiagem borra e ele congela, ofendido.
  0,8 a 1,6 s: coloca as máscaras no rosto uma depois da outra, e o corpo muda de pose a cada emoção.
  1,6 a 2,3 s: arranca todas de uma vez, joga para o alto e abre os braços; elas ficam paradas no ar.
  2,3 a 3,0 s: faz a reverência final de teatro e afunda reto no chão até sumir.

OSSOS
Root, Body (filho do Root), Torso, Head, Hair, Arm_L, Arm_R, Sleeve_L (2 ossos), Sleeve_R (2 ossos), Leg_L, Leg_R, Bow, Beads, Fan e Mask_01 a Mask_06.

REGRAS TÉCNICAS (se alguma não for possível, me avise qual e por quê, em vez de adaptar em silêncio)
- GLB com textura embutida: um Reigan_Fase1_Base.glb (malha + esqueleto em repouso) e um Reigan_Fase1_<Animacao>.glb por animação.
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
Agora crie a segunda forma do mesmo chefe: a trupe inteira: cada máscara ganhou um corpo próprio, com o ator flutuando no centro, tudo num único modelo. Nome do arquivo: Reigan_Fase2.
Siga o mesmo estilo e TODAS as regras técnicas do Reigan_Fase1 (mude só o limite: até 12.000 triângulos).

VISUAL
- SEIS ATORES DE PEDRA ESCURA (#2C2A38) com rachaduras de luz violeta, cada um com uma das máscaras e um traje da cor dela. Conjunto com cerca de 7 m de largura.
- Raiva: gigante largo, punhos enormes. Tristeza: comprida e curvada, mangas até o chão. Alegria: baixinho em pose de dança. Medo: magro, com quatro braços. Calma: sentada, flutuando. Orgulho: alta, com coroa e lança.
- No centro e no alto, a 2 m do chão, Reigan com o quimono aberto no ar, sem máscara, com fios de luz violeta saindo dos dedos até cada ator.
- Cada corpo com silhueta bem diferente, para reconhecer de longe.

LUTA
- Valem as mesmas regras de LUTA da fase 1, com mais peso e força. Os golpes desta fase são NOVOS: não reaproveite as animações
  da fase 1.

ANIMAÇÕES
- Idle (loop, cerca de 3 s): Reigan sobe e desce no ar mexendo os dedos; cada ator respira do seu jeito.
- Walk (loop, cerca de 1,2 s): ele desliza no ar e os seis avançam em formação, cada um com seu andar.
- Hit (0,4 s): a cabeça recua e volta.
- ZeroGravity (2,1 s, impacto em 1,5 s): ele fecha as mãos e os seis se inclinam para dentro ao mesmo tempo.
- MaskOfRage (2,8 s, impactos em 1,0 s e 2,0 s): a Raiva dá um passo à frente e soca o chão com a direita e depois com a esquerda; os outros recuam.
- MaskOfSorrow (2,0 s, impacto em 1,2 s): a Tristeza ergue as mangas ao céu e as deixa cair, chorando.
- MaskOfJoy (2,8 s, impactos em 0,9 s, 1,5 s e 2,1 s): a Alegria pula para a frente e gira três vezes, cada volta mais aberta.
- SixVerdicts (5,5 s, impactos em 2,0 s, 2,6 s, 3,2 s, 3,8 s e 4,5 s), ATAQUE DE ASSINATURA: os seis se viram para fora, em círculo; cada um bate o pé e aponta na sua vez; os dois últimos batem juntos com Reigan fechando as mãos.
- Combo (3,5 s, impactos em 0,8 s, 1,3 s, 1,8 s e 2,8 s): a Alegria chuta (0,8 s), o Medo golpeia com os quatro braços (1,3 s), o Orgulho estoca com a lança (1,8 s), todos param, e a Raiva cai de punho fechado (2,8 s). A pausa antes do último golpe tem que enganar quem desvia cedo.
- Delayed (2,6 s, impacto em 2,0 s): os seis apontam para o jogador ao mesmo tempo, e param em pose de teatro; atacam juntos em 2,0 s.
- Exposed (2,0 s), a brecha para o jogador bater: os fios se cortam e os seis caem como marionetes; Reigan desce, apoiado num joelho; os fios voltam no fim. Volta à pose do Idle no fim.
- Death (2,5 s, não é loop): se ergue, cambaleia e desaba; termina caído no chão.
- Emerge (3,0 s, não é loop), a continuação do Transform da fase 1:
  0,0 a 0,6 s: todos escondidos debaixo do chão.
  0,6 a 1,4 s: os seis sobem um a um, já na pose da sua emoção.
  1,4 a 2,0 s: Reigan sobe no meio e continua até flutuar acima deles.
  2,0 a 2,6 s: ele estica os dedos, os fios de luz ligam em cada ator, e os seis se armam de uma vez.
  2,6 a 3,0 s: assentam exatamente na primeira pose do Idle.

OSSOS
Root, Leader_Body, Leader_Torso, Leader_Head, Leader_Arm_L, Leader_Arm_R, Leader_Robe e, para cada ator (A1 a A6): Body, Torso, Head, Arm_L, Arm_R, Leg_L, Leg_R. O Medo tem mais 2 ossos de braço e o Orgulho tem Spear. Os ossos Body são filhos do Root.
```
