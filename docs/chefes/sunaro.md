# Sunaro, Vessel of the Sand — chefe da Fase 1 (referência: Gaara)

Mapa 3, Vila da Areia (`VilaDaAreia`). **Status (2026-12-28):** 2ª versão dos prompts; aguardando os modelos do Diego. Nada feito no Studio.
Pedido do Diego: o mais perto possível da referência da planilha; se vier advertência do Roblox, ele troca.
**O que muda em relação à referência:** nome; marca da testa é uma espiral de areia no lugar do kanji; adulto; na fera, espirais de bronze no lugar das marcas originais.

## Números e ataques (planilha `Bosses_AnimeBonk.xlsx`)
Vida 1500 / 2500, velocidade 4. Todo ataque tem aviso no chão. Entre parênteses: aviso / dano. Regras de luta em `combate.md`.

| Ataque | Clipe | Fase 1 | Fase 2 |
|---|---|---|---|
| Tsunami de areia | `SandTsunami` | faixa na frente (1,5 s / 25) | duas faixas maiores; o jogo repete o clipe (1,2 s / 30) |
| Armadura de areia | `SandArmor` | escudo que explode em volta (2,0 s / 20) | explosão maior (2,0 s / 35) |
| Chuva de areia | `SandRain` | 3 círculos no jogador (1,5 s / 12) | 6 círculos pelo mapa (1,2 s / 15) |
| **Caixão de Areia** (assinatura, números meus) | `SandCoffin` | círculo que segue o jogador e fecha; quem fica dentro é preso e esmagado (2,5 s / 35) | três caixões em sequência no jogador (1,6, 2,4 e 3,2 s / 40) |
| Combo | `Combo` | 3 golpes, o último atrasado (0,8, 1,4 e 2,3 s) | 4 golpes, o último atrasado (0,8, 1,3, 1,8 e 2,8 s) |
| Golpe atrasado | `Delayed` | arma, congela e acerta em 1,8 s | arma, congela e acerta em 2,0 s |
| Exposto (brecha) | `Exposed` | 2,0 s sem agir | 2,0 s sem agir |

**Caixão de Areia:** Ele estende a mão, a areia sobe em volta do alvo, e ele fecha o punho.

## Transformação (6 s; começa quando a vida da fase 1 acaba; chefe invulnerável)
| Tempo | Clipe | O que acontece | Efeitos (feitos no Roblox) |
|---|---|---|---|
| 0,0–0,8 s | `Transform` | A armadura de areia do rosto racha; ele toca a rachadura e olha para a própria mão, assustado. | Pedaços de areia caem do rosto. |
| 0,8–1,6 s | `Transform` | Agarra a cabeça com as duas mãos e se dobra, gritando. | O chão da arena treme em ondas. |
| 1,6–2,3 s | `Transform` | O braço direito se ergue sozinho, grande, coberto de areia; o olho direito fica dourado e ele ri. | A areia sobe pelo braço em forma de garra. |
| 2,3–3,0 s | `Transform` | A cabaça se desfaz e cai em volta dele; ele fecha os olhos, amolece e afunda na areia até sumir. | Uma onda de areia cobre tudo e esconde a troca; silêncio. |
| 3,0–3,6 s | `Emerge` | Totalmente escondida debaixo da areia. | A areia da arena afunda e gira. |
| 3,6–4,2 s | `Emerge` | Só a cauda sai do chão, bem alta, e balança. | Cascata de areia cai da cauda. |
| 4,2–4,9 s | `Emerge` | Um braço sai, depois o outro, e eles puxam o corpo para fora. | Areia voa para os lados. |
| 4,9–5,6 s | `Emerge` | Ergue os braços, bate no peito e solta uma gargalhada para o céu, com a boca toda aberta. | Tempestade de areia em anel; câmera treme. |
| 5,6–6,0 s | `Emerge` | Senta com peso e assenta exatamente na primeira pose do Idle. | Baque com poeira; a vida da fase 2 enche. |

---

## Prompt 1 — fase 1 (conversa nova no Claude Design, com o Forgetful_Monk anexado)

```
Crie um personagem 3D para o meu jogo de Roblox, um chefe inspirado no gênero de anime ninja: "Sunaro, Vessel of the Sand". Nome do arquivo: Sunaro_Fase1.

ESTILO
- Blocky, estilo avatar R6 do Roblox, igual ao Forgetful_Monk anexado: cabeça, tronco, 2 braços e 2 pernas em blocos
  retangulares, cores chapadas em textura-paleta, detalhes como peças de geometria (não pintados).
- É um NINJA HUMANO de anime shonen: não transforme em robô, animal, estátua nem cavaleiro. Cabelo, roupa e arma são o mais
  importante; siga o VISUAL à risca.
- Jogo para todas as idades: sem sangue, sem ferimentos e sem violência gráfica. Os golpes são de fantasia, com poses exageradas.

QUEM É
Ninja da areia, frio e solitário, com uma fera selada dentro dele. A areia o protege sozinha, e ele quase nunca precisa se mexer.

VISUAL
- Homem adulto e magro, cerca de 2,8 m de altura, sempre de braços cruzados. Pele muito clara (#EAD9C8).
- Cabelo vermelho curto e espetado (#A8321F). Olhos verde-água claros (#9FD6C6) com contorno preto grosso, sem sobrancelhas, expressão vazia.
- Marca vermelha na testa, do lado esquerdo, em forma de espiral.
- Casaco comprido vinho (#7A2323) aberto embaixo, com correias de couro cruzadas no peito e uma faixa branca no ombro; calça escura e sandálias ninja.
- CABAÇA GIGANTE DE AREIA nas costas, a marca dele: quase da altura do tronco, cor de areia (#D2A86A) com rachaduras e tampa, presa por uma faixa. Um fio grosso de areia sai dela e flutua em volta dos ombros.

MARCAS PRÓPRIAS DO PERSONAGEM (mantenha exatamente estas; não use nomes, logos nem símbolos de nenhuma obra)
- Marca da testa em forma de espiral de areia.
- Espirais de bronze no corpo da fera.
- É um homem adulto.

LUTA (o combate é difícil e baseado em ler o corpo do chefe e desviar na hora certa; vale para TODOS os ataques)
- Cada ataque tem uma preparação com silhueta própria: só de olhar a pose, de longe e de cima, dá para saber qual golpe vem.
- Preparação lenta e clara, golpe muito rápido (no máximo 0,15 s da pose armada até o impacto) e recuperação pesada depois
  (0,4 s ou mais), em que ele ainda não consegue agir.
- Os segundos de impacto indicados abaixo são exatos: o jogo usa esses tempos para acertar o jogador.
- O corpo inteiro participa do golpe: pés, quadril, tronco e só então o braço. Nada de mexer só o braço.

ANIMAÇÕES (um clipe separado e nomeado para cada)
- Idle (loop, 3 s): imóvel de braços cruzados, casaco balançando, areia flutuando em volta.
- Walk (loop, cerca de 1,2 s): anda devagar, braços cruzados, quase sem mexer o tronco.
- Hit (0,4 s): uma placa de areia sobe na frente dele; só a cabeça vira de leve.
- SandTsunami (2,2 s, impacto em 1,5 s): descruza os braços, ergue as duas mãos devagar e empurra para a frente em 1,5 s.
- SandArmor (2,7 s, impacto em 2,0 s): se fecha com os braços na frente do rosto; em 2,0 s abre tudo com força.
- SandRain (2,1 s, impacto em 1,5 s): aponta a mão para o céu com os dedos abertos e puxa para baixo em 1,5 s.
- SandCoffin (3,2 s, impacto em 2,5 s), ATAQUE DE ASSINATURA: estende o braço direito para a frente com a palma aberta, bem devagar (0 a 1,2 s); os dedos vão se curvando com esforço (1,2 a 2,3 s); fecha o punho com violência em 2,5 s e deixa o braço cair.
- Combo (3,0 s, impactos em 0,8 s, 1,4 s e 2,3 s): gesto de tapa com a mão direita, que comanda a areia (0,8 s), tapa com a esquerda (1,4 s), junta as mãos acima da cabeça, segura, e bate para baixo (2,3 s). A pausa antes do último golpe tem que enganar quem desvia cedo.
- Delayed (2,4 s, impacto em 1,8 s): ergue um dedo só, e para, olhando fixo; nada se mexe além da areia; abaixa o dedo em 1,8 s.
- Exposed (2,0 s), a brecha para o jogador bater: segura a cabeça com uma mão, curvado de dor; a areia em volta cai toda no chão e a armadura racha. Volta à pose do Idle no fim.
- Transform (3,0 s, não é loop), a cena mais importante:
  0,0 a 0,8 s: a armadura de areia do rosto racha; ele toca a rachadura e olha para a própria mão, assustado.
  0,8 a 1,6 s: agarra a cabeça com as duas mãos e se dobra, gritando.
  1,6 a 2,3 s: o braço direito se ergue sozinho, grande, coberto de areia; o olho direito fica dourado e ele ri.
  2,3 a 3,0 s: a cabaça se desfaz e cai em volta dele; ele fecha os olhos, amolece e afunda na areia até sumir.

OSSOS
Root, Body (filho do Root), Torso, Head, Arm_L, Arm_R, Hand_L, Hand_R, SandArm (garra de areia, escondida dentro da cabaça no repouso), Leg_L, Leg_R, Gourd, GourdCap, Coat_L, Coat_R e SandTrail_01 a SandTrail_03.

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
Agora crie a segunda forma do mesmo chefe: a fera de areia que estava selada dentro dele, gigante, com ele adormecido na testa dela. Nome do arquivo: Sunaro_Fase2.
Siga o mesmo estilo e TODAS as regras técnicas do Sunaro_Fase1 (mude só o limite: até 9.000 triângulos).

VISUAL
- Fera gigante de areia parecida com um tanuki/guaxinim, cerca de 6 m de altura, sentada e barriguda, braços enormes e pernas curtas. Cor de areia (#D2A86A) com barriga mais clara (#E8CFA0).
- Orelhas pontudas, focinho curto, boca larga com dentes em blocos, olhos pretos com íris dourada em forma de cruz de quatro pontas (#F2C230).
- UMA CAUDA enorme e grossa, feita de placas de areia encaixadas, quase do tamanho do corpo.
- Desenhos em espiral cor de bronze (#8A5A2B) pelo corpo, braços e cauda. Areia escorrendo pelas frestas.
- No meio da testa, o ninja da fase 1 da cintura para cima, adormecido, braços caídos, com o cabelo vermelho bem visível.
- Tem que dar para reconhecer na hora que é o personagem da fase 1.

LUTA
- Valem as mesmas regras de LUTA da fase 1, agora com mais peso e violência.

ANIMAÇÕES
- Idle (loop, cerca de 3 s): barriga sobe e desce, cauda balançando, cabeça inclinando com um sorriso maldoso.
- Walk (loop, cerca de 1,4 s): passos pesados que balançam a barriga, braços apoiando no chão.
- Hit (0,4 s): a cabeça recua e volta.
- SandTsunami (1,9 s, impacto em 1,2 s): varre a areia para a frente com o braço inteiro.
- SandArmor (2,7 s, impacto em 2,0 s): se encolhe como uma bola, cauda em volta; em 2,0 s abre tudo.
- SandRain (1,9 s, impacto em 1,2 s): enche a barriga, bate nela com a mão e cospe para o alto.
- SandCoffin (3,9 s, impactos em 1,6 s, 2,4 s e 3,2 s), ATAQUE DE ASSINATURA: o ninja da testa ergue o braço ainda dormindo, e a fera copia; fecha a garra direita (1,6 s), a esquerda (2,4 s) e as duas juntas (3,2 s).
- Combo (3,5 s, impactos em 0,8 s, 1,3 s, 1,8 s e 2,8 s): garra direita (0,8 s), garra esquerda (1,3 s), gira e bate a cauda (1,8 s), salta com a barriga, segura no ar, e cai no chão (2,8 s). A pausa antes do último golpe tem que enganar quem desvia cedo.
- Delayed (2,6 s, impacto em 2,0 s): ergue a cauda inteira acima da cabeça, e para, rindo sem se mexer; a cauda desce em 2,0 s.
- Exposed (2,0 s), a brecha para o jogador bater: o ninja da testa quase acorda; a fera cambaleia, segura a cabeça com as duas mãos e senta no chão com tudo. Volta à pose do Idle no fim.
- Death (2,5 s, não é loop): se ergue, cambaleia e desaba; termina caído no chão.
- Emerge (3,0 s, não é loop), a continuação do Transform da fase 1:
  0,0 a 0,6 s: totalmente escondida debaixo da areia.
  0,6 a 1,2 s: só a cauda sai do chão, bem alta, e balança.
  1,2 a 1,9 s: um braço sai, depois o outro, e eles puxam o corpo para fora.
  1,9 a 2,6 s: ergue os braços, bate no peito e solta uma gargalhada para o céu, com a boca toda aberta.
  2,6 a 3,0 s: senta com peso e assenta exatamente na primeira pose do Idle.

OSSOS
Root, Body (filho do Root), Torso, Belly, Head, Jaw, Ear_L, Ear_R, UpperArm_L, UpperArm_R, Claw_L, Claw_R, Leg_L, Leg_R, Tail_01 a Tail_06, Sleeper e Sleeper_Arm.
```
