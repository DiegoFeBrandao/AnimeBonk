# Magoro, Lord of the Endless War — chefe da Fase 1 (referência: Madara Uchiha)

Fase Final, Vale do Fim (`ValeDoFim`). **Status (2026-12-28):** 2ª versão dos prompts; aguardando os modelos do Diego. Nada feito no Studio.
Pedido do Diego: o mais perto possível da referência da planilha; se vier advertência do Roblox, ele troca.
**O que muda em relação à referência:** nome; sem o símbolo do clã; olhos vermelhos com três luas crescentes no lugar do desenho original; leque com uma lua no lugar das vírgulas.

## Números e ataques (planilha `Bosses_AnimeBonk.xlsx`)
Vida 3000 / 5000, velocidade 6. É o chefe final da Fase 1: o mais imponente de todos. Todo ataque tem aviso no chão. Entre parênteses: aviso / dano. Regras de luta em `combate.md`.

| Ataque | Clipe | Fase 1 | Fase 2 |
|---|---|---|---|
| Lança de energia | `EnergyLance` | linha reta (1,0 s / 40) | três em leque, perseguindo (1,0 s / 40) |
| Terremoto | `Earthquake` | anéis em volta (2,0 s / 30) | anel + rachaduras com dano (2,0 s / 30) |
| Teleporte | `Flicker` | círculo no destino + 3 marcas (1,5 s / 25) | destino + clone (1,0 s / 25) |
| **Meteoros Gêmeos** (assinatura, números meus) | `TwinMeteors` | círculo gigante, e um segundo círculo no mesmo lugar logo depois (3,0 s e 4,2 s / 55) | três meteoros em sequência em lugares diferentes, deixando fogo (2,5, 3,7 e 4,9 s / 65) |
| Combo | `Combo` | 3 golpes, o último atrasado (0,8, 1,4 e 2,3 s) | 4 golpes, o último atrasado (0,8, 1,3, 1,8 e 2,8 s) |
| Golpe atrasado | `Delayed` | arma, congela e acerta em 1,8 s | arma, congela e acerta em 2,0 s |
| Exposto (brecha) | `Exposed` | 2,0 s sem agir | 2,0 s sem agir |

**Meteoros Gêmeos:** Ele puxa um meteoro do céu. Quando o jogador acha que escapou, vem o segundo.

## Transformação (6 s; começa quando a vida da fase 1 acaba; chefe invulnerável)
| Tempo | Clipe | O que acontece | Efeitos (feitos no Roblox) |
|---|---|---|---|
| 0,0–0,8 s | `Transform` | A placa do peito se parte e cai; ele olha a armadura quebrada e começa a rir. | Som de metal quebrando. |
| 0,8–1,6 s | `Transform` | Abre os braços e ri alto, cabeça para trás; a foice e o leque caem no chão. | O céu fica vermelho e a lua aparece enorme. |
| 1,6–2,3 s | `Transform` | O corpo se arqueia no ar, puxado pelo peito; as placas da armadura se soltam uma a uma e o cabelo se levanta todo. | Dez fios grossos de energia escura giram e o envolvem. |
| 2,3–3,0 s | `Transform` | Se fecha em posição fetal e afunda no chão até sumir. | Um casulo negro fecha e esconde a troca; escuridão quase total. |
| 3,0–3,6 s | `Emerge` | Totalmente escondido debaixo do chão. | Só a lua ilumina o vale. |
| 3,6–4,2 s | `Emerge` | As dez caudas saem do chão em círculo, uma atrás da outra, como pilares. | Terra e pedras sobem a cada cauda. |
| 4,2–4,9 s | `Emerge` | As caudas se abrem como uma flor e ele sobe do centro, encolhido. | Energia negra escorre para o chão. |
| 4,9–5,6 s | `Emerge` | Se abre no ar, ergue a cabeça e o terceiro olho se abre; as esferas entram em círculo e o cajado chega na mão. | Clarão branco em anel, a lua fica vermelha; câmera treme. |
| 5,6–6,0 s | `Emerge` | Assenta exatamente na primeira pose do Idle. | A vida da fase 2 enche. |

---

## Prompt 1 — fase 1 (conversa nova no Claude Design, com o Forgetful_Monk anexado)

```
Crie um personagem 3D para o meu jogo de Roblox, um chefe inspirado no gênero de anime ninja: "Magoro, Lord of the Endless War". Nome do arquivo: Magoro_Fase1.

ESTILO
- Blocky, estilo avatar R6 do Roblox, igual ao Forgetful_Monk anexado: cabeça, tronco, 2 braços e 2 pernas em blocos
  retangulares, cores chapadas em textura-paleta, detalhes como peças de geometria (não pintados).
- É um NINJA HUMANO de anime shonen: não transforme em robô, animal, estátua nem cavaleiro. Cabelo, roupa e arma são o mais
  importante; siga o VISUAL à risca.
- Jogo para todas as idades: sem sangue, sem ferimentos e sem violência gráfica. Os golpes são de fantasia, com poses exageradas.

QUEM É
Lenda da guerra entre clãs, o ninja mais forte que o vale já viu. Orgulhoso, luta sorrindo e só se anima com adversário à altura.

VISUAL
- Homem alto e imponente, cerca de 3,2 m de altura, peito aberto, sorriso de desprezo. Pele clara (#E3C9B0).
- CABELO PRETO muito comprido e espetado (#15151B), até a cintura, em blocos grossos, com uma franja cobrindo o olho direito.
- Olhos vermelhos (#D11F2A) com três luas crescentes pretas, olheiras marcadas.
- ARMADURA VERMELHA DE SAMURAI (#9E1F24): placas em camadas no peito, nos ombros e nas coxas, por cima de roupa azul-escura (#1E2238) de manga comprida; luvas pretas e sandálias ninja.
- LEQUE DE GUERRA gigante nas costas, em forma de cabaça achatada, de madeira clara com borda roxa e uma lua crescente preta; preso por uma corrente. Foice de cabo longo na mão direita.

MARCAS PRÓPRIAS DO PERSONAGEM (mantenha exatamente estas; não use nomes, logos nem símbolos de nenhuma obra)
- Três luas crescentes nos olhos.
- Lua crescente no leque, no manto e no cajado.
- Nenhum símbolo de clã.

LUTA (o combate é difícil e baseado em ler o corpo do chefe e desviar na hora certa; vale para TODOS os ataques)
- Cada ataque tem uma preparação com silhueta própria: só de olhar a pose, de longe e de cima, dá para saber qual golpe vem.
- Preparação lenta e clara, golpe muito rápido (no máximo 0,15 s da pose armada até o impacto) e recuperação pesada depois
  (0,4 s ou mais), em que ele ainda não consegue agir.
- Os segundos de impacto indicados abaixo são exatos: o jogo usa esses tempos para acertar o jogador.
- O corpo inteiro participa do golpe: pés, quadril, tronco e só então o braço. Nada de mexer só o braço.

ANIMAÇÕES (um clipe separado e nomeado para cada)
- Idle (loop, 3 s): braços cruzados, queixo erguido, cabelo balançando ao vento.
- Walk (loop, cerca de 1,1 s): caminha com calma e desprezo, foice no ombro.
- Hit (0,4 s): o rosto vira com o golpe; ele volta sorrindo.
- EnergyLance (1,6 s, impacto em 1,0 s): gira a foice, recua o braço e lança a energia numa estocada em 1,0 s.
- Earthquake (2,7 s, impacto em 2,0 s): puxa o leque das costas, ergue com as duas mãos e bate no chão em 2,0 s.
- Flicker (2,2 s, impacto em 1,5 s): some afundando no chão (0 a 0,4 s), fica oculto, e sai com um chute giratório em 1,5 s.
- TwinMeteors (5,0 s, impactos em 3,0 s e 4,2 s), ATAQUE DE ASSINATURA: faz um sinal com as duas mãos (0 a 0,8 s); ergue os braços ao céu como quem puxa algo pesado (0,8 a 2,6 s); baixa os braços em 3,0 s; ri, ergue uma mão só e baixa em 4,2 s.
- Combo (3,0 s, impactos em 0,8 s, 1,4 s e 2,3 s): corte de foice (0,8 s), chute alto (1,4 s), pula girando o leque, segura no ar, e bate no chão (2,3 s). A pausa antes do último golpe tem que enganar quem desvia cedo.
- Delayed (2,4 s, impacto em 1,8 s): encosta a foice no ombro e chama o jogador com a mão, sorrindo; para; o corte sai em 1,8 s.
- Exposed (2,0 s), a brecha para o jogador bater: cai sobre um joelho, a mão cobrindo o olho direito, a armadura rachada, respirando com raiva. Volta à pose do Idle no fim.
- Transform (3,0 s, não é loop), a cena mais importante:
  0,0 a 0,8 s: a placa do peito se parte e cai; ele olha a armadura quebrada e começa a rir.
  0,8 a 1,6 s: abre os braços e ri alto, cabeça para trás; a foice e o leque caem no chão.
  1,6 a 2,3 s: o corpo se arqueia no ar, puxado pelo peito; as placas da armadura se soltam uma a uma e o cabelo se levanta todo.
  2,3 a 3,0 s: se fecha em posição fetal e afunda no chão até sumir.

OSSOS
Root, Body (filho do Root), Torso, ChestPlate, Head, Hair_01 a Hair_05, Arm_L, Arm_R, Hand_L, Hand_R, Shoulder_L, Shoulder_R, Leg_L, Leg_R, Scythe, Fan. A placa do peito, as ombreiras, a foice e o leque precisam se soltar.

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
Agora crie a segunda forma do mesmo chefe: a forma divina: ele absorveu a besta de dez caudas e virou um deus pálido que flutua. Nome do arquivo: Magoro_Fase2.
Siga o mesmo estilo e TODAS as regras técnicas do Magoro_Fase1 (mude só o limite: até 12.000 triângulos).

VISUAL
- O mesmo homem, agora divino, cerca de 4 m, flutuando a 1 m do chão. Pele branca-acinzentada (#DAD8DC).
- CABELO BRANCO comprido e espetado (#F1F0EC), dois CHIFRES grandes saindo da testa, e um terceiro olho vermelho aberto no meio da testa.
- Manto branco comprido e aberto (#EFEBE0) com desenhos pretos em lua crescente e gola alta; peito com marcas pretas em espiral.
- Um disco de ESFERAS NEGRAS (dez) flutuando atrás das costas, em círculo.
- Cajado preto comprido com uma lua crescente em cada ponta.
- DEZ CAUDAS de energia, grossas e em blocos, cinza-escuras (#3A3440) com pontas claras, abertas em leque atrás dele. Largura total de cerca de 7 m.
- Tem que dar para reconhecer na hora que é o personagem da fase 1.

LUTA
- Valem as mesmas regras de LUTA da fase 1, agora com mais peso e violência.

ANIMAÇÕES
- Idle (loop, cerca de 3 s): flutua subindo e descendo, caudas ondulando, esferas girando devagar.
- Walk (loop, cerca de 1,2 s): desliza no ar inclinado para a frente, caudas para trás.
- Hit (0,4 s): a cabeça recua e volta.
- EnergyLance (1,6 s, impacto em 1,0 s): três esferas vão para a frente da mão, e ele aponta.
- Earthquake (2,7 s, impacto em 2,0 s): ergue as dez caudas e crava todas no chão em 2,0 s.
- Flicker (1,7 s, impacto em 1,0 s): some afundando e reaparece girando o cajado.
- TwinMeteors (5,7 s, impactos em 2,5 s, 3,7 s e 4,9 s), ATAQUE DE ASSINATURA: sobe de braços abertos na frente da lua; puxa com a direita (2,5 s), com a esquerda (3,7 s) e com as duas juntas e as caudas (4,9 s).
- Combo (3,5 s, impactos em 0,8 s, 1,3 s, 1,8 s e 2,8 s): corte com uma ponta do cajado (0,8 s), corte com a outra (1,3 s), caudas varrem de lado (1,8 s), sobe com o cajado erguido, segura no ar, e desce em mergulho (2,8 s). A pausa antes do último golpe tem que enganar quem desvia cedo.
- Delayed (2,6 s, impacto em 2,0 s): aponta o cajado para o jogador e as dez caudas se armam como escorpião; tudo congela; atacam em 2,0 s.
- Exposed (2,0 s), a brecha para o jogador bater: as esferas caem no chão e as caudas murcham; ele desce até tocar o chão com um joelho, uma mão no terceiro olho. Volta à pose do Idle no fim.
- Death (2,5 s, não é loop): se ergue, cambaleia e desaba; termina caído no chão.
- Emerge (3,0 s, não é loop), a continuação do Transform da fase 1:
  0,0 a 0,6 s: totalmente escondido debaixo do chão.
  0,6 a 1,2 s: as dez caudas saem do chão em círculo, uma atrás da outra, como pilares.
  1,2 a 1,9 s: as caudas se abrem como uma flor e ele sobe do centro, encolhido.
  1,9 a 2,6 s: se abre no ar, ergue a cabeça e o terceiro olho se abre; as esferas entram em círculo e o cajado chega na mão.
  2,6 a 3,0 s: assenta exatamente na primeira pose do Idle.

OSSOS
Root, Body (filho do Root), Torso, Head, ThirdEye, Hair_01 a Hair_04, Arm_L, Arm_R, Hand_L, Hand_R, Leg_L, Leg_R, Robe_01 a Robe_04, Staff, OrbRing, Orb_01 a Orb_10 e Tail_01 a Tail_10 com 2 ossos cada.
```
