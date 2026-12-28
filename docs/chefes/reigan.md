# Reigan, Voice of the Six — chefe da Fase 1 (referência: Pain)

Mapa 4, Esconderijo da Akatsuki (`EsconderijoAkatsuki`). **Status (2026-12-28):** 2ª versão dos prompts; aguardando os modelos do Diego. Nada feito no Studio.
Pedido do Diego: o mais perto possível da referência da planilha; se vier advertência do Roblox, ele troca.
**O que muda em relação à referência:** nome; capa preta com gotas de chuva vermelhas no lugar das nuvens; placa da testa com uma gota riscada; olhos roxos em espiral no lugar dos anéis.

## Números e ataques (planilha `Bosses_AnimeBonk.xlsx`)
Vida 1600 / 2600, velocidade 4. Todo ataque tem aviso no chão. Entre parênteses: aviso / dano. Regras de luta em `combate.md`.

| Ataque | Clipe | Fase 1 | Fase 2 |
|---|---|---|---|
| Puxão gravitacional | `UniversalPull` | círculo grande que puxa ao centro (1,5 s / 10) | puxa mais e pode prender no ar (1,5 s / 15) |
| Empurrão | `DivinePush` | anel que empurra (1,5 s / 15) | dois anéis; o jogo repete o clipe (1,2 s / 20) |
| Míssil de chakra | `SpiritMissile` | 2 linhas (1,0 s / 20) | 4 linhas (1,0 s / 25) |
| **Estrela Caída** (assinatura, números meus) | `FallenStar` | puxa todos ao centro e uma esfera de pedra cai ali: sair do círculo a tempo (2,5 s / 40) | a esfera cai e o empurrão vem logo depois, em anel (2,3 s e 3,1 s / 50) |
| Combo | `Combo` | 3 golpes, o último atrasado (0,8, 1,4 e 2,3 s) | 4 golpes, o último atrasado (0,8, 1,3, 1,8 e 2,8 s) |
| Golpe atrasado | `Delayed` | arma, congela e acerta em 1,8 s | arma, congela e acerta em 2,0 s |
| Exposto (brecha) | `Exposed` | 2,0 s sem agir | 2,0 s sem agir |

**Estrela Caída:** Junta as mãos e solta uma esfera negra; as pedras da arena voam até ela e formam um astro, que despenca.

## Transformação (6 s; começa quando a vida da fase 1 acaba; chefe invulnerável)
| Tempo | Clipe | O que acontece | Efeitos (feitos no Roblox) |
|---|---|---|---|
| 0,0–0,8 s | `Transform` | Leva o golpe e cai para trás; fica um instante imóvel no chão. | A chuva para no ar. |
| 0,8–1,6 s | `Transform` | Se levanta sem usar as mãos, reto, como puxado por um fio. | As gotas começam a subir. |
| 1,6–2,3 s | `Transform` | Sobe no ar de braços abertos, capa esvoaçando, cabeça baixa olhando para o jogador. | Pedras flutuam em volta da arena; olhos roxos acendem. |
| 2,3–3,0 s | `Transform` | Junta as palmas, fecha os olhos e desce reto pelo chão até sumir. | Clarão branco e chuva pesada escondem a troca; silêncio. |
| 3,0–3,6 s | `Emerge` | Todos escondidos debaixo do chão. | Só o som da chuva. |
| 3,6–4,3 s | `Emerge` | Os cinco sobem do chão um a um, retos e de cabeça baixa, em ritmo lento. | Um trovão a cada corpo. |
| 4,3–4,9 s | `Emerge` | O líder sobe no meio e continua subindo até flutuar acima deles. | A chuva se abre em volta do líder. |
| 4,9–5,6 s | `Emerge` | Os seis levantam a cabeça e abrem os olhos ao mesmo tempo; o líder abre os braços e as barras formam a auréola. | Doze olhos roxos acendem; onda de gravidade em anel; câmera treme. |
| 5,6–6,0 s | `Emerge` | Assentam exatamente na primeira pose do Idle. | A vida da fase 2 enche. |

---

## Prompt 1 — fase 1 (conversa nova no Claude Design, com o Forgetful_Monk anexado)

```
Crie um personagem 3D para o meu jogo de Roblox, um chefe inspirado no gênero de anime ninja: "Reigan, Voice of the Six". Nome do arquivo: Reigan_Fase1.

ESTILO
- Blocky, estilo avatar R6 do Roblox, igual ao Forgetful_Monk anexado: cabeça, tronco, 2 braços e 2 pernas em blocos
  retangulares, cores chapadas em textura-paleta, detalhes como peças de geometria (não pintados).
- É um NINJA HUMANO de anime shonen: não transforme em robô, animal, estátua nem cavaleiro. Cabelo, roupa e arma são o mais
  importante; siga o VISUAL à risca.
- Jogo para todas as idades: sem sangue, sem ferimentos e sem violência gráfica. Os golpes são de fantasia, com poses exageradas.

QUEM É
Líder de uma organização de ninjas renegados, na cidade da chuva. Fala como um deus, controla a gravidade e comanda seis corpos como se fossem um.

VISUAL
- Homem alto e calmo, cerca de 3 m de altura, postura reta, olhar de quem julga. Pele clara (#E8CDB5).
- Cabelo laranja espetado (#E0702A). PIERCINGS pretos no rosto: fileira na ponte do nariz, dois embaixo da boca, vários nas orelhas.
- Olhos roxos-claros (#B9A3D6) com uma espiral escura que toma o olho inteiro.
- Faixa preta na testa com placa de metal, com uma gota gravada e um risco atravessando.
- CAPA PRETA comprida (#17161C) de gola alta que cobre o queixo, forro vermelho, com grandes gotas de chuva vermelhas (#B3202A) de contorno branco. Unhas escuras, sandálias ninja. Barras pretas de metal saem da manga direita.

MARCAS PRÓPRIAS DO PERSONAGEM (mantenha exatamente estas; não use nomes, logos nem símbolos de nenhuma obra)
- Capa preta com gotas de chuva vermelhas.
- Placa da testa com uma gota gravada.
- Olhos roxos em espiral.

LUTA (o combate é difícil e baseado em ler o corpo do chefe e desviar na hora certa; vale para TODOS os ataques)
- Cada ataque tem uma preparação com silhueta própria: só de olhar a pose, de longe e de cima, dá para saber qual golpe vem.
- Preparação lenta e clara, golpe muito rápido (no máximo 0,15 s da pose armada até o impacto) e recuperação pesada depois
  (0,4 s ou mais), em que ele ainda não consegue agir.
- Os segundos de impacto indicados abaixo são exatos: o jogo usa esses tempos para acertar o jogador.
- O corpo inteiro participa do golpe: pés, quadril, tronco e só então o braço. Nada de mexer só o braço.

ANIMAÇÕES (um clipe separado e nomeado para cada)
- Idle (loop, 3 s): imóvel, braços ao lado do corpo, capa balançando na chuva.
- Walk (loop, cerca de 1,1 s): caminha calmo e reto, sem pressa.
- Hit (0,4 s): só o rosto vira; ele volta a encarar.
- UniversalPull (2,1 s, impacto em 1,5 s): estica o braço direito com a palma aberta e puxa com força para si em 1,5 s.
- DivinePush (2,1 s, impacto em 1,5 s): ergue os dois braços devagar ao lado do corpo, palmas para fora, e solta em 1,5 s, com a capa explodindo para trás.
- SpiritMissile (1,6 s, impacto em 1,0 s): puxa a manga, aponta o antebraço para a frente e dispara, com recuo.
- FallenStar (3,2 s, impacto em 2,5 s), ATAQUE DE ASSINATURA: junta as palmas na frente do peito, dedos esticados (0 a 1,0 s); abre as mãos e ergue a direita ao céu, levitando meio metro (1,0 a 2,2 s); baixa o braço em 2,5 s.
- Combo (3,0 s, impactos em 0,8 s, 1,4 s e 2,3 s): estocada com a barra preta da manga (0,8 s), chute giratório (1,4 s), levanta a palma, segura, e bate o ar para baixo (2,3 s). A pausa antes do último golpe tem que enganar quem desvia cedo.
- Delayed (2,4 s, impacto em 1,8 s): ergue a mão aberta na direção do jogador, e para, sem piscar; só a capa se mexe; fecha em 1,8 s.
- Exposed (2,0 s), a brecha para o jogador bater: leva a mão ao rosto, os olhos falhando; cai sobre um joelho com a outra mão no chão. Volta à pose do Idle no fim.
- Transform (3,0 s, não é loop), a cena mais importante:
  0,0 a 0,8 s: leva o golpe e cai para trás; fica um instante imóvel no chão.
  0,8 a 1,6 s: se levanta sem usar as mãos, reto, como puxado por um fio.
  1,6 a 2,3 s: sobe no ar de braços abertos, capa esvoaçando, cabeça baixa olhando para o jogador.
  2,3 a 3,0 s: junta as palmas, fecha os olhos e desce reto pelo chão até sumir.

OSSOS
Root, Body (filho do Root), Torso, Head, Arm_L, Arm_R, Hand_L, Hand_R, Rod, Leg_L, Leg_R, Collar e Cloak_01 a Cloak_06.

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
Agora crie a segunda forma do mesmo chefe: todos os seis corpos em ação: o líder flutuando no centro e os outros cinco em formação em volta dele, num único modelo. Nome do arquivo: Reigan_Fase2.
Siga o mesmo estilo e TODAS as regras técnicas do Reigan_Fase1 (mude só o limite: até 12.000 triângulos).

VISUAL
- SEIS CORPOS num só modelo, todos com a mesma capa preta de gotas vermelhas, cabelo laranja, piercings e olhos roxos em espiral. Conjunto com cerca de 7 m de largura.
- No centro e no alto, flutuando a 2 m do chão, o líder da fase 1, com a capa aberta e as barras pretas em volta como uma auréola.
- No chão, em arco: (1) um gigante gordo e largo; (2) um careca com três rostos e seis braços mecânicos; (3) um de cabelo comprido liso; (4) um de rabo de cavalo; (5) um de cabelo espetado para trás e rosto largo.
- Cada corpo com silhueta bem diferente, para reconhecer de longe.
- Tem que dar para reconhecer na hora que é o personagem da fase 1.

LUTA
- Valem as mesmas regras de LUTA da fase 1, agora com mais peso e violência.

ANIMAÇÕES
- Idle (loop, cerca de 3 s): o líder sobe e desce no ar; os cinco respiram fora de sincronia, todos olhando para o jogador.
- Walk (loop, cerca de 1,2 s): o líder desliza no ar e os cinco andam em formação.
- Hit (0,4 s): a cabeça recua e volta.
- UniversalPull (2,1 s, impacto em 1,5 s): os seis esticam o braço juntos e puxam.
- DivinePush (1,9 s, impacto em 1,2 s): o líder abre os braços e os cinco se agacham protegendo o rosto.
- SpiritMissile (1,6 s, impacto em 1,0 s): o de seis braços avança e dispara de todos eles.
- FallenStar (3,9 s, impactos em 2,3 s e 3,1 s), ATAQUE DE ASSINATURA: os cinco ajoelham e juntam as palmas; o líder sobe mais alto e ergue as mãos; baixa o braço em 2,3 s e abre os dois com força em 3,1 s.
- Combo (3,5 s, impactos em 0,8 s, 1,3 s, 1,8 s e 2,8 s): o de rabo de cavalo golpeia (0,8 s), o de cabelo comprido golpeia (1,3 s), o de seis braços golpeia (1,8 s), todos recuam, param, e o gigante cai com o corpo (2,8 s). A pausa antes do último golpe tem que enganar quem desvia cedo.
- Delayed (2,6 s, impacto em 2,0 s): os seis apontam a mão para o jogador ao mesmo tempo, e param, sem piscar; atacam juntos em 2,0 s.
- Exposed (2,0 s), a brecha para o jogador bater: os cinco caem no chão como marionetes sem fio; o líder desce, apoiado num joelho; todos se levantam no fim. Volta à pose do Idle no fim.
- Death (2,5 s, não é loop): se ergue, cambaleia e desaba; termina caído no chão.
- Emerge (3,0 s, não é loop), a continuação do Transform da fase 1:
  0,0 a 0,6 s: todos escondidos debaixo do chão.
  0,6 a 1,3 s: os cinco sobem do chão um a um, retos e de cabeça baixa, em ritmo lento.
  1,3 a 1,9 s: o líder sobe no meio e continua subindo até flutuar acima deles.
  1,9 a 2,6 s: os seis levantam a cabeça e abrem os olhos ao mesmo tempo; o líder abre os braços e as barras formam a auréola.
  2,6 a 3,0 s: assentam exatamente na primeira pose do Idle.

OSSOS
Root, Leader_Body, Leader_Torso, Leader_Head, Leader_Arm_L, Leader_Arm_R, Leader_Cloak, Halo e, para cada um dos cinco corpos (B1 a B5): Body, Torso, Head, Arm_L, Arm_R, Leg_L, Leg_R. O corpo de seis braços tem mais 4 ossos de braço. Os ossos Body de todos são filhos do Root.
```
