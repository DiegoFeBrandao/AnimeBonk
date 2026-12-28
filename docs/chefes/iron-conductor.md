# The Iron Conductor — chefe da Fase 1

Mapa 4, Esconderijo da Akatsuki (`EsconderijoAkatsuki`). Id do chefe no jogo: `MaestroIma` (já existe, com modelo provisório de uma forma só).
**Status (2026-12-28):** prompts escritos. Falta o Diego gerar os 2 modelos no Claude Design e enviar; nada foi feito no Studio.
**Não usar no visual:** piercings, cabelo laranja, olhos com anéis, manto preto com nuvens vermelhas, vários corpos iguais.

## História
Autômato construído para reger a orquestra da cidade da chuva. A orquestra foi embora, e ele passou a reger tudo o que é de metal.

## Números e ataques (planilha `Bosses_AnimeBonk.xlsx`)
Vida 1600 / 2600, velocidade 4. Todo ataque tem aviso no chão e só acerta com a área cheia. Entre parênteses: aviso / dano.

| Ataque | Clipe | Fase 1 | Fase 2 |
|---|---|---|---|
| Puxão magnético | `MagnetPull` | círculo grande que puxa ao centro (1,5 s / 10) | puxa mais e pode prender (1,5 s / 15) |
| Empurrão magnético | `MagnetPush` | anel que empurra (1,5 s / 15) | dois anéis; o jogo repete o clipe (1,2 s / 20) |
| Mísseis de sucata | `ScrapMissile` | 2 linhas (1,0 s / 20) | 4 linhas (1,0 s / 25) |
| **Grande Finale** (assinatura) | `GrandFinale` | 5 faixas paralelas, como uma pauta musical: caem 3, depois as 2 do meio (2,4 s e 3,2 s / 30) | as faixas vêm em duas direções, primeiro de um lado e depois do outro; seguro nos vãos (2,2 s e 3,0 s / 40) |
| Combo | `Combo` | 3 golpes, o último atrasado (impactos em 0,8, 1,4 e 2,3 s) | 4 golpes, o último atrasado (0,8, 1,3, 1,8 e 2,8 s) |
| Golpe atrasado | `Delayed` | arma, congela e acerta em 1,8 s | arma, congela e acerta em 2,0 s |
| Exposto (brecha, não é ataque) | `Exposed` | 2,0 s sem agir | 2,0 s sem agir |

Combo, golpe atrasado e brecha: regras em `combate.md`; dano a definir no teste.

### Ataque de assinatura: Grande Finale
Pedido do Diego em 2026-12-28; não está na planilha. **Tempos, dano e área são proposta minha, ajustar no teste.**
- **Ideia:** A arena vira uma partitura, e a sucata despenca no ritmo da música. O jogador precisa dançar: trocar de faixa entre um acorde e o outro.
- **Efeitos (Roblox):** As linhas da pauta acendem em amarelo no chão. Vigas e engrenagens caem no tempo do acorde, e cada queda é uma nota.
- **Uso (proposta):** mais raro que os outros; a cada 3 ataques normais, com o nome do golpe na tela.

## Transformação (6 s; começa quando a vida da fase 1 acaba)
| Tempo | Clipe | O que acontece | Efeitos (feitos no Roblox) |
|---|---|---|---|
| 0,0–0,8 s | `Transform` | Leva um golpe, a batuta voa da mão e se parte; ele cai sobre um joelho, em trancos. | Faíscas; um acorde desafina. |
| 0,8–1,6 s | `Transform` | Ergue a cabeça devagar, levanta e ajeita o fraque, com calma assustadora. | A sucata da arena começa a tremer no chão. |
| 1,6–2,3 s | `Transform` | Abre os braços e rege o último movimento sem batuta, em gestos cada vez mais largos e rápidos. | Sucata voa e gira em volta dele, cada vez mais rápido. |
| 2,3–3,0 s | `Transform` | Faz uma reverência profunda ao público, congela, e afunda reto no chão até sumir. | Uma esfera de sucata fecha e esconde a troca; silêncio. |
| 3,0–3,5 s | `Emerge` | Todas as peças escondidas debaixo do chão. | Chão vibra, limalha forma desenhos de campo magnético. |
| 3,5–4,3 s | `Emerge` | As peças sobem uma a uma, no ritmo de uma música: pernas, quadril, tronco, sempre com um estalo de encaixe. | Faísca e nota de órgão a cada encaixe. |
| 4,3–4,9 s | `Emerge` | Os braços chegam girando dos lados e encaixam nos ombros; o maestro sobe por dentro do peito e a grade fecha. | Raios amarelos ligam as peças. |
| 4,9–5,6 s | `Emerge` | Ergue os braços como quem começa um concerto e bate o punho no ímã, em pose de poder. | Acorde de órgão, onda magnética em anel, câmera treme. |
| 5,6–6,0 s | `Emerge` | Assenta exatamente na primeira pose do Idle. | A vida da fase 2 enche. |

Chefe invulnerável e sem atacar durante a cena. O impacto final empurra quem estiver perto, com aviso no chão e sem dano.
O que falta programar é o mesmo do `shirozu.md` (troca de modelo na virada de fase, Qa e botão no Admin).

---

## Prompt 1 — fase 1 (conversa nova no Claude Design)

```
Crie um personagem 3D original, chefe de um jogo Roblox: "The Iron Conductor". Nome do arquivo: IronConductor_Fase1.

ESTILO
- Blocky, estilo avatar R6 do Roblox, igual ao Forgetful_Monk que você já fez: cabeça, tronco, 2 braços e 2 pernas em blocos
  retangulares, cores chapadas em textura-paleta, detalhes como peças de geometria (não pintados).
- Personagem original. NÃO use: piercings, cabelo laranja, olhos com anéis, manto preto com nuvens vermelhas, vários corpos iguais.

QUEM É
Autômato construído para reger a orquestra da cidade da chuva. A orquestra foi embora, e ele passou a reger tudo o que é de metal.

VISUAL
- Autômato magro e elegante, cerca de 3 m de altura. Fraque de placas de ferro cinza-escuro (#3A3F47), com abas compridas atrás, colete vinho (#6B1F2E) e botões de latão.
- A cabeça é um grande ímã em U virado para cima, vermelho (#C23B2E) com pontas de aço claro (#C9CED4); no meio, um rosto simples de metal com dois olhos amarelos (#FFD23F).
- Luvas brancas e uma batuta de aço na mão direita. Engrenagem de dar corda girando nas costas.
- Três peças de sucata flutuando em volta dos ombros (porca, engrenagem, placa).

LUTA (o combate é difícil e baseado em ler o corpo do chefe e desviar na hora certa; vale para TODOS os ataques)
- Cada ataque tem uma preparação com silhueta própria: só de olhar a pose, de longe e de cima, dá para saber qual golpe vem.
- Preparação lenta e clara, golpe muito rápido (no máximo 0,15 s da pose armada até o impacto) e recuperação pesada depois
  (0,4 s ou mais), em que ele ainda não consegue agir.
- Os segundos de impacto indicados abaixo são exatos: o jogo usa esses tempos para acertar o jogador.
- O corpo inteiro participa do golpe: pés, quadril, tronco e só então o braço. Nada de mexer só o braço.

ANIMAÇÕES (um clipe separado e nomeado para cada)
- Idle (loop, 3 s): marca o compasso com a batuta, sucata girando devagar, corda das costas rodando.
- Walk (loop, cerca de 1 s): anda como maestro no palco, uma mão atrás das costas, passos exatos.
- Hit (0,4 s): trava num tranco, a cabeça vibra e volta.
- MagnetPull (2,1 s, impacto em 1,5 s): estende os braços e puxa tudo contra o peito em 1,5 s.
- MagnetPush (2,1 s, impacto em 1,5 s): fecha os braços no peito e abre com violência em 1,5 s.
- ScrapMissile (1,6 s, impacto em 1,0 s): ergue a batuta e aponta para a frente em 1,0 s, lançando a sucata.
- GrandFinale (4,0 s, impactos em 2,4 s e 3,2 s), ATAQUE DE ASSINATURA: bate a batuta duas vezes no ar pedindo silêncio (0,3 e 0,6 s); rege em gestos cada vez maiores (0,6 a 2,0 s); corta para baixo com o braço direito em 2,4 s e com o esquerdo em 3,2 s; termina com um giro de mão fechando o punho.
- Combo (3,0 s, impactos em 0,8 s, 1,4 s e 2,3 s): estocada de batuta (0,8 s), corte de batuta na volta (1,4 s), gira o corpo com as abas do fraque voando, segura, e chuta alto (2,3 s). A pausa antes do último golpe tem que enganar quem desvia cedo.
- Delayed (2,4 s, impacto em 1,8 s): ergue a batuta como quem vai dar a entrada da orquestra, e para; só um dedo da outra mão conta o compasso; corta em 1,8 s.
- Exposed (2,0 s), a brecha para o jogador bater: a corda das costas acaba: ele se curva travado, braços pendurados, a cabeça dando pequenos trancos; a corda volta a girar no fim. Volta à pose do Idle no fim.
- Transform (3,0 s, não é loop), a cena mais importante:
  0,0 a 0,8 s: leva um golpe, a batuta voa da mão e se parte; ele cai sobre um joelho, em trancos.
  0,8 a 1,6 s: ergue a cabeça devagar, levanta e ajeita o fraque, com calma assustadora.
  1,6 a 2,3 s: abre os braços e rege o último movimento sem batuta, em gestos cada vez mais largos e rápidos.
  2,3 a 3,0 s: faz uma reverência profunda ao público, congela, e afunda reto no chão até sumir.

OSSOS
Root, Body (filho do Root), Torso, Head, Arm_L, Arm_R, Hand_L, Hand_R, Leg_L, Leg_R, Baton, WindKey, Coat_L, Coat_R, Scrap_01, Scrap_02 e Scrap_03. A batuta precisa se soltar da mão.

REGRAS TÉCNICAS (se alguma não for possível, me avise qual e por quê, em vez de adaptar em silêncio)
- GLB com textura embutida: um IronConductor_Fase1_Base.glb (malha + esqueleto em repouso) e um IronConductor_Fase1_<Animacao>.glb por animação.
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
Agora crie a segunda forma do mesmo chefe: um colosso montado com toda a sucata da arena. Nome do arquivo: IronConductor_Fase2.
Siga o mesmo estilo e TODAS as regras técnicas do IronConductor_Fase1 (mude só o limite: até 8.000 triângulos).

ESTILO
- A mesma linguagem blocky do Forgetful_Monk: formas grossas e retangulares, cores chapadas. Nada liso nem realista.

VISUAL
- Gigante de sucata, cerca de 5,5 m de altura, ombros larguíssimos e pernas curtas. Peças grandes e fáceis de ler: vigas, engrenagens, canos, chapas.
- Ferro cinza-escuro (#3A3F47), ferrugem (#8A4B2A) e aço claro (#C9CED4). Juntas abertas com brilho amarelo (#FFD23F).
- No peito, atrás de uma grade, o maestro da fase 1 visto da cintura para cima, regendo; a cabeça de ímã vermelho dele aparece bem.
- O braço direito termina num ímã gigante, o esquerdo num punho de engrenagens. Dois tubos de órgão nas costas. Tem que dar para ver que é o mesmo personagem.

LUTA
- Valem as mesmas regras de LUTA da fase 1, agora com mais peso e violência.

ANIMAÇÕES
- Idle (loop, cerca de 3 s): peças se afastam e se juntam como respiração; o maestro no peito rege.
- Walk (loop, cerca de 1,4 s): passos enormes e pesados, engrenagens girando.
- Hit (0,4 s): a cabeça recua e volta.
- MagnetPull (2,1 s, impacto em 1,5 s): estica o braço de ímã para a frente e puxa para o peito.
- MagnetPush (1,9 s, impacto em 1,2 s): ergue os dois braços e bate no chão.
- ScrapMissile (1,6 s, impacto em 1,0 s): inclina o tronco e dispara dos tubos das costas.
- GrandFinale (3,8 s, impactos em 2,2 s e 3,0 s), ATAQUE DE ASSINATURA: o maestro no peito rege com fúria e o colosso copia os gestos com atraso; ergue os dois braços, crava o ímã no chão em 2,2 s e o punho em 3,0 s; termina de braços abertos.
- Combo (3,5 s, impactos em 0,8 s, 1,3 s, 1,8 s e 2,8 s): soco com o punho (0,8 s), golpe com o ímã (1,3 s), soco de novo (1,8 s), junta os dois braços no alto, segura, e esmaga o chão (2,8 s). A pausa antes do último golpe tem que enganar quem desvia cedo.
- Delayed (2,6 s, impacto em 2,0 s): puxa o punho para trás e as engrenagens travam com um tranco; congela tremendo; o soco dispara em 2,0 s.
- Exposed (2,0 s), a brecha para o jogador bater: as peças se soltam um pouco e o corpo cede; a grade do peito se abre e o maestro fica à mostra, atordoado; tudo se encaixa de novo no fim. Volta à pose do Idle no fim.
- Death (2,5 s, não é loop): se ergue, se contorce e desaba; termina caído no chão.
- Emerge (3,0 s, não é loop), a continuação do Transform da fase 1:
  0,0 a 0,5 s: todas as peças escondidas debaixo do chão.
  0,5 a 1,3 s: as peças sobem uma a uma, no ritmo de uma música: pernas, quadril, tronco, sempre com um estalo de encaixe.
  1,3 a 1,9 s: os braços chegam girando dos lados e encaixam nos ombros; o maestro sobe por dentro do peito e a grade fecha.
  1,9 a 2,6 s: ergue os braços como quem começa um concerto e bate o punho no ímã, em pose de poder.
  2,6 a 3,0 s: assenta exatamente na primeira pose do Idle.

OSSOS
Root, Body (filho do Root), Hips, Torso, Grate, Conductor, Conductor_Arm_L, Conductor_Arm_R, UpperArm_L, UpperArm_R, Forearm_L, Forearm_R, Magnet, Fist, Leg_L, Leg_R, Foot_L, Foot_R, Pipes e 2 engrenagens. Cada parte é uma peça separada, 100% presa ao seu osso.
```
