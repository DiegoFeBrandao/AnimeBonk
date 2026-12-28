# Kurogiri, Butcher of the Mist — chefe da Fase 1 (referência: Zabuza)

Mapa 2, Terra das Ondas (`TerraDasOndas`). **Status (2026-12-28):** 2ª versão dos prompts; aguardando os modelos do Diego. Nada feito no Studio.
Pedido do Diego: o mais perto possível da referência da planilha; se vier advertência do Roblox, ele troca.
**O que muda em relação à referência:** nome; placa da testa com três ondas no lugar do símbolo da vila; recortes da lâmina em forma de onda.

## Números e ataques (planilha `Bosses_AnimeBonk.xlsx`)
Vida 1400 / 2300, velocidade 5. Todo ataque tem aviso no chão. Entre parênteses: aviso / dano. Regras de luta em `combate.md`.

| Ataque | Clipe | Fase 1 | Fase 2 |
|---|---|---|---|
| Golpe de espada gigante | `GiantSlash` | semicírculo na frente (1,2 s / 25) | semicírculo + onda em linha longa (1,2 s / 35) |
| Névoa | `HiddenMist` | círculo grande, reduz a visão por 3 s (1,5 s / 5) | névoa maior + clones de água (1,5 s / 10) |
| Investida | `Charge` | linha reta (1,0 s / 30) | duas linhas seguidas; o jogo repete o clipe (1,0 s / 35) |
| **Dragão de Água** (assinatura, números meus) | `WaterDragon` | linha muito larga atravessando a arena (2,5 s / 35) | duas passadas que se cruzam em X (2,3 s e 3,1 s / 45) |
| Combo | `Combo` | 3 golpes, o último atrasado (0,8, 1,4 e 2,3 s) | 4 golpes, o último atrasado (0,8, 1,3, 1,8 e 2,8 s) |
| Golpe atrasado | `Delayed` | arma, congela e acerta em 1,8 s | arma, congela e acerta em 2,0 s |
| Exposto (brecha) | `Exposed` | 2,0 s sem agir | 2,0 s sem agir |

**Dragão de Água:** Sequência rápida de sinais com as mãos, e um dragão de água gigante varre a arena.

## Transformação (6 s; começa quando a vida da fase 1 acaba; chefe invulnerável)
| Tempo | Clipe | O que acontece | Efeitos (feitos no Roblox) |
|---|---|---|---|
| 0,0–0,8 s | `Transform` | Leva um golpe no rosto e as bandagens se rasgam; ele cobre a boca com a mão, de cabeça baixa. | Bandagens brancas voam em tiras. |
| 0,8–1,6 s | `Transform` | Começa a rir, os ombros tremendo; arranca o resto das bandagens e mostra os dentes de tubarão. | Aura azul-escura começa a sair do corpo. |
| 1,6–2,3 s | `Transform` | Finca a espada, abre os braços, joga a cabeça para trás e grita para o céu. | Coluna de aura sobe e forma um rosto de demônio na névoa. |
| 2,3–3,0 s | `Transform` | Afunda reto no chão, dentro da névoa, até sumir; os olhos são a última coisa a desaparecer. | Névoa fecha tudo e esconde a troca; só dois olhos brancos ficam. |
| 3,0–3,6 s | `Emerge` | Totalmente escondido debaixo do chão. | Só os olhos brancos brilham na névoa. |
| 3,6–4,2 s | `Emerge` | Sobe devagar, de costas curvadas, com a espada arrastando. | Som de metal arrastando. |
| 4,2–4,9 s | `Emerge` | As garras do demônio saem das costas dele e agarram o chão dos dois lados. | Água respinga em cada garra. |
| 4,9–5,6 s | `Emerge` | O demônio se ergue inteiro atrás dele e os dois rugem juntos. | Aura explode em anel e abre a névoa; câmera treme. |
| 5,6–6,0 s | `Emerge` | Gira a espada, apoia no ombro e assenta exatamente na primeira pose do Idle. | A vida da fase 2 enche. |

---

## Prompt 1 — fase 1 (conversa nova no Claude Design, com o Forgetful_Monk anexado)

```
Crie um personagem 3D para o meu jogo de Roblox, um chefe inspirado no gênero de anime ninja: "Kurogiri, Butcher of the Mist". Nome do arquivo: Kurogiri_Fase1.

ESTILO
- Blocky, estilo avatar R6 do Roblox, igual ao Forgetful_Monk anexado: cabeça, tronco, 2 braços e 2 pernas em blocos
  retangulares, cores chapadas em textura-paleta, detalhes como peças de geometria (não pintados).
- É um NINJA HUMANO de anime shonen: não transforme em robô, animal, estátua nem cavaleiro. Cabelo, roupa e arma são o mais
  importante; siga o VISUAL à risca.
- Jogo para todas as idades: sem sangue, sem ferimentos e sem violência gráfica. Os golpes são de fantasia, com poses exageradas.

QUEM É
Espadachim ninja renegado da névoa, guerreiro silencioso que luta escondido no nevoeiro com uma espada maior que ele.

VISUAL
- Homem alto e musculoso, cerca de 3 m de altura, postura relaxada e perigosa. Pele acinzentada (#C9B8A8).
- Cabelo preto curto e espetado (#1E1E24). Metade de baixo do rosto e pescoço enrolados em bandagens brancas (#E6E2D8); só aparecem os olhos estreitos e bravos, sem sobrancelhas.
- Faixa com placa de metal usada torta, de lado na cabeça, com três ondas gravadas.
- Peito nu com uma correia de couro cruzada; calça larga cinza com listras (#5B6470); polainas e mangas soltas de estampa camuflada azul-cinza (#7D8FA0) nos braços e nas canelas.
- ESPADA GIGANTE, a marca dele: lâmina reta e larga como um cutelo de açougueiro, quase da altura dele, de aço (#AEB6BF), com um furo perto da ponta e um recorte perto do cabo, ambos em forma de onda. Cabo comprido enfaixado. Fica apoiada no ombro.

MARCAS PRÓPRIAS DO PERSONAGEM (mantenha exatamente estas; não use nomes, logos nem símbolos de nenhuma obra)
- Placa da testa com três ondas gravadas.
- Furo e recorte da lâmina em forma de onda.
- Demônio de névoa azul nas costas na fase 2.

LUTA (o combate é difícil e baseado em ler o corpo do chefe e desviar na hora certa; vale para TODOS os ataques)
- Cada ataque tem uma preparação com silhueta própria: só de olhar a pose, de longe e de cima, dá para saber qual golpe vem.
- Preparação lenta e clara, golpe muito rápido (no máximo 0,15 s da pose armada até o impacto) e recuperação pesada depois
  (0,4 s ou mais), em que ele ainda não consegue agir.
- Os segundos de impacto indicados abaixo são exatos: o jogo usa esses tempos para acertar o jogador.
- O corpo inteiro participa do golpe: pés, quadril, tronco e só então o braço. Nada de mexer só o braço.

ANIMAÇÕES (um clipe separado e nomeado para cada)
- Idle (loop, 2 a 3 s): espada no ombro, respiração lenta, bandagens balançando.
- Walk (loop, cerca de 1 s): anda pesado e confiante, arrastando a ponta da espada no chão.
- Hit (0,4 s): o tronco gira com o golpe e volta, sem perder a guarda.
- GiantSlash (1,9 s, impacto em 1,2 s): tira a espada do ombro, leva toda para trás e corta num arco horizontal enorme.
- HiddenMist (2,1 s, impacto em 1,5 s): ergue uma mão para o alto e a outra na frente do rosto com dois dedos esticados; solta a névoa em 1,5 s.
- Charge (1,8 s, impacto em 1,0 s): abaixa com a espada atrás do corpo e dispara para a frente cortando.
- WaterDragon (3,3 s, impacto em 2,5 s), ATAQUE DE ASSINATURA: finca a espada no chão, faz oito sinais de mão bem rápidos na frente do peito (0,4 a 1,8 s), junta as palmas, segura, e empurra as duas para a frente em 2,5 s.
- Combo (3,0 s, impactos em 0,8 s, 1,4 s e 2,3 s): corte de cima para baixo (0,8 s), corte de volta subindo (1,4 s), gira a espada por cima da cabeça, segura, e crava com as duas mãos (2,3 s). A pausa antes do último golpe tem que enganar quem desvia cedo.
- Delayed (2,4 s, impacto em 1,8 s): ergue a espada com um braço só acima da cabeça, e para, encarando; só as bandagens se mexem; desce em 1,8 s.
- Exposed (2,0 s), a brecha para o jogador bater: a espada escorrega e crava no chão; ele se apoia nela, ofegante, com um joelho no chão. Volta à pose do Idle no fim.
- Transform (3,0 s, não é loop), a cena mais importante:
  0,0 a 0,8 s: leva um golpe no rosto e as bandagens se rasgam; ele cobre a boca com a mão, de cabeça baixa.
  0,8 a 1,6 s: começa a rir, os ombros tremendo; arranca o resto das bandagens e mostra os dentes de tubarão.
  1,6 a 2,3 s: finca a espada, abre os braços, joga a cabeça para trás e grita para o céu.
  2,3 a 3,0 s: afunda reto no chão, dentro da névoa, até sumir; os olhos são a última coisa a desaparecer.

OSSOS
Root, Body (filho do Root; é ele que sobe e afunda), Torso, Head, Bandage_01 e Bandage_02, Arm_L, Arm_R, Hand_L, Hand_R, Leg_L, Leg_R, Sword. A espada e as bandagens do rosto precisam se soltar.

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
Agora crie a segunda forma do mesmo chefe: o Demônio da Névoa: o mesmo espadachim com os dentes à mostra e um demônio enorme de aura crescendo nas costas dele. Nome do arquivo: Kurogiri_Fase2.
Siga o mesmo estilo e TODAS as regras técnicas do Kurogiri_Fase1 (mude só o limite: até 9.000 triângulos).

VISUAL
- O mesmo homem, agora com cerca de 4 m, músculos maiores, curvado como uma fera. Sem bandagens: boca aberta com dentes de tubarão em blocos.
- Olhos totalmente brancos e brilhantes. Veias azul-escuras (#1D3B66) nos braços e no peito.
- Nas costas, saindo dele, o DEMÔNIO DA NÉVOA: tronco, dois braços com garras e cabeça com chifres e boca rasgada, em placas grossas azul-escuras (#24507F) com bordas claras (#8FC4E8). Altura total de cerca de 6,5 m.
- Espada gigante coberta de lâminas de água, segurada com uma mão só. Mesma calça, polainas e placa da testa, agora rachada.
- Tem que dar para reconhecer na hora que é o personagem da fase 1.

LUTA
- Valem as mesmas regras de LUTA da fase 1, agora com mais peso e violência.

ANIMAÇÕES
- Idle (loop, cerca de 3 s): respira como uma fera, o demônio se move com atraso atrás dele.
- Walk (loop, cerca de 0,9 s): avança curvado, espada riscando o chão, garras do demônio abertas.
- Hit (0,4 s): a cabeça recua e volta.
- GiantSlash (1,9 s, impacto em 1,2 s): ele e o demônio cortam juntos num arco enorme.
- HiddenMist (2,1 s, impacto em 1,5 s): o demônio enche o peito e sopra a névoa para baixo.
- Charge (1,8 s, impacto em 1,0 s): fica de quatro e se lança como um tubarão.
- WaterDragon (3,9 s, impactos em 2,3 s e 3,1 s), ATAQUE DE ASSINATURA: faz os sinais com uma mão só enquanto o demônio repete com as garras; empurra a direita em 2,3 s e a esquerda em 3,1 s.
- Combo (3,5 s, impactos em 0,8 s, 1,3 s, 1,8 s e 2,8 s): corte horizontal (0,8 s), garra esquerda do demônio (1,3 s), garra direita (1,8 s), salta com a espada erguida, segura no ar, e crava no chão (2,8 s). A pausa antes do último golpe tem que enganar quem desvia cedo.
- Delayed (2,6 s, impacto em 2,0 s): leva a espada para trás e o demônio ergue as duas garras; tudo congela; desce junto em 2,0 s.
- Exposed (2,0 s), a brecha para o jogador bater: o demônio se desfaz pela metade e ele cai de quatro, tossindo, com a espada no chão; a aura volta no fim. Volta à pose do Idle no fim.
- Death (2,5 s, não é loop): se ergue, cambaleia e desaba; termina caído no chão.
- Emerge (3,0 s, não é loop), a continuação do Transform da fase 1:
  0,0 a 0,6 s: totalmente escondido debaixo do chão.
  0,6 a 1,2 s: sobe devagar, de costas curvadas, com a espada arrastando.
  1,2 a 1,9 s: as garras do demônio saem das costas dele e agarram o chão dos dois lados.
  1,9 a 2,6 s: o demônio se ergue inteiro atrás dele e os dois rugem juntos.
  2,6 a 3,0 s: gira a espada, apoia no ombro e assenta exatamente na primeira pose do Idle.

OSSOS
Root, Body (filho do Root), Torso, Head, Jaw, Arm_L, Arm_R, Leg_L, Leg_R, Sword, Demon_Body, Demon_Head, Demon_Jaw, Demon_Arm_L, Demon_Arm_R, Demon_Claw_L e Demon_Claw_R.
```
