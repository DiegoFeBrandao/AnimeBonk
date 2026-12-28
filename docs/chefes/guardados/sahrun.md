# Sahrun, the Dune Idol — chefe da Fase 1

Mapa 3, Vila da Areia (`VilaDaAreia`). Id do chefe no jogo: `IdoloDuna` (já existe, com modelo provisório de uma forma só).
**Status (2026-12-28):** prompts escritos. Falta o Diego gerar os 2 modelos no Claude Design e enviar; nada foi feito no Studio.
**Não usar no visual:** cabaça nas costas, cabelo vermelho, símbolo escrito na testa, olheiras pretas, guaxinim ou tanuki.

## História
Estátua de barro que a vila adorava para pedir chuva. A chuva nunca veio, pararam de adorar, e o que estava enterrado dentro dela acordou.

## Números e ataques (planilha `Bosses_AnimeBonk.xlsx`)
Vida 1500 / 2500, velocidade 4. Todo ataque tem aviso no chão e só acerta com a área cheia. Entre parênteses: aviso / dano.

| Ataque | Clipe | Fase 1 | Fase 2 |
|---|---|---|---|
| Onda de areia | `SandWave` | faixa na frente (1,5 s / 25) | duas faixas maiores; o jogo repete o clipe (1,2 s / 30) |
| Armadura de areia | `SandArmor` | escudo que explode em volta (2,0 s / 20) | explosão maior (2,0 s / 35) |
| Chuva de areia | `SandRain` | 3 círculos no jogador (1,5 s / 12) | 6 círculos pelo mapa (1,2 s / 15) |
| **Sol de Areia** (assinatura) | `SandSun` | círculo enorme onde o sol cai (2,5 s / 35) | faixa larga atravessando a arena + círculo no fim, onde o sol explode (2,2 s / 45) |
| Combo | `Combo` | 3 golpes, o último atrasado (impactos em 0,8, 1,4 e 2,3 s) | 4 golpes, o último atrasado (0,8, 1,3, 1,8 e 2,8 s) |
| Golpe atrasado | `Delayed` | arma, congela e acerta em 1,8 s | arma, congela e acerta em 2,0 s |
| Exposto (brecha, não é ataque) | `Exposed` | 2,0 s sem agir | 2,0 s sem agir |

Combo, golpe atrasado e brecha: regras em `combate.md`; dano a definir no teste.

### Ataque de assinatura: Sol de Areia
Pedido do Diego em 2026-12-28; não está na planilha. **Tempos, dano e área são proposta minha, ajustar no teste.**
- **Ideia:** A vila pedia chuva, e ele responde com um sol. Na forma 2 ele rola o sol pelo chão, como todo escaravelho faz com a sua bola.
- **Efeitos (Roblox):** A bola de areia com núcleo dourado é feita no Roblox: cresce entre as mãos (fase 1) ou atrás das patas (fase 2) e deixa rastro de areia quente.
- **Uso (proposta):** mais raro que os outros; a cada 3 ataques normais, com o nome do golpe na tela.

## Transformação (6 s; começa quando a vida da fase 1 acaba)
| Tempo | Clipe | O que acontece | Efeitos (feitos no Roblox) |
|---|---|---|---|
| 0,0–0,8 s | `Transform` | Leva um golpe e o braço esquerdo se solta e cai no chão; ele olha para o ombro vazio. | Poeira de barro e areia escorrendo do ombro. |
| 0,8–1,6 s | `Transform` | A máscara racha ao meio e as duas metades se abrem; o corpo treme em trancos. | Luz turquesa vaza pelas rachaduras. |
| 1,6–2,3 s | `Transform` | Ergue o braço que restou para o céu, e o casco das costas se abre como duas asas. | Vento forte; a areia da arena começa a girar. |
| 2,3–3,0 s | `Transform` | Vira pedaços que caem um a um e tudo afunda na areia até sumir. | Redemoinho de areia cobre tudo e esconde a troca; silêncio. |
| 3,0–3,6 s | `Emerge` | Totalmente escondido debaixo da areia. | Uma ondulação corre em volta da arena debaixo da areia. |
| 3,6–4,2 s | `Emerge` | Só o chifre sai e corta a areia, como a barbatana de um tubarão. | Rastro de areia atrás do chifre. |
| 4,2–4,9 s | `Emerge` | As patas da frente saem, cravam no chão e puxam o corpo para fora com força. | Areia voa para os lados. |
| 4,9–5,6 s | `Emerge` | Fica de pé nas patas de trás, abre o casco inteiro, mostra as asas e guincha. | Tempestade de areia em anel, luz turquesa, câmera treme. |
| 5,6–6,0 s | `Emerge` | Cai nas seis patas com peso e assenta exatamente na primeira pose do Idle. | Baque com poeira; a vida da fase 2 enche. |

Chefe invulnerável e sem atacar durante a cena. O impacto final empurra quem estiver perto, com aviso no chão e sem dano.
O que falta programar é o mesmo do `shirozu.md` (troca de modelo na virada de fase, Qa e botão no Admin).

---

## Prompt 1 — fase 1 (conversa nova no Claude Design)

```
Crie um personagem 3D original, chefe de um jogo Roblox: "Sahrun, the Dune Idol". Nome do arquivo: Sahrun_Fase1.

ESTILO
- Blocky, estilo avatar R6 do Roblox, igual ao Forgetful_Monk que você já fez: cabeça, tronco, 2 braços e 2 pernas em blocos
  retangulares, cores chapadas em textura-paleta, detalhes como peças de geometria (não pintados).
- Personagem original. NÃO use: cabaça nas costas, cabelo vermelho, símbolo escrito na testa, olheiras pretas, guaxinim ou tanuki.

QUEM É
Estátua de barro que a vila adorava para pedir chuva. A chuva nunca veio, pararam de adorar, e o que estava enterrado dentro dela acordou.

VISUAL
- Ídolo de barro vivo, cerca de 3 m de altura, postura ereta e solene. Barro terracota (#B5653A) com rachaduras largas.
- Rosto de máscara de estátua, sereno e sem boca, olhos de turquesa (#2FB5A8), toucado reto em faixas de ouro (#D9A93A) e barro.
- Nas costas, um grande casco de escaravelho azul-esverdeado (#1F6F78) que lembra um manto fechado.
- Colar largo, braceletes de ouro e saiote de placas de barro. Mãos vazias, com dedos grossos.

LUTA (o combate é difícil e baseado em ler o corpo do chefe e desviar na hora certa; vale para TODOS os ataques)
- Cada ataque tem uma preparação com silhueta própria: só de olhar a pose, de longe e de cima, dá para saber qual golpe vem.
- Preparação lenta e clara, golpe muito rápido (no máximo 0,15 s da pose armada até o impacto) e recuperação pesada depois
  (0,4 s ou mais), em que ele ainda não consegue agir.
- Os segundos de impacto indicados abaixo são exatos: o jogo usa esses tempos para acertar o jogador.
- O corpo inteiro participa do golpe: pés, quadril, tronco e só então o braço. Nada de mexer só o braço.

ANIMAÇÕES (um clipe separado e nomeado para cada)
- Idle (loop, 3 s): quase parado como estátua, mãos à frente do peito, areia escorrendo; a cabeça vira em pequenos trancos.
- Walk (loop, cerca de 1,3 s): passos duros de estátua, tronco reto.
- Hit (0,4 s): o tronco dá um tranco para trás e volta.
- SandWave (2,2 s, impacto em 1,5 s): ergue os braços como quem levanta um peso e empurra para a frente em 1,5 s.
- SandArmor (2,7 s, impacto em 2,0 s): cruza os braços e se encolhe; em 2,0 s abre tudo de uma vez.
- SandRain (2,1 s, impacto em 1,5 s): aponta as duas mãos para o céu e puxa para baixo em 1,5 s.
- SandSun (3,3 s, impacto em 2,5 s), ATAQUE DE ASSINATURA: junta as mãos na frente do peito e vai afastando, como se uma bola crescesse entre elas (0 a 1,0 s); ergue a bola acima da cabeça com esforço, joelhos dobrando com o peso (1,0 a 1,9 s); arremessa para a frente e a bola cai em 2,5 s. Deixe espaço de 2 m de largura para a bola, mas NÃO a modele.
- Combo (3,0 s, impactos em 0,8 s, 1,4 s e 2,3 s): tapa com a mão direita aberta (0,8 s), tapa com a esquerda (1,4 s), junta as duas mãos no alto, segura, e martela o chão (2,3 s). A pausa antes do último golpe tem que enganar quem desvia cedo.
- Delayed (2,4 s, impacto em 1,8 s): ergue um pé bem alto para pisar, e vira estátua, imóvel, com areia escorrendo; o pisão desce em 1,8 s.
- Exposed (2,0 s), a brecha para o jogador bater: o barro racha, ele cai sobre um joelho e segura o rosto da máscara para não cair. Volta à pose do Idle no fim.
- Transform (3,0 s, não é loop), a cena mais importante:
  0,0 a 0,8 s: leva um golpe e o braço esquerdo se solta e cai no chão; ele olha para o ombro vazio.
  0,8 a 1,6 s: a máscara racha ao meio e as duas metades se abrem; o corpo treme em trancos.
  1,6 a 2,3 s: ergue o braço que restou para o céu, e o casco das costas se abre como duas asas.
  2,3 a 3,0 s: vira pedaços que caem um a um e tudo afunda na areia até sumir.

OSSOS
Root, Body (filho do Root), Torso, Head, Mask_L, Mask_R, Arm_L, Arm_R, Leg_L, Leg_R, Shell_L, Shell_R e 4 ossos para as placas do saiote. As metades da máscara, os braços e o casco precisam se soltar.

REGRAS TÉCNICAS (se alguma não for possível, me avise qual e por quê, em vez de adaptar em silêncio)
- GLB com textura embutida: um Sahrun_Fase1_Base.glb (malha + esqueleto em repouso) e um Sahrun_Fase1_<Animacao>.glb por animação.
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
Agora crie a segunda forma do mesmo chefe: um escaravelho gigante que estava enterrado dentro do ídolo. Nome do arquivo: Sahrun_Fase2.
Siga o mesmo estilo e TODAS as regras técnicas do Sahrun_Fase1 (mude só o limite: até 8.000 triângulos).

ESTILO
- A mesma linguagem blocky do Forgetful_Monk: formas grossas e retangulares, cores chapadas. Nada liso nem realista.

VISUAL
- Escaravelho gigante, cerca de 4,5 m de altura e 6 m de comprimento, casco azul-esverdeado (#1F6F78) com riscos de ouro (#D9A93A).
- Cabeça com um chifre grande em forma de meia-lua e mandíbulas em blocos; olhos de turquesa brilhante (#2FB5A8).
- Seis pernas grossas em segmentos retangulares, com espinhos.
- Pedaços do ídolo presos nele: a máscara rachada no meio da testa, o colar em volta do pescoço e placas de barro no casco. Tem que dar para ver que é o mesmo personagem.

LUTA
- Valem as mesmas regras de LUTA da fase 1, agora com mais peso e violência.

ANIMAÇÕES
- Idle (loop, cerca de 3 s): o corpo sobe e desce, mandíbulas abrindo e fechando, casco vibrando de leve.
- Walk (loop, cerca de 1 s): seis pernas alternadas de três em três, corpo estável.
- Hit (0,4 s): a cabeça recua e volta.
- SandWave (1,9 s, impacto em 1,2 s): enfia o chifre no chão e levanta a areia para a frente.
- SandArmor (2,7 s, impacto em 2,0 s): recolhe as pernas e fecha o casco; em 2,0 s abre o casco de uma vez.
- SandRain (1,9 s, impacto em 1,2 s): fica de pé nas patas de trás, abre o casco e bate as asas.
- SandSun (3,0 s, impacto em 2,2 s), ATAQUE DE ASSINATURA: vira de costas, apoia as patas da frente no chão e gira as de trás no ar, como se moldasse uma bola (0 a 1,4 s); recua o corpo e chuta com as duas patas de trás em 2,2 s; vira de frente de novo. Deixe espaço de 3 m de largura para a bola, mas NÃO a modele.
- Combo (3,5 s, impactos em 0,8 s, 1,3 s, 1,8 s e 2,8 s): chifrada para cima (0,8 s), pata esquerda (1,3 s), pata direita (1,8 s), fica de pé nas patas de trás, segura, e cai com o corpo (2,8 s). A pausa antes do último golpe tem que enganar quem desvia cedo.
- Delayed (2,6 s, impacto em 2,0 s): abaixa a cabeça com o chifre apontado e raspa a pata no chão; congela com o casco entreaberto; a chifrada sai em 2,0 s.
- Exposed (2,0 s), a brecha para o jogador bater: tomba de lado com as pernas se mexendo no ar, casco aberto mostrando as asas, e se vira de volta. Volta à pose do Idle no fim.
- Death (2,5 s, não é loop): se ergue, se contorce e desaba; termina caído no chão.
- Emerge (3,0 s, não é loop), a continuação do Transform da fase 1:
  0,0 a 0,6 s: totalmente escondido debaixo da areia.
  0,6 a 1,2 s: só o chifre sai e corta a areia, como a barbatana de um tubarão.
  1,2 a 1,9 s: as patas da frente saem, cravam no chão e puxam o corpo para fora com força.
  1,9 a 2,6 s: fica de pé nas patas de trás, abre o casco inteiro, mostra as asas e guincha.
  2,6 a 3,0 s: cai nas seis patas com peso e assenta exatamente na primeira pose do Idle.

OSSOS
Root, Body (filho do Root), Thorax, Head, Horn, Jaw_L, Jaw_R, Shell_L, Shell_R, Wing_L, Wing_R, Mask e seis pernas com 2 ossos cada.
```
