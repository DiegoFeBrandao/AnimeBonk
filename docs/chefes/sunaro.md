# Sunaro, Vessel of the Sand — chefe da Fase 1

Mapa 3, Vila da Areia (`VilaDaAreia`). **Status (2026-12-28):** 3ª versão, com visual próprio; aguardando os modelos do Diego. Nada feito no Studio. 
Ideia de partida: ninja da areia com uma fera selada (linha do Gaara). Visual original do jogo: não voltar ao desenho do personagem da referência (o Claude Design recusa).

## Golpes
Vida 1500 / 2500, velocidade 4. Os 3 primeiros da fase 1 vêm da planilha; **os outros são proposta minha, ajustar no teste.** Entre parênteses: aviso / dano.
Pedido do Diego: a transformação muda as skills; só uma é reaproveitada, evoluída. Regras de luta em `combate.md`.

| Fase 1 | Clipe | Área |
|---|---|---|
| Tsunami de areia | `SandTsunami` | faixa na frente (1,5 s / 25) |
| Armadura de areia | `SandArmor` | escudo que explode em volta (2,0 s / 20) |
| Chuva de areia | `SandRain` | 3 círculos no jogador (1,5 s / 12) |
| **Palmas do Deserto** (assinatura) | `DesertClap` | duas faixas largas vêm dos lados e se fecham no meio; seguro na frente ou atrás (2,5 s / 35) |

| Fase 2 | Clipe | Área |
|---|---|---|
| Tsunami Duplo | `TwinTsunami` | evolução do tsunami: duas faixas cruzadas em X (1,2 s / 30) |
| Mergulho na Areia | `DuneDive` | NOVO: some no chão e sai em 3 pontos seguidos, sempre onde o jogador está (1,2, 2,2 e 3,2 s / 30) |
| Rugido do Deserto | `DesertRoar` | NOVO: cone largo que empurra longe (1,3 s / 25) |
| Areia Movediça | `QuickSand` | NOVO: 3 poças que ficam no chão, prendem o passo e dão dano (1,5 s / 15) |
| **Olho da Tempestade** (assinatura) | `EyeOfTheStorm` | a arena inteira, menos um círculo seguro que muda de lugar 3 vezes (2,5, 3,9 e 5,3 s / 40) |

Nas duas fases, com movimentos diferentes: `Combo` (3 golpes na fase 1; 4 na fase 2; o último atrasado), `Delayed` (arma, congela, acerta) e
`Exposed` (2 s de brecha).

## Transformação (6 s; começa quando a vida da fase 1 acaba; chefe invulnerável)
| Tempo | Clipe | O que acontece | Efeitos (feitos no Roblox) |
|---|---|---|---|
| 0,0–0,8 s | `Transform` | Leva um golpe e um dos jarros racha; ele olha para o cinto, assustado. | Areia dourada escapa pela rachadura. |
| 0,8–1,6 s | `Transform` | Tenta segurar os jarros com as mãos, mas eles quebram um por um, no ritmo. | Uma cor de areia sai de cada jarro. |
| 1,6–2,3 s | `Transform` | Arranca o lenço do rosto, abre os braços e aceita, com um sorriso; as mãos gigantes o cobrem. | O vento muda; a areia da arena começa a girar. |
| 2,3–3,0 s | `Transform` | As mãos se fecham em volta dele e afundam juntas na areia até sumir. | Redemoinho cobre tudo e esconde a troca; silêncio. |
| 3,0–3,6 s | `Emerge` | Totalmente escondida debaixo da areia. | A areia da arena afunda. |
| 3,6–4,2 s | `Emerge` | Só as duas orelhas saem e giram, como se escutassem. | Dois rastros correm pela areia. |
| 4,2–4,9 s | `Emerge` | Salta para fora inteira, em arco, espalhando areia. | Chuva de areia. |
| 4,9–5,6 s | `Emerge` | Pousa, a juba explode em volta do pescoço, e ela uiva para o céu. | Tempestade de quatro cores em anel; câmera treme. |
| 5,6–6,0 s | `Emerge` | Abaixa a cabeça e assenta exatamente na primeira pose do Idle. | A vida da fase 2 enche. |

---

## Prompt 1 — fase 1 (conversa nova no Claude Design, com o Forgetful_Monk anexado)

```
Crie um personagem 3D original para o meu jogo de Roblox, um chefe com tema de anime ninja: "Sunaro, Vessel of the Sand". Nome do arquivo: Sunaro_Fase1.

ESTILO
- Blocky, estilo avatar R6 do Roblox, igual ao Forgetful_Monk anexado: cabeça, tronco, 2 braços e 2 pernas em blocos
  retangulares, cores chapadas em textura-paleta, detalhes como peças de geometria (não pintados).
- Jogo para todas as idades: sem sangue e sem violência gráfica. Golpes de fantasia, com poses exageradas.

QUEM É
Guardião nômade do deserto. Selou a tempestade viva que destruiu sua vila dentro de quatro jarros, e carrega os quatro no cinto.

VISUAL
- Homem adulto, esguio, cerca de 2,8 m. Pele bronzeada escura (#8A5634), olhos dourados, barba curta. Uma trança loira-areia comprida saindo do turbante.
- Turbante e lenço comprido azul-índigo (#2A3C7A) cobrindo a boca, com as pontas flutuando para trás.
- Túnica ocre curta (#C98F3C) com faixas cruzadas brancas, calça larga presa nas canelas, ombreira de bronze em um ombro só, tatuagens geométricas brancas nos braços.
- QUATRO JARROS de barro no cinto, cada um de uma cor, lacrados com corda e lacre de cera.
- DUAS MÃOS GIGANTES DE AREIA (#D9B06A) flutuando dos lados dele, com anéis de bronze nos dedos: elas lutam por ele e copiam seus gestos.

LUTA (o combate é difícil e baseado em ler o corpo do chefe e desviar na hora certa; vale para TODOS os ataques)
- Cada ataque tem uma preparação com silhueta própria: só de olhar a pose, de longe e de cima, dá para saber qual golpe vem.
- Preparação lenta e clara, golpe muito rápido (no máximo 0,15 s da pose armada até o impacto) e recuperação pesada depois
  (0,4 s ou mais), em que ele ainda não consegue agir.
- Os segundos de impacto indicados abaixo são exatos: o jogo usa esses tempos para acertar o jogador.
- O corpo inteiro participa do golpe: pés, quadril, tronco e só então o braço. Nada de mexer só o braço.

ANIMAÇÕES (um clipe separado e nomeado para cada)
- Idle (loop, 3 s): de pé, lenço ao vento, as mãos de areia abrem e fecham os dedos devagar.
- Walk (loop, cerca de 1 s): passos leves; as mãos de areia deslizam ao lado.
- Hit (0,4 s): o tronco recua com o golpe e volta.
- SandTsunami (2,2 s, impacto em 1,5 s): recua os dois braços e empurra; as mãos gigantes varrem a areia para a frente em 1,5 s.
- SandArmor (2,7 s, impacto em 2,0 s): as mãos gigantes se fecham em volta dele como uma concha; em 2,0 s abrem de uma vez.
- SandRain (2,1 s, impacto em 1,5 s): as mãos pegam um punhado do chão, jogam para o alto, e ele puxa para baixo em 1,5 s.
- DesertClap (3,2 s, impacto em 2,5 s), ATAQUE DE ASSINATURA: abre os braços devagar o máximo que dá, e as mãos gigantes se afastam (0 a 1,8 s); segura; bate palma com o corpo inteiro em 2,5 s.
- Combo (3,0 s, impactos em 0,8 s, 1,4 s e 2,3 s): soco com a mão gigante direita (0,8 s), soco com a esquerda (1,4 s), as duas se juntam em punho no alto, seguram, e martelam o chão (2,3 s). A pausa antes do último golpe tem que enganar quem desvia cedo.
- Delayed (2,4 s, impacto em 1,8 s): a mão gigante arma um peteleco, e para, com o dedo tremendo; dispara em 1,8 s.
- Exposed (2,0 s), a brecha para o jogador bater: as mãos de areia desmoronam; ele cai sobre um joelho segurando os jarros para não quebrarem. Volta à pose do Idle no fim.
- Transform (3,0 s, não é loop), a cena mais importante:
  0,0 a 0,8 s: leva um golpe e um dos jarros racha; ele olha para o cinto, assustado.
  0,8 a 1,6 s: tenta segurar os jarros com as mãos, mas eles quebram um por um, no ritmo.
  1,6 a 2,3 s: arranca o lenço do rosto, abre os braços e aceita, com um sorriso; as mãos gigantes o cobrem.
  2,3 a 3,0 s: as mãos se fecham em volta dele e afundam juntas na areia até sumir.

OSSOS
Root, Body (filho do Root), Torso, Head, Braid_01 a Braid_03, Scarf_01 a Scarf_03, Arm_L, Arm_R, Leg_L, Leg_R, Jar_01 a Jar_04, BigHand_L, BigHand_R e, em cada mão gigante, um osso de dedos e um de polegar.

REGRAS TÉCNICAS (se alguma não for possível, me avise qual e por quê, em vez de adaptar em silêncio)
- GLB com textura embutida: um Sunaro_Fase1_Base.glb (malha + esqueleto em repouso) e um Sunaro_Fase1_<Animacao>.glb por animação.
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
Agora crie a segunda forma do mesmo chefe: a tempestade viva que estava nos jarros: um leão-chacal gigante de areia. Nome do arquivo: Sunaro_Fase2.
Siga o mesmo estilo e TODAS as regras técnicas do Sunaro_Fase1 (mude só o limite: até 9.000 triângulos).

VISUAL
- Fera quadrúpede de areia, corpo de leão e cabeça de chacal, cerca de 5 m de altura e 7 m de comprimento, peito largo e patas enormes. Areia dourada (#D9B06A) com barriga escura (#A9763A).
- JUBA de tempestade em blocos que giram em volta do pescoço, em quatro tons, um de cada jarro quebrado.
- Orelhas compridas e pontudas, olhos dourados sem pupila, dentes em blocos. Rabo curto com tufo.
- O lenço índigo dele amarrado no pescoço da fera, a ombreira de bronze numa pata e os cacos dos quatro jarros flutuando como coroa.

LUTA
- Valem as mesmas regras de LUTA da fase 1, com mais peso e força. Os golpes desta fase são NOVOS: não reaproveite as animações
  da fase 1.

ANIMAÇÕES
- Idle (loop, cerca de 3 s): peito sobe e desce, juba girando, orelhas mexendo.
- Walk (loop, cerca de 1 s): anda como leão caçando, cabeça baixa e olhar fixo.
- Hit (0,4 s): a cabeça recua e volta.
- TwinTsunami (1,9 s, impacto em 1,2 s): ergue as patas da frente e risca o chão com as duas, cruzando.
- DuneDive (4,0 s, impactos em 1,2 s, 2,2 s e 3,2 s): mergulha de cabeça (0 a 0,4 s); em cada impacto sai de baixo com a boca aberta e mergulha de novo; no último fica de pé.
- DesertRoar (2,3 s, impacto em 1,3 s): enche o peito, a juba dobra de rotação, e ruge para a frente em 1,3 s.
- QuickSand (2,2 s, impacto em 1,5 s): bate a pata direita, a esquerda, e as duas juntas em 1,5 s.
- EyeOfTheStorm (6,0 s, impactos em 2,5 s, 3,9 s e 5,3 s), ATAQUE DE ASSINATURA: senta, ergue o focinho e uiva; a juba se abre e gira; em cada impacto bate as patas da frente no chão.
- Combo (3,5 s, impactos em 0,8 s, 1,3 s, 1,8 s e 2,8 s): patada direita (0,8 s), patada esquerda (1,3 s), mordida (1,8 s), salta, segura no ar, e cai com as quatro patas (2,8 s). A pausa antes do último golpe tem que enganar quem desvia cedo.
- Delayed (2,6 s, impacto em 2,0 s): abaixa como felino pronto para o bote, o traseiro balançando, e para; o bote sai em 2,0 s.
- Exposed (2,0 s), a brecha para o jogador bater: a juba se desfaz em areia e a fera deita de lado, ofegante; a juba volta a girar no fim. Volta à pose do Idle no fim.
- Death (2,5 s, não é loop): se ergue, cambaleia e desaba; termina caído no chão.
- Emerge (3,0 s, não é loop), a continuação do Transform da fase 1:
  0,0 a 0,6 s: totalmente escondida debaixo da areia.
  0,6 a 1,2 s: só as duas orelhas saem e giram, como se escutassem.
  1,2 a 1,9 s: salta para fora inteira, em arco, espalhando areia.
  1,9 a 2,6 s: pousa, a juba explode em volta do pescoço, e ela uiva para o céu.
  2,6 a 3,0 s: abaixa a cabeça e assenta exatamente na primeira pose do Idle.

OSSOS
Root, Body (filho do Root), Chest, Hips, Neck, Head, Jaw, Ear_L, Ear_R, Mane_01 a Mane_04, Crown, Scarf_01 e Scarf_02, Tail e quatro patas com 2 ossos cada.
```
