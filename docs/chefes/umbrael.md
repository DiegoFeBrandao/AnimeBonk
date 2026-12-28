# Umbrael, the Eclipse Knight — chefe da Fase 1

Fase Final, Vale do Fim (`ValeDoFim`). Id do chefe no jogo: `CavaleiroEclipse` (já existe, com modelo provisório de uma forma só).
**Status (2026-12-28):** prompts escritos. Falta o Diego gerar os 2 modelos no Claude Design e enviar; nada foi feito no Studio.
**Não usar no visual:** cabelo preto comprido e espetado, armadura vermelha de samurai, olhos vermelhos com desenhos, leque de guerra, bastão com argolas, monstro de dez caudas.

## História
Cavaleiro que jurou proteger o vale até o sol se apagar. Ele cansou de esperar e resolveu apagar o sol.

## Números e ataques (planilha `Bosses_AnimeBonk.xlsx`)
Vida 3000 / 5000, velocidade 6. É o chefe final da Fase 1: o mais imponente de todos. Todo ataque tem aviso no chão e só acerta com a área cheia. Entre parênteses: aviso / dano.

| Ataque | Clipe | Fase 1 | Fase 2 |
|---|---|---|---|
| Lança de eclipse | `EclipseLance` | linha reta (1,0 s / 40) | três em leque, perseguindo (1,0 s / 40) |
| Terremoto | `Earthquake` | anéis em volta (2,0 s / 30) | anel + rachaduras com dano (2,0 s / 30) |
| Passo das sombras | `ShadowStep` | círculo no destino + 3 marcas (1,5 s / 25) | destino + clone (1,0 s / 25) |
| **Último Eclipse** (assinatura) | `LastEclipse` | a arena inteira, menos 3 círculos de sombra seguros (3,0 s / 55) | dois clarões seguidos; em cada um, 1 só sombra segura, em lugar diferente (2,5 s e 5,0 s / 65) |
| Combo | `Combo` | 3 golpes, o último atrasado (impactos em 0,8, 1,4 e 2,3 s) | 4 golpes, o último atrasado (0,8, 1,3, 1,8 e 2,8 s) |
| Golpe atrasado | `Delayed` | arma, congela e acerta em 1,8 s | arma, congela e acerta em 2,0 s |
| Exposto (brecha, não é ataque) | `Exposed` | 2,0 s sem agir | 2,0 s sem agir |

Combo, golpe atrasado e brecha: regras em `combate.md`; dano a definir no teste.

### Ataque de assinatura: Último Eclipse
Pedido do Diego em 2026-12-28; não está na planilha. **Tempos, dano e área são proposta minha, ajustar no teste.**
- **Ideia:** Ele apaga o sol e acende o eclipse. Quem fica na luz queima; o único abrigo é a sombra, que até ali era a arma dele.
- **Efeitos (Roblox):** O céu escurece e a borda do eclipse acende. O chão se preenche de vermelho, menos nas sombras violeta, que ficam bem visíveis. No impacto, clarão dourado.
- **A programar:** aviso novo de "arena inteira menos as áreas seguras"; hoje só há círculo, anel, setor, linha e grade.
- **Uso (proposta):** mais raro que os outros; a cada 3 ataques normais, com o nome do golpe na tela.

## Transformação (6 s; começa quando a vida da fase 1 acaba)
| Tempo | Clipe | O que acontece | Efeitos (feitos no Roblox) |
|---|---|---|---|
| 0,0–0,8 s | `Transform` | Leva o golpe final e a lança se parte ao meio; ele fica em pé, olhando a metade quebrada. | Som de metal partindo; tudo fica em silêncio. |
| 0,8–1,6 s | `Transform` | Solta a lança, ergue o rosto para o céu e levanta a mão, fechando o punho sobre o sol. | O céu escurece aos poucos, um eclipse cobre o sol do mapa. |
| 1,6–2,3 s | `Transform` | O disco do peito se abre, as placas da armadura se levantam uma a uma e ele flutua de braços abertos. | Luz âmbar sai do peito e das frestas. |
| 2,3–3,0 s | `Transform` | A cabeça cai para a frente, e ele desce reto para dentro da própria sombra até sumir. | A sombra dele cresce pela arena e esconde a troca; escuridão quase total. |
| 3,0–3,6 s | `Emerge` | Totalmente escondido dentro da sombra. | Só a borda do eclipse ilumina o vale. |
| 3,6–4,2 s | `Emerge` | Uma mão gigante sai e agarra a borda, depois a outra. | Fumaça violeta escorre das mãos. |
| 4,2–4,9 s | `Emerge` | Salta para fora de uma vez, com os cascos no ar, e pousa com força. | Rachaduras âmbar no chão a partir dos cascos. |
| 4,9–5,6 s | `Emerge` | Empina, junta as metades da lança acima da cabeça, a coroa do elmo se abre e o sol negro sobe atrás dele. | Sol negro acende, clarão dourado em anel, câmera treme. |
| 5,6–6,0 s | `Emerge` | Desce os cascos e assenta exatamente na primeira pose do Idle. | A luz volta avermelhada; a vida da fase 2 enche. |

Chefe invulnerável e sem atacar durante a cena. O impacto final empurra quem estiver perto, com aviso no chão e sem dano.
O que falta programar é o mesmo do `shirozu.md` (troca de modelo na virada de fase, Qa e botão no Admin).

---

## Prompt 1 — fase 1 (conversa nova no Claude Design)

```
Crie um personagem 3D original, chefe de um jogo Roblox: "Umbrael, the Eclipse Knight". Nome do arquivo: Umbrael_Fase1.

ESTILO
- Blocky, estilo avatar R6 do Roblox, igual ao Forgetful_Monk que você já fez: cabeça, tronco, 2 braços e 2 pernas em blocos
  retangulares, cores chapadas em textura-paleta, detalhes como peças de geometria (não pintados).
- Personagem original. NÃO use: cabelo preto comprido e espetado, armadura vermelha de samurai, olhos vermelhos com desenhos, leque de guerra, bastão com argolas, monstro de dez caudas.

QUEM É
Cavaleiro que jurou proteger o vale até o sol se apagar. Ele cansou de esperar e resolveu apagar o sol.

VISUAL
- Cavaleiro alto e nobre, cerca de 3,3 m de altura. Armadura de obsidiana (#1B1A24) em placas facetadas, com frisos de ouro velho (#C79A3B).
- Elmo fechado com uma fenda horizontal de luz âmbar (#FFB347) e um anel dourado atrás da cabeça, como um sol em eclipse.
- Capa violeta-escura (#3B2560) dividida em quatro tiras, forrada de estrelas douradas.
- Na mão direita, uma lança comprida com lâmina em meia-lua. No peito, um disco negro com borda dourada.

LUTA (o combate é difícil e baseado em ler o corpo do chefe e desviar na hora certa; vale para TODOS os ataques)
- Cada ataque tem uma preparação com silhueta própria: só de olhar a pose, de longe e de cima, dá para saber qual golpe vem.
- Preparação lenta e clara, golpe muito rápido (no máximo 0,15 s da pose armada até o impacto) e recuperação pesada depois
  (0,4 s ou mais), em que ele ainda não consegue agir.
- Os segundos de impacto indicados abaixo são exatos: o jogo usa esses tempos para acertar o jogador.
- O corpo inteiro participa do golpe: pés, quadril, tronco e só então o braço. Nada de mexer só o braço.

ANIMAÇÕES (um clipe separado e nomeado para cada)
- Idle (loop, 3 s): imóvel e nobre, lança ao lado, capa flutuando devagar, anel girando.
- Walk (loop, cerca de 1,1 s): marcha firme e lenta de quem não tem pressa.
- Hit (0,4 s): só o ombro recua; ele encara e volta.
- EclipseLance (1,6 s, impacto em 1,0 s): gira a lança, recua o braço e estoca em 1,0 s.
- Earthquake (2,7 s, impacto em 2,0 s): ergue a lança com as duas mãos, segura no alto e crava no chão em 2,0 s.
- ShadowStep (2,2 s, impacto em 1,5 s): afunda na própria sombra (0 a 0,5 s), fica oculto e sai de baixo cortando em 1,5 s.
- LastEclipse (3,8 s, impacto em 3,0 s), ATAQUE DE ASSINATURA: crava a lança no chão ao lado (0,5 s); sobe devagar no ar, a capa se abrindo em quatro pontas e o anel girando cada vez mais rápido (0,5 a 2,2 s); ergue a mão, segura o sol e fecha o punho com força em 3,0 s; desce e pega a lança.
- Combo (3,0 s, impactos em 0,8 s, 1,4 s e 2,3 s): estocada de lança (0,8 s), corte largo da direita para a esquerda (1,4 s), gira a lança por cima da cabeça, segura, e desce em meia-lua (2,3 s). A pausa antes do último golpe tem que enganar quem desvia cedo.
- Delayed (2,4 s, impacto em 1,8 s): leva a lança para trás do corpo com calma, e para, encarando o jogador; só a capa e o anel se mexem; o corte sai em 1,8 s.
- Exposed (2,0 s), a brecha para o jogador bater: crava a lança no chão e cai sobre um joelho, a luz do elmo falhando, uma mão no disco do peito. Volta à pose do Idle no fim.
- Transform (3,0 s, não é loop), a cena mais importante:
  0,0 a 0,8 s: leva o golpe final e a lança se parte ao meio; ele fica em pé, olhando a metade quebrada.
  0,8 a 1,6 s: solta a lança, ergue o rosto para o céu e levanta a mão, fechando o punho sobre o sol.
  1,6 a 2,3 s: o disco do peito se abre, as placas da armadura se levantam uma a uma e ele flutua de braços abertos.
  2,3 a 3,0 s: a cabeça cai para a frente, e ele desce reto para dentro da própria sombra até sumir.

OSSOS
Root, Body (filho do Root), Torso, ChestDisc, Head, Halo, Arm_L, Arm_R, Leg_L, Leg_R, Shoulder_L, Shoulder_R, Lance, LanceTip, Cape_01 a Cape_04. A ponta da lança precisa se soltar.

REGRAS TÉCNICAS (se alguma não for possível, me avise qual e por quê, em vez de adaptar em silêncio)
- GLB com textura embutida: um Umbrael_Fase1_Base.glb (malha + esqueleto em repouso) e um Umbrael_Fase1_<Animacao>.glb por animação.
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
Agora crie a segunda forma do mesmo chefe: um centauro colossal de obsidiana, o cavaleiro fundido à sua montaria de sombra. Nome do arquivo: Umbrael_Fase2.
Siga o mesmo estilo e TODAS as regras técnicas do Umbrael_Fase1 (mude só o limite: até 9.000 triângulos).

ESTILO
- A mesma linguagem blocky do Forgetful_Monk: formas grossas e retangulares, cores chapadas. Nada liso nem realista.

VISUAL
- Centauro colossal, cerca de 6 m de altura: corpo de cavalo de guerra em blocos de obsidiana (#1B1A24) e tronco do cavaleiro em cima.
- Rachaduras com luz âmbar (#FFB347) pelo corpo todo, crina e cauda de sombra violeta (#3B2560) em placas.
- Elmo aberto em coroa de cinco pontas; no lugar do rosto, só a luz do eclipse. Nas costas, um sol negro enorme com borda dourada, no lugar do anel.
- Lança dupla refeita com luz âmbar unindo as duas metades quebradas. Disco aberto no peito e restos da capa. Tem que dar para ver que é o mesmo personagem.

LUTA
- Valem as mesmas regras de LUTA da fase 1, agora com mais peso e violência.

ANIMAÇÕES
- Idle (loop, cerca de 3 s): um casco raspa o chão, crina flutuando, sol negro girando devagar.
- Walk (loop, cerca de 1 s): trote pesado de quatro patas, tronco firme.
- Hit (0,4 s): a cabeça recua e volta.
- EclipseLance (1,6 s, impacto em 1,0 s): gira a lança dupla sobre a cabeça e corta para a frente.
- Earthquake (2,7 s, impacto em 2,0 s): empina, segura no alto e desce os dois cascos no chão em 2,0 s.
- ShadowStep (1,7 s, impacto em 1,0 s): mergulha na sombra e salta para fora atacando.
- LastEclipse (5,8 s, impactos em 2,5 s e 5,0 s), ATAQUE DE ASSINATURA: empina com o sol negro subindo acima da cabeça (0 a 1,5 s); cruza a lança dupla na frente dele e a abre com força em 2,5 s; gira a lança por trás do corpo, empina mais alto e repete o golpe em 5,0 s.
- Combo (3,5 s, impactos em 0,8 s, 1,3 s, 1,8 s e 2,8 s): estocada com uma ponta da lança (0,8 s), corte com a outra ponta (1,3 s), coice de lado (1,8 s), empina girando a lança, segura, e desce com os cascos e a lâmina juntos (2,8 s). A pausa antes do último golpe tem que enganar quem desvia cedo.
- Delayed (2,6 s, impacto em 2,0 s): empina devagar com a lança armada, e para no ponto mais alto, imóvel como estátua; desce em 2,0 s.
- Exposed (2,0 s), a brecha para o jogador bater: as patas da frente cedem e ele se apoia na lança; o disco do peito fica aberto e brilhando; se levanta com esforço. Volta à pose do Idle no fim.
- Death (2,5 s, não é loop): se ergue, se contorce e desaba; termina caído no chão.
- Emerge (3,0 s, não é loop), a continuação do Transform da fase 1:
  0,0 a 0,6 s: totalmente escondido dentro da sombra.
  0,6 a 1,2 s: uma mão gigante sai e agarra a borda, depois a outra.
  1,2 a 1,9 s: salta para fora de uma vez, com os cascos no ar, e pousa com força.
  1,9 a 2,6 s: empina, junta as metades da lança acima da cabeça, a coroa do elmo se abre e o sol negro sobe atrás dele.
  2,6 a 3,0 s: desce os cascos e assenta exatamente na primeira pose do Idle.

OSSOS
Root, Body (filho do Root), HorseBody, Torso, ChestDisc, Head, Crown, BlackSun, Arm_L, Arm_R, Hand_L, Hand_R, Lance_A, Lance_B, quatro pernas com 2 ossos cada, Mane_01 e Mane_02, Tail_01 e Tail_02.
```
