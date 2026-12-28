# Kurogiri, Butcher of the Mist — chefe da Fase 1

Mapa 2, Terra das Ondas (`TerraDasOndas`). **Status (2026-12-28):** 3ª versão, com visual próprio; aguardando os modelos do Diego. Nada feito no Studio. O Claude Design aceitou este visual em 2026-12-28.
Ideia de partida: espadachim da névoa com espada gigante (linha do Zabuza). Visual original do jogo: não voltar ao desenho do personagem da referência (o Claude Design recusa).

## Golpes
Vida 1400 / 2300, velocidade 5. Os 3 primeiros da fase 1 vêm da planilha; **os outros são proposta minha, ajustar no teste.** Entre parênteses: aviso / dano.
Pedido do Diego: a transformação muda as skills; só uma é reaproveitada, evoluída. Regras de luta em `combate.md`.

| Fase 1 | Clipe | Área |
|---|---|---|
| Golpe de espada gigante | `GiantSlash` | semicírculo na frente (1,2 s / 25) |
| Névoa | `HiddenMist` | círculo grande, reduz a visão por 3 s (1,5 s / 5) |
| Investida | `Charge` | linha reta (1,0 s / 30) |
| **Dragão de Água** (assinatura) | `WaterDragon` | linha muito larga atravessando a arena (2,5 s / 35) |

| Fase 2 | Clipe | Área |
|---|---|---|
| Maré Cortante | `TideSlash` | evolução do golpe de espada: semicírculo maior + onda em linha longa (1,2 s / 35) |
| Garras do Fundo | `AbyssClaws` | NOVO: 4 mãos de água saem do chão, uma perseguindo o jogador; prendem 1 s (1,2 s / 25) |
| Eco dos Sinos | `BellEcho` | NOVO: 3 anéis, um por badalada, com vão seguro entre eles (1,2, 1,8 e 2,4 s / 25) |
| Redemoinho | `Whirlpool` | NOVO: círculo grande que puxa para o centro e depois explode (1,5 s / 30) |
| **Maré do Oni** (assinatura) | `OniTide` | onda gigante cruza a arena inteira, com 2 vãos seguros; volta pelo outro lado com os vãos trocados (2,5 s e 4,2 s / 45) |

Nas duas fases, com movimentos diferentes: `Combo` (3 golpes na fase 1; 4 na fase 2; o último atrasado), `Delayed` (arma, congela, acerta) e
`Exposed` (2 s de brecha).

## Transformação (6 s; começa quando a vida da fase 1 acaba; chefe invulnerável)
| Tempo | Clipe | O que acontece | Efeitos (feitos no Roblox) |
|---|---|---|---|
| 0,0–0,8 s | `Transform` | Leva um golpe no rosto e a máscara de oni racha; ele a segura com as duas mãos, tentando manter fechada. | Luz azul vaza pela rachadura. |
| 0,8–1,6 s | `Transform` | A máscara treme cada vez mais, os ombros dão trancos, e ela se parte ao meio. | Os sininhos tocam sozinhos. |
| 1,6–2,3 s | `Transform` | Solta a espada, abre os braços e joga a cabeça para trás; o cabelo se solta e se levanta. | Coluna de névoa azul sai da máscara e forma um rosto. |
| 2,3–3,0 s | `Transform` | Afunda reto no chão, dentro da névoa, até sumir. | Névoa fecha tudo e esconde a troca; só dois olhos azuis ficam. |
| 3,0–3,6 s | `Emerge` | Totalmente escondido debaixo do chão. | Só os olhos azuis brilham na névoa. |
| 3,6–4,2 s | `Emerge` | Sobe devagar, de costas curvadas, com a espada arrastando. | Som de metal arrastando. |
| 4,2–4,9 s | `Emerge` | As garras do demônio saem das costas dele e agarram o chão dos dois lados. | Água respinga em cada garra. |
| 4,9–5,6 s | `Emerge` | O demônio se ergue inteiro, bate os sinos e os dois rugem juntos. | Onda de água em anel abre a névoa; câmera treme. |
| 5,6–6,0 s | `Emerge` | Gira a espada, apoia no ombro e assenta exatamente na primeira pose do Idle. | A vida da fase 2 enche. |

---

## Prompt 1 — fase 1 (conversa nova no Claude Design, com o Forgetful_Monk anexado)

```
Crie um personagem 3D original para o meu jogo de Roblox, um chefe com tema de anime ninja: "Kurogiri, Butcher of the Mist". Nome do arquivo: Kurogiri_Fase1.

ESTILO
- Blocky, estilo avatar R6 do Roblox, igual ao Forgetful_Monk anexado: cabeça, tronco, 2 braços e 2 pernas em blocos
  retangulares, cores chapadas em textura-paleta, detalhes como peças de geometria (não pintados).
- Jogo para todas as idades: sem sangue e sem violência gráfica. Golpes de fantasia, com poses exageradas.

QUEM É
Espadachim ninja da névoa. A máscara de oni que ele usa prende um demônio, e a cada luta ela racha mais um pouco.

VISUAL
- Ninja espadachim alto e forte, cerca de 3 m. Pele morena, cabelo cinza-azulado comprido, molhado, preso num rabo alto.
- Meia máscara de ferro em forma de boca de oni, com presas, cobrindo do nariz ao queixo. Olhos azul-claros.
- Haori azul-petróleo sem mangas, aberto, com estampa de ondas brancas na barra. Hakama preta larga, faixa de corda grossa na cintura com três sininhos, braçadeiras de ferro e sandálias de palha.
- Espada gigante própria: lâmina larga e curva em forma de onda quebrando, com a crista serrilhada em aço claro e uma corrente curta no cabo.

LUTA (o combate é difícil e baseado em ler o corpo do chefe e desviar na hora certa; vale para TODOS os ataques)
- Cada ataque tem uma preparação com silhueta própria: só de olhar a pose, de longe e de cima, dá para saber qual golpe vem.
- Preparação lenta e clara, golpe muito rápido (no máximo 0,15 s da pose armada até o impacto) e recuperação pesada depois
  (0,4 s ou mais), em que ele ainda não consegue agir.
- Os segundos de impacto indicados abaixo são exatos: o jogo usa esses tempos para acertar o jogador.
- O corpo inteiro participa do golpe: pés, quadril, tronco e só então o braço. Nada de mexer só o braço.

ANIMAÇÕES (um clipe separado e nomeado para cada)
- Idle (loop, 2 a 3 s): espada no ombro, respiração lenta, sininhos e rabo de cavalo balançando.
- Walk (loop, cerca de 1 s): anda pesado e confiante, arrastando a ponta da espada no chão.
- Hit (0,4 s): o tronco recua com o golpe e volta.
- GiantSlash (1,9 s, impacto em 1,2 s): tira a espada do ombro, leva toda para trás e corta num arco horizontal enorme.
- HiddenMist (2,1 s, impacto em 1,5 s): ergue uma mão para o alto, a outra na frente da máscara, e solta a névoa em 1,5 s.
- Charge (1,8 s, impacto em 1,0 s): abaixa com a espada atrás do corpo e dispara para a frente cortando.
- WaterDragon (3,3 s, impacto em 2,5 s), ATAQUE DE ASSINATURA: finca a espada no chão, faz gestos rápidos com as mãos na frente do peito (0,4 a 1,8 s), junta as palmas, segura, e empurra as duas para a frente em 2,5 s.
- Combo (3,0 s, impactos em 0,8 s, 1,4 s e 2,3 s): corte de cima para baixo (0,8 s), corte de volta subindo (1,4 s), gira a espada por cima da cabeça, segura, e crava com as duas mãos (2,3 s). A pausa antes do último golpe tem que enganar quem desvia cedo.
- Delayed (2,4 s, impacto em 1,8 s): ergue a espada com um braço só acima da cabeça, e para, encarando; só os sininhos tocam; desce em 1,8 s.
- Exposed (2,0 s), a brecha para o jogador bater: a espada crava no chão; ele se apoia nela, ofegante, com um joelho no chão e a mão na máscara. Volta à pose do Idle no fim.
- Transform (3,0 s, não é loop), a cena mais importante:
  0,0 a 0,8 s: leva um golpe no rosto e a máscara de oni racha; ele a segura com as duas mãos, tentando manter fechada.
  0,8 a 1,6 s: a máscara treme cada vez mais, os ombros dão trancos, e ela se parte ao meio.
  1,6 a 2,3 s: solta a espada, abre os braços e joga a cabeça para trás; o cabelo se solta e se levanta.
  2,3 a 3,0 s: afunda reto no chão, dentro da névoa, até sumir.

OSSOS
Root, Body (filho do Root; é ele que sobe e afunda), Torso, Head, Mask_L, Mask_R, Hair_01 a Hair_03, Arm_L, Arm_R, Hand_L, Hand_R, Leg_L, Leg_R, Haori_L, Haori_R, Bells e Sword. A espada e as metades da máscara precisam se soltar.

REGRAS TÉCNICAS (se alguma não for possível, me avise qual e por quê, em vez de adaptar em silêncio)
- GLB com textura embutida: um Kurogiri_Fase1_Base.glb (malha + esqueleto em repouso) e um Kurogiri_Fase1_<Animacao>.glb por animação.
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
Agora crie a segunda forma do mesmo chefe: o espadachim com o demônio da máscara solto, enorme, crescendo nas costas dele. Nome do arquivo: Kurogiri_Fase2.
Siga o mesmo estilo e TODAS as regras técnicas do Kurogiri_Fase1 (mude só o limite: até 9.000 triângulos).

VISUAL
- O mesmo homem, com cerca de 4 m, curvado como fera, cabelo solto e flutuando. Metade da máscara ainda presa no rosto; o outro olho brilha azul.
- Nas costas, o DEMÔNIO DE NÉVOA: tronco, dois braços com garras e cabeça com o mesmo rosto da máscara de oni, em placas grossas azul-escuras (#24507F) com bordas claras (#8FC4E8). Altura total de cerca de 6,5 m.
- Os três sininhos agora são enormes, pendurados no pescoço do demônio.
- Haori rasgado e a espada de onda coberta de lâminas de água.

LUTA
- Valem as mesmas regras de LUTA da fase 1, com mais peso e força. Os golpes desta fase são NOVOS: não reaproveite as animações
  da fase 1.

ANIMAÇÕES
- Idle (loop, cerca de 3 s): respira como fera, o demônio se move com atraso atrás dele.
- Walk (loop, cerca de 0,9 s): avança curvado, espada riscando o chão, garras do demônio abertas.
- Hit (0,4 s): a cabeça recua e volta.
- TideSlash (1,9 s, impacto em 1,2 s): ele e o demônio cortam juntos num arco enorme.
- AbyssClaws (2,0 s, impacto em 1,2 s): o demônio enfia os dois braços no chão até o ombro e os puxa para cima com força.
- BellEcho (3,0 s, impactos em 1,2 s, 1,8 s e 2,4 s): o demônio balança o pescoço e bate os sinos três vezes, uma para cada lado e a última para a frente.
- Whirlpool (2,4 s, impacto em 1,5 s): gira o corpo inteiro com a espada esticada, duas voltas, e para cravando no chão.
- OniTide (5,0 s, impactos em 2,5 s e 4,2 s), ATAQUE DE ASSINATURA: o demônio cresce, puxa o ar com os braços abertos (0 a 2,0 s), empurra tudo para a frente em 2,5 s; se vira por cima do ombro e puxa de volta em 4,2 s.
- Combo (3,5 s, impactos em 0,8 s, 1,3 s, 1,8 s e 2,8 s): corte horizontal (0,8 s), garra esquerda do demônio (1,3 s), garra direita (1,8 s), salta com a espada erguida, segura no ar, e crava no chão (2,8 s). A pausa antes do último golpe tem que enganar quem desvia cedo.
- Delayed (2,6 s, impacto em 2,0 s): leva a espada para trás e o demônio ergue as duas garras; tudo congela; desce junto em 2,0 s.
- Exposed (2,0 s), a brecha para o jogador bater: o demônio encolhe e ele cai de quatro, com a espada no chão; a névoa volta no fim. Volta à pose do Idle no fim.
- Death (2,5 s, não é loop): se ergue, cambaleia e desaba; termina caído no chão.
- Emerge (3,0 s, não é loop), a continuação do Transform da fase 1:
  0,0 a 0,6 s: totalmente escondido debaixo do chão.
  0,6 a 1,2 s: sobe devagar, de costas curvadas, com a espada arrastando.
  1,2 a 1,9 s: as garras do demônio saem das costas dele e agarram o chão dos dois lados.
  1,9 a 2,6 s: o demônio se ergue inteiro, bate os sinos e os dois rugem juntos.
  2,6 a 3,0 s: gira a espada, apoia no ombro e assenta exatamente na primeira pose do Idle.

OSSOS
Root, Body (filho do Root), Torso, Head, Hair_01 a Hair_03, Arm_L, Arm_R, Leg_L, Leg_R, Sword, Demon_Body, Demon_Head, Demon_Jaw, Demon_Arm_L, Demon_Arm_R, Demon_Claw_L, Demon_Claw_R e Bells.
```

## O que veio do Claude Design (2026-12-28, relato colado pelo Diego; arquivos ainda não recebidos)
- Impactos e regras de luta como no texto. Máscara nos ossos `Mask_01` e `Mask_02`; cabelo em `Hair_01` e `Hair_02`.
- O Walk não começa na pose do Idle: usar transição suave entre os dois no jogo.
- O demônio sobe do chão atrás do homem no `Emerge`, afunda até a metade no `Exposed` e inteiro no `Death`.
- O `Body` avança 1,6 m (fase 1) e 2,2 m (fase 2) no `Charge` e volta: descontar ao mover o chefe. Sobe 1,9 m no salto do `Combo`.
- **A fase 2 saiu do prompt antigo** (tem `Charge`, não tem as skills novas): pedir com o complemento abaixo.

## Complemento da fase 2 (colar na mesma conversa)

```
Ficou ótimo, pode manter tudo que você ajustou. Só a fase 2 precisa mudar: quero que a transformação traga golpes novos.
Mantenha modelo, Idle, Walk, Hit, Combo, Delayed, Exposed, Death e Emerge do Kurogiri_Fase2 como estão.

1. Renomeie GiantSlash para TideSlash (mesma animação).
2. Remova da fase 2 os clipes HiddenMist, Charge e WaterDragon. Eles continuam só na fase 1.
3. Acrescente três sinos grandes de bronze pendurados no pescoço do demônio, com um osso próprio chamado Bells, filho do pescoço ou
   da cabeça dele. Eles balançam de leve no Idle e no Walk.
4. Crie quatro clipes novos, com as mesmas regras de luta (pose armada legível, golpe rápido, recuperação de 0,4 s ou mais):
- AbyssClaws (2,0 s, impacto em 1,2 s): o demônio enfia os dois braços no chão e os puxa para cima com força.
- BellEcho (3,0 s, impactos em 1,2 s, 1,8 s e 2,4 s): o demônio balança o pescoço e bate os sinos três vezes, uma para cada lado e
  a última para a frente.
- Whirlpool (2,4 s, impacto em 1,5 s): o homem gira o corpo inteiro com a espada esticada, duas voltas, e para cravando no chão.
- OniTide (5,0 s, impactos em 2,5 s e 4,2 s), ATAQUE DE ASSINATURA: o demônio sobe o mais alto que dá e puxa o ar com os braços
  abertos (0 a 2,0 s), segura, empurra tudo para a frente em 2,5 s, e puxa de volta em 4,2 s.

Atualize o manifest.json e as fichas de efeitos da fase 2 com esses clipes.
```
