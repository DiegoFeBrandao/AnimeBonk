# Shirozu, the Pale Founder — chefe da Vila dos Fundadores

Aprovado pelo Diego em 2026-12-28. Saga ninja (Fase 1), Mapa 1, id do mapa `VilaFundadores`. Id do chefe: `Shirozu`.
**Status:** só no papel. Falta o Diego gerar os 2 modelos no Claude Design e me enviar; nada foi feito no Studio.

## Pedido do Diego
- Algo parecido com o Orochimaru, com uma **segunda forma que vira uma serpente branca grande**.
- Uma **animação legal de transformação** na virada para a fase 2.
- Personagem **nosso**. Não usar: cabelo preto comprido, marcas roxas nos olhos, corda roxa na cintura, língua comprida, espada
  saindo da boca, nem o nome do personagem.

## História
Quinto fundador da vila, expulso por experimentos proibidos e apagado da história. Por isso só há quatro estátuas atrás da arena.

## Números e ataques (base: linha do Orochimaru na planilha `Bosses_AnimeBonk.xlsx`)
Vida 1200 / 2000 (o jogo multiplica por `Config.ChefeHpMult`), velocidade 4. Todo ataque tem aviso no chão e só acerta com a área cheia.

| Ataque | Clipe | Fase 1 (aviso / dano) | Fase 2 (aviso / dano) |
|---|---|---|---|
| Emboscada subterrânea | `Ambush` | 3 círculos (1,5 s / 25) | 5 círculos + poça de veneno (1,2 s / 35) |
| Leque de serpentes | `SerpentFan` | 3 serpentes de energia (1,0 s / 15) | 5, perseguindo mais (1,0 s / 20) |
| Constrição | `Constrict` | círculo em volta, prende 2 s (2,0 s / 10) | prende com dano contínuo (1,5 s / 8) |
| **A Quinta Badalada** (assinatura) | `FifthBell` | 5 círculos: 4 marcados um a um + 1 no jogador; todos estouram juntos (2,5 s / 35) | 5 anéis em volta do chefe, com vãos seguros entre eles (2,3 s / 45) |
| Combo | `Combo` | 3 golpes, o último atrasado (impactos em 0,8, 1,4 e 2,3 s) | 4 golpes, o último atrasado (0,8, 1,3, 1,8 e 2,8 s) |
| Golpe atrasado | `Delayed` | arma, congela e acerta em 1,8 s | arma, congela e acerta em 2,0 s |
| Exposto (brecha, não é ataque) | `Exposed` | 2,0 s sem agir | 2,0 s sem agir |

Combo, golpe atrasado e brecha: regras em `combate.md`; dano a definir no teste.

### Ataque de assinatura: A Quinta Badalada
Pedido do Diego em 2026-12-28; não está na planilha. **Tempos, dano e área são proposta minha, ajustar no teste.**
- **Ideia:** Ele é o quinto fundador, o que a vila apagou. Quatro badaladas são dos outros; a quinta é a dele. Do chão sobem serpentes brancas de energia.
- **Efeitos (Roblox):** Cada toque solta uma onda índigo mais grave que a anterior. No quinto, silêncio de um instante e serpentes brancas sobem de todas as áreas.
- **Uso (proposta):** mais raro que os outros; a cada 3 ataques normais, com o nome do golpe na tela.

## Transformação (≈ 6 s; começa quando a vida da fase 1 acaba)
| Tempo | Clipe | O que acontece | Efeitos (feitos no Roblox) |
|---|---|---|---|
| 0,0–0,8 s | `Transform` (fase 1) | Leva o golpe final, crava o cajado e cai de joelho | sino toca rachado, onda índigo no chão |
| 0,8–1,6 s | `Transform` | Leva as mãos ao rosto, treme, e a meia máscara se solta e cai | rachaduras de luz dourada no corpo |
| 1,6–2,4 s | `Transform` | Sobe no ar, corpo arqueado para trás, braços abertos | fitas de escamas brancas giram e fecham um casulo |
| 2,4–3,0 s | `Transform` | Encolhe em posição fetal e afunda no chão dentro do casulo | clarão branco esconde a troca de modelo; silêncio |
| 3,0–3,5 s | `Emerge` (fase 2) | Serpente ainda debaixo da terra | chão treme, círculo de rachaduras cresce |
| 3,5–4,1 s | `Emerge` | A cabeça explode do chão na vertical, boca fechada | pedras, poeira e pedaços do casulo voam |
| 4,1–4,9 s | `Emerge` | O corpo sobe em espiral e se enrola na base | escamas brancas caindo, brilho índigo nas bordas |
| 4,9–5,6 s | `Emerge` | Cabeça recua, coroa de chifres se abre, rugido para a frente | o sino do pescoço toca, onda de choque, câmera treme |
| 5,6–6,0 s | `Emerge` | Assenta na pose do `Idle` | olhos dourados acendem, barra de vida da fase 2 enche |

Regras no jogo: chefe invulnerável e sem atacar durante a cena; o rugido empurra quem estiver perto, com aviso no chão e sem dano.

## A fazer no jogo quando os modelos chegarem
- Importar os 2 GLBs, corrigir as animações (`docs/ferramentas/corrigir-animacao-importada.luau`) **antes** de publicá-las.
- `ChefeSystem`: trocar de modelo na virada de fase (hoje só muda a cor do contorno) e tocar a cena acima.
- Definição em `ChefesSagas`, reaproveitando os ataques do `XamaBrejo`, que fica guardado para outro mapa.
- Comando Qa e botão no Admin para invocar o chefe e forçar a transformação.
- Modelo provisório da fase 2, se precisar: `Modelos/Chefes/SerpenteBranca`.

---

## Prompt 1 — fase 1 (colar no Claude Design)

```
Crie um personagem 3D original, chefe de um jogo Roblox: "Shirozu, the Pale Founder". Nome do arquivo: Shirozu_Fase1.

ESTILO
- Blocky, estilo avatar R6 do Roblox, igual ao Forgetful_Monk que você já fez: cabeça, tronco, 2 braços e 2 pernas em blocos
  retangulares, cores chapadas em textura-paleta, detalhes como peças de geometria (não pintados).
- Personagem original. NÃO use: cabelo preto comprido, marcas roxas nos olhos, corda roxa na cintura, língua comprida ou espada
  saindo da boca.

QUEM É
O quinto fundador de uma vila de sineiros e astrônomos, expulso por experimentos proibidos com serpentes. Elegante, frio, ameaçador.

VISUAL
- Alto e magro para o padrão blocky, cerca de 3 m de altura. Pele cinza-clara (#D5D8DC).
- Cabelo branco (#F2F2F0) preso num coque alto com um grampo de bronze.
- Meia máscara de serpente em bronze (#A9743A) cobrindo a metade esquerda do rosto. Olhos dourados (#F2C230).
- Manto índigo (#2B2F6B) rasgado na barra, com gola alta, mangas largas e borda de escamas brancas; detalhes de bronze.
- No peito, uma rosa dos ventos de bronze riscada ao meio.
- Na mão direita, um cajado de madeira escura com um sino de bronze rachado na ponta e uma serpente branca esculpida enrolada nele.

LUTA (o combate é difícil e baseado em ler o corpo do chefe e desviar na hora certa; vale para TODOS os ataques)
- Cada ataque tem uma preparação com silhueta própria: só de olhar a pose, de longe e de cima, dá para saber qual golpe vem.
- Preparação lenta e clara, golpe muito rápido (no máximo 0,15 s da pose armada até o impacto) e recuperação pesada depois
  (0,4 s ou mais), em que ele ainda não consegue agir.
- Os segundos de impacto indicados abaixo são exatos: o jogo usa esses tempos para acertar o jogador.
- O corpo inteiro participa do golpe: pés, quadril, tronco e só então o braço. Nada de mexer só o braço.

ANIMAÇÕES (um clipe separado e nomeado para cada)
- Idle (loop, 2 a 3 s): parado, ombros respirando, cabeça inclinando devagar como uma cobra, sino balançando.
- Walk (loop, cerca de 1 s): desliza com passos curtos, tronco quase imóvel, manto ondulando.
- Hit (0,4 s): recua o ombro e volta.
- Ambush (2,3 s, impacto em 1,5 s): gira o manto e mergulha no chão até sumir (0 a 0,6 s); fica oculto; irrompe de baixo com o
  cajado erguido em 1,5 s; volta à pose do Idle.
- SerpentFan (1,6 s, impacto em 1,0 s): puxa o cajado para trás e varre da direita para a esquerda, soltando em 1,0 s.
- Constrict (2,6 s, impacto em 2,0 s): crava o cajado, abre os braços devagar e fecha as mãos com força em 2,0 s, como se apertasse algo.
- FifthBell (3,2 s, impacto em 2,5 s), ATAQUE DE ASSINATURA: bate o cajado no chão quatro vezes, no ritmo (0,4, 0,8, 1,2 e 1,6 s), cada batida mais forte, com o sino balançando; ergue o cajado bem alto com as duas mãos, segura, e dá a quinta batida com o corpo inteiro em 2,5 s.
- Combo (3,0 s, impactos em 0,8 s, 1,4 s e 2,3 s): estocada com a ponta do cajado (0,8 s), volta girando com o cajado na horizontal (1,4 s), segura o cajado no alto e desce de cima para baixo (2,3 s). A pausa antes do último golpe tem que enganar quem desvia cedo.
- Delayed (2,4 s, impacto em 1,8 s): ergue o cajado para trás como se fosse bater já, e para; só a cabeça se inclina e o sino balança em silêncio; o golpe desce seco em 1,8 s.
- Exposed (2,0 s), a brecha para o jogador bater: apoia todo o peso no cajado, cabeça baixa, máscara torta, respirando com dificuldade. Volta à pose do Idle no fim.
- Transform (3,0 s, não é loop), a cena mais importante:
  0,0 a 0,8 s: leva um golpe, crava o cajado no chão e cai sobre um joelho.
  0,8 a 1,6 s: leva as mãos ao rosto, o corpo treme cada vez mais, e a meia máscara se solta e cai no chão.
  1,6 a 2,4 s: é erguido no ar, corpo arqueado para trás, braços abertos, cabeça para o céu; o manto se abre em tiras.
  2,4 a 3,0 s: se encolhe em posição fetal de uma vez e afunda no chão até sumir por completo.

OSSOS
Root, Body (filho do Root; é ele que sobe, desce e afunda), Torso, Head, Mask, Arm_L, Arm_R, Leg_L, Leg_R, Staff, Bell, Hair e 3 ou 4
ossos para as tiras do manto. A máscara e o cajado precisam de osso próprio.

REGRAS TÉCNICAS (se alguma não for possível, me avise qual e por quê, em vez de adaptar em silêncio)
- GLB com textura embutida: um Shirozu_Fase1_Base.glb (malha + esqueleto em repouso) e um Shirozu_Fase1_<Animacao>.glb por animação.
- Até 5.000 triângulos. Malhas fechadas, com volume, normais para fora. Todas as cores em textura (não só cor de material).
- glTF puro: metros, eixo Y para cima, frente virada para +Z, pivô no chão, no centro. Transformações aplicadas.
- Toda animação em ossos, com keyframes gravados a 30 fps: sem IK, constraints nem shape keys. NÃO anime a escala dos ossos (o Roblox
  ignora): para sumir, mova o osso Body para baixo do chão.
- Osso Root sempre parado na origem. Ossos com rotação 0 e escala 1 no repouso (T-pose ou A-pose). Até 4 ossos por vértice.
- Loops perfeitos no Idle e no Walk. Todo clipe começa no tempo 0; todos, menos o Transform, começam e terminam na pose do Idle.
- Não inclua partículas, brilhos, luzes nem câmeras: os efeitos serão feitos no Roblox. Entregue uma ficha .json de efeitos por
  clipe: o que aparece, cores em hex, tamanho em metros, de qual osso nasce, quando começa e quanto dura.
- Inclua um manifest.json: triângulos, tamanho em metros, lista de ossos e, por clipe, duração, se é loop e o segundo do impacto.
```

## Prompt 2 — fase 2 (colar na MESMA conversa, depois do prompt 1)

```
Agora crie a segunda forma do mesmo chefe: Shirozu transformado numa serpente branca gigante. Nome do arquivo: Shirozu_Fase2.
Siga o mesmo estilo e TODAS as regras técnicas do Shirozu_Fase1 (mude só o limite: até 8.000 triângulos).

ESTILO
- A mesma linguagem blocky do Forgetful_Monk: corpo em segmentos grossos e retangulares, cabeça em blocos, cores chapadas. Não faça
  uma cobra lisa e realista.

VISUAL
- Serpente branca (#F2F2F0) enorme e imponente: enrolada na base e com a parte da frente erguida. Cabeça a cerca de 5 m do chão,
  base enrolada com cerca de 6 m de largura.
- Placas de escama com borda índigo (#2B2F6B) descendo pelas costas; barriga cinza-clara (#D5D8DC).
- Coroa de chifres de bronze (#A9743A) em volta da cabeça, que abre e fecha como um leque.
- Olhos dourados (#F2C230), presas grandes, boca que abre bem. A metade esquerda do rosto lembra a máscara da fase 1.
- O sino rachado pendurado no pescoço por tiras do manto índigo rasgado. Tem que dar para ver que é o mesmo personagem.

LUTA
- Valem as mesmas regras de LUTA da fase 1, agora com mais peso e violência.

ANIMAÇÕES
- Idle (loop, cerca de 3 s): o corpo ondula, a cabeça balança devagar, o sino se move com atraso.
- Walk (loop, cerca de 1,2 s): rasteja em S, cabeça estável olhando para a frente.
- Hit (0,4 s): a cabeça recua e volta.
- Ambush (2,0 s, impacto em 1,2 s): mergulha de cabeça no chão até sumir (0 a 0,5 s); irrompe na vertical em 1,2 s; volta ao Idle.
- SerpentFan (1,6 s, impacto em 1,0 s): recua a cabeça, abre a boca e lança para a frente em 1,0 s, varrendo de um lado a outro.
- Constrict (2,1 s, impacto em 1,5 s): o corpo se abre num círculo largo e aperta de uma vez em 1,5 s.
- FifthBell (3,0 s, impacto em 2,3 s), ATAQUE DE ASSINATURA: ergue o pescoço e joga a cabeça de um lado a outro quatro vezes, tocando o sino (0,4, 0,8, 1,2 e 1,6 s); sobe ao máximo, com a coroa aberta, e desce batendo o sino no chão em 2,3 s.
- Combo (3,5 s, impactos em 0,8 s, 1,3 s, 1,8 s e 2,8 s): bote curto (0,8 s), cabeçada para a esquerda (1,3 s), cabeçada para a direita (1,8 s), recua o pescoço todo, segura, e dá um bote longo (2,8 s). A pausa antes do último golpe tem que enganar quem desvia cedo.
- Delayed (2,6 s, impacto em 2,0 s): recua a cabeça em S e abre a boca; congela com as presas à mostra e a coroa tremendo; o bote sai em 2,0 s.
- Exposed (2,0 s), a brecha para o jogador bater: a cabeça cai no chão com a boca entreaberta e a coroa fechada; o sino bate no chão; tenta se erguer e escorrega. Volta à pose do Idle no fim.
- Death (2,5 s, não é loop): ergue a cabeça, se contorce, a coroa fecha e o corpo desaba; termina caída no chão.
- Emerge (3,0 s, não é loop), a continuação do Transform da fase 1:
  0,0 a 0,5 s: totalmente escondida debaixo do chão.
  0,5 a 1,1 s: a cabeça explode do chão na vertical, rápida, com a boca fechada e a coroa fechada.
  1,1 a 1,9 s: o corpo sobe atrás em espiral e se enrola na base.
  1,9 a 2,6 s: a cabeça recua, a coroa de chifres se abre inteira e ela ruge para a frente, com o sino balançando forte.
  2,6 a 3,0 s: assenta exatamente na primeira pose do Idle.

OSSOS
Root, Body (filho do Root; é ele que sobe e desce), 10 a 14 ossos em corrente ao longo do corpo (Spine_01, Spine_02...), Head, Jaw,
Crown_L, Crown_R, Bell e 2 ossos para as tiras do manto.
```
