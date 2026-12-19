# Importação dos modelos 3D (Claude Design → Roblox)

Combinado em 2026-11-26. O Diego criou no Claude Design objetos 3D (baús, recursos, chakra stones,
estruturas) e personagens com animações e VFX. Nada foi importado ainda.

## O que existe do lado do Diego

- **Objetos**: a maioria tem animação própria (ex.: baú com `Closed` e `Open`).
- **Personagens**: `Idle`, `Walk`, `BasicAttack`, `Hit`, `Skill1`, `Skill2`, `Skill3`, `Ultimate`, `Victory`.
- **VFX**: detalhes de efeito por skill.
- O Claude Design oferece download em **GLB** ou **OBJ**. Decisão: **GLB** (OBJ não leva esqueleto,
  animação nem textura embutida), um GLB por modelo com todas as animações dentro.

## Onde estão os arquivos (2026-11-30)

- Export recebido: `AnimeBonk_Mapa_Todos_Roblox.zip` (só objetos do mapa, 23 modelos; personagens ainda não).
- **GLBs fora do repositório** (pesados, ~258 MB): `C:\dev\Pessoal\games\AnimeBonk-modelos\objetos\<Modelo>\`
  — `<Modelo>_Base.glb` (malha + esqueleto em repouso) + um `<Modelo>_<Animacao>.glb` por animação.
- **No repositório** (`arte/modelos-3d/`): `manifest.json` (dados de cada modelo: caixa, pivô, animações),
  `LEIA-ME.txt` do export e `vfx/` (fichas `.json` e descrições `.txt` dos efeitos, refeitos no jogo).
- Nomes com referência a terceiros (jaulas) ficam por enquanto; lista em `docs/antes-do-lancamento.md`.

## Como importar (aprendido com o Chest, 2026-11-30)

- Import 3D com a unidade **"medidor" (Meter)**; em "quadrícula" (Stud) o modelo chega ~3,57× menor.
- Cada GLB vira um `Model` próprio (o importador sempre traz a malha junto). Os `_<Animacao>.glb` servem só pra
  trazer a animação: ela chega como `KeyframeSequence` em `ServerStorage/RBX_ANIMSAVES/<Modelo>/`, ligada ao
  modelo pelo `ObjectValue AnimSaves`. Depois de publicar, as cópias extras são apagadas; fica só o `_Base`.
- **O importador estraga as poses (corrigir antes de publicar):**
  1. grava um deslocamento fixo nos ossos (no Chest: +2,68 studs em Z na tampa) → subtrair de todos os quadros
     o deslocamento do 1º quadro (a animação começa em repouso);
  2. gira o rig 180° em Y (frente do glTF ≠ frente do Roblox) mas não as poses → conjugar cada pose:
     `Ry(180) * pose * Ry(180):Inverse()`.
  Ordem: 1 depois 2. Conferido no Chest: tampa encaixada, Idle levanta até ~17°, Open abre até ~128° pra trás.
- **Export v2 (2026-12-12, `AnimeBonk_Mapa_Todos_Roblox_2.zip`, glTF puro com frente +Z):** testado com o Chest e
  as 2 correções **continuam necessárias**. O importador gira malha e ossos 180° (a dobradiça vai pra +Z e a
  fechadura fica na frente do Roblox, -Z), mas deixa as chaves da animação no espaço do glTF: a tampa chega com
  -2,68 studs em Z e gira pra dentro do baú. "Keep Zero Influence Bones" não mudou nada (o `Root` vem dos dois
  jeitos). A prévia do importador sempre mostra a animação errada. Nos modelos do export v2 o `GiroY` deve ser 0
  (confirmar ao ligar o primeiro no jogo). Fluxo: o Diego importa em lotes sem publicar, o Claude corrige as
  `KeyframeSequence`, o Diego confere e publica.
- **Correção exata (2026-12-13, substitui as 2 correções acima nos próximos modelos):** script em
  `docs/ferramentas/corrigir-animacao-importada.luau`. Por osso: `P' = T⁻¹ · Ry(180) · (T · P) · Ry(180)⁻¹`, com
  T = posição de repouso do osso no Roblox (identidade no `Root`). Não depende de a animação começar em repouso nem
  de os ossos só girarem. Conferido no Challenge_Totem contra a pasta `verificacao/` do export (Seg_1: +8,4° Y /
  −1,9° Z no glTF → +8,4° / +1,9° no Roblox, deslocamento zero). Guarda o original em `ServerStorage/AnimOriginal`
  e marca o atributo `Corrigida`. **Ordem: importar → Claude corrige → só então publicar** (publicar antes sai sem
  correção, aconteceu no 1º envio do Totem).
- **Challenge_Totem (2026-12-13):** `Challenge_Totem_Idle` = `rbxassetid://82000868453412`,
  `Challenge_Totem_Challenge` = `rbxassetid://126613463666449`. Molde `ReplicatedStorage/Moldes/Objetos/ChallengeTotem`
  reduzido com `ScaleTo` pra 16 studs (escala 0,7308; era 8, o Diego pediu 2x em 2026-12-13), pivô no chão, sem colisão; o molde antigo (Parts) está em
  `ServerStorage/MoldesAntigos`.
- **Common_Chakra_Stone (2026-12-14):** `Common_Chakra_Stone_Idle` = `rbxassetid://136277286297258`,
  `Common_Chakra_Stone_Channel` = `rbxassetid://85026519349524` (corrigidas com o script exato antes de publicar). Molde
  `Moldes/Objetos/ChakraStoneComum` no tamanho original, pivô no osso `Root`.
- **Lote 2 (2026-12-14):** `Rare_Chakra_Stone_Idle` = `rbxassetid://84672977947089`, `_Channel` = `rbxassetid://107058908354103`;
  `Epic_Chakra_Stone_Idle` = `rbxassetid://70679270784929`, `_Channel` = `rbxassetid://127986738111707`;
  `Cursed_Altar_Idle` = `rbxassetid://111155255024297`, `Cursed_Altar_Pact` = `rbxassetid://139404526000562`.
  Epic e Altar foram importados em **Stud** (o importador não guarda Meter como padrão): a correção funciona igual se o `_Base` e as
  animações vierem na mesma unidade; o molde é aumentado com `ScaleTo(1/0,28)`. Conferir no jogo se as animações acompanham a escala.
  Importação repetida gera `RBX_ANIMSAVES` duplicados: casar cada KeyframeSequence com o modelo pelo `AnimSaves` (ObjectValue) e pela escala.
- **Lote 3 (2026-12-14):** `Forgetful_Monk_Idle` = 82870605596304 (sem uso), `_Meditate` = 108255981638190, `_Forget` = 137577143569203;
  `Sealed_Ruins_Idle` = 93620396909972, `_Unseal` = 120343336540746; `Gold_Vein_Idle` = 128649059342205, `_Hit` = 124867313174665;
  `Spring_Mushroom_Idle` = 111004341420811, `_Boing` = 132631881138268; `Healing_Berry_Idle` = 86017874366091, `_Collect` = 117110452335515.
  No Gold Vein os ossos `Rachadura_*` ficam a ~100 studs em parte das animações (parece o export escondendo a rachadura).
- **Lote 4 (2026-12-17):** `Merchant_Idle` = 82400060169724, `_Greet` = 139896500166299, `_Show` = 118743423493685 (a Show veio em Meter e
  as outras em Stud: depois da correção, posições das poses × 0,28). `Invocar_Guardiao` sem animação (só o golem, retirado, se mexia).
- **Jaulas (2026-12-17):** `Kurama_Cage_Idle` = 138869250638509, `_Free` = 111225446817501. As peças somem indo a -100 m: na correção, a pose
  antes de cada salto (> 15 studs) vira `Constant`. `Esfera`/`Rosto` não têm osso no Roblox e ficam escondidos em toda Idle/Free: ignorar.
  Idle / Free das outras: Chomei 122346301766348 / 87247333102378; Gyuki 80623776902716 / 97576961771891; Isobu 124453353674732 /
  105278340369705; Kokuo 134657471062193 / 80082305520986; Matatabi 77067807226000 / 84849093743384; Saiken 90211744986350 /
  81940183314632; Shukaku 108073330806542 / 101694939089163; Son_Goku 130074440168146 / 127231804008166.
  Avisos "No asset content representation found" logo após importar = TexturePack ainda processando; somem sozinhos.
- **Espouk, 1º herói animado (2026-12-18):** export em `Downloads/AnimeBonk/Espouk_Roblox` (fora do repo). Importado em Meter (7,18 studs; os
  heróis do jogo têm 5,5). As 9 animações foram corrigidas com o script exato (quadro 0 do Idle confere com o glTF, erro < 0,1°) e estão em
  `ServerStorage/PublicarEspouk`, já publicadas (2026-12-19; ids em `Definicoes/AnimacoesHerois`). Idle e Walk em loop; as outras não. Os 10 modelos importados estão em
  `ServerStorage/ImportEspouk` (são iguais: fica 1 e apaga o resto depois). Entra como herói novo (4º), sem tirar o Ryuga.
- **O Diego não consegue conferir as animações no Animation Editor**: ele confere no jogo (Play), invocando o objeto por
  comando de QA. Fluxo real: importar → Claude corrige → Diego publica → Claude liga + cria o comando → Diego vê no Play.
- Prévia sem Play: `KeyframeSequenceProvider:RegisterKeyframeSequence` + `Animator:LoadAnimation` + loop de
  `Heartbeat` chamando `Animator:StepAnimations(dt)`; no fim parar as tracks, zerar `Bone.Transform` e apagar o
  `Animator` criado.
- Com o giro de 180°, a frente do modelo (fechadura do baú) fica pra +Z: no jogo vai precisar de `GiroY = 180`.
- **Animações publicadas (grupo AnimeBonk):** `Chest_Idle` = `rbxassetid://90483424674792`,
  `Chest_Open` = `rbxassetid://96873737294951` (já com as 2 correções).
  `Cursed_Chest_Idle` = `rbxassetid://91448744455595`, `Cursed_Chest_Open` = `rbxassetid://137548531123480`
  (2026-12-12, mesmas correções; originais sem correção em `ServerStorage/CursedChest_AnimOriginal`).
- **Qual baú usa qual modelo (Diego, 2026-11-30):** pago = `Chest`; especial (roxo, do desafio) = `Cursed_Chest`;
  grátis (dourado) = continua a Part até o Diego criar o modelo dele.
- **Pendente (Diego pediu, 2026-11-30):** refazer no jogo o que não atravessa a importação: o "achatar/esticar"
  (escala de osso, que o Roblox ignora) e os efeitos das fichas `arte/modelos-3d/vfx/` (brilho, partículas,
  fumaça). Plano: tween de tamanho no `MeshPart` sincronizado com a animação + efeitos no cliente.
- Publicar: botão direito na `KeyframeSequence` → "Salvar no Roblox…" com o **grupo** como dono (o Studio em
  português não mostra "Animation Editor" na aba Avatar).
  **Cuidado:** clicar no `ObjectValue` do modelo (`RBX_ANIMSAVES/<Modelo>`) em vez da `KeyframeSequence` de dentro dele
  publica um asset de animação inválido: em Play dá `AnimationClip loaded is not valid` e o baú fica parado. Foi o que
  aconteceu com as 4 dos baús (2026-12-12); as `KeyframeSequence` certas foram tiradas dos próprios assets e postas em
  `ServerStorage/AnimParaRepublicar` (Partida) e republicadas com IDs novos (os de cima).

## Regras do Roblox conferidas na documentação (2026-11-26)

- Cada malha: no máximo **20.000 triângulos**.
- Rig: no máximo 4 ossos por vértice; osso raiz em 0,0,0 e sem influência; ossos com escala 1 e rotação 0.
- **Uma animação por arquivo importado** ("single track"): os clipes do GLB precisam ser separados
  antes de importar (dá pra fazer no Blender).
- Cor só de material (sem textura) costuma se perder na importação (peça chega cinza): pedir cor em
  textura embutida.
- Animação em glTF/GLB: a página do 3D Importer lista como suportada; a de especificações só cita FBX.
  **Não testado.** Se não entrar, converter GLB → FBX no Blender.
- VFX (partículas, brilhos, rastros) não atravessam a importação: são refeitos no jogo a partir da ficha.
  Feito em 2026-12-17: as fichas `vfx/*.json` viram tabelas em `ObjetoVfxController/Fichas` (e `Fichas/Jaulas`), desenhadas pelo
  `Motor` com HandleAdornments no cliente; casos especiais (Sealed Ruins, altar do guardião) são módulos feitos à mão. Conversão
  metros → studs: S = 3,5714 (Chest/Cursed_Chest sem espelhar; demais espelhados -x,y,-z; Totem S = 2,608; altar usa `GetScale()`).
- Upload cria asset permanente (só apaga pelo Creator Dashboard).

## Próximo passo

1. Diego pede a exportação ao Claude Design com o prompt abaixo.
2. Baixar primeiro **um baú e um personagem** e importar só esses dois, pra validar cor, rig e
   animação antes de gerar o resto.
3. Se o Claude Design não entregar animação em osso nos objetos: tampa como peça separada com pivô
   na dobradiça e a abertura feita no jogo.

## Prompt para o Claude Design

```
Preciso exportar os modelos e personagens que você criou para importar no Roblox Studio.
Siga estas regras e, se alguma não for possível, me avise qual e por quê em vez de adaptar em silêncio.

FORMATO
- Um arquivo .glb por modelo (objeto ou personagem), com texturas embutidas e TODAS as animações daquele modelo dentro.
- Nada de câmeras, luzes ou objetos auxiliares dentro dos arquivos.

CORES
- Não deixe cor só como cor do material. Converta (bake) todas as cores para uma textura de cor base (PNG, até 1024x1024) com UV, embutida no arquivo.
- Se houver normal/roughness/metalness/emissivo, embuta também; efeitos procedurais ou de shader precisam virar textura.
- Um material por malha, sempre que possível.

GEOMETRIA
- Cada malha com no máximo 20.000 triângulos (se passar, divida em partes nomeadas Nome_Part1, Nome_Part2...).
- Malhas fechadas, com volume, sem faces de espessura zero, normais para fora.
- Transformações aplicadas (escala 1, rotação 0), pivô na base do objeto, no centro.
- Unidades em metros, eixo Y para cima, frente do modelo virada para -Z.
- Nome único e descritivo para cada malha, material e osso, sem acento nem espaço.

RIG (personagens e objetos animados)
- Toda animação precisa estar em OSSOS. Se algo foi animado movendo a peça direto, por código ou por shader, converta para esqueleto com keyframes.
- Objetos animados: um esqueleto simples, um osso por parte móvel (ex.: baú = raiz + osso da tampa, com o osso na dobradiça), cada parte 100% presa ao seu osso.
- Um esqueleto só por modelo, osso raiz na origem (0,0,0), sem vértices influenciados pela raiz.
- Ossos com escala 1 e rotação 0 na pose de descanso (personagens em T-pose ou A-pose).
- No máximo 4 ossos influenciando cada vértice.

ANIMAÇÕES
- Cada animação como um CLIPE SEPARADO E NOMEADO dentro do .glb (não uma linha do tempo única com tudo emendado).
  Personagem: Idle, Walk, BasicAttack, Hit, Skill1, Skill2, Skill3, Ultimate, Victory.
  Baú e similares: Closed, Open (e outras que existirem).
- Todo clipe começa no tempo 0 e anima todos os ossos que ele usa (sem depender da pose deixada por outro clipe).
- Animação "assada" em keyframes nos ossos (bake): sem IK, constraints, drivers ou morph targets/shape keys.
- 30 fps. Idle, Walk e Closed em loop perfeito (primeiro e último frame iguais).
- Animações no lugar: o modelo não sai da origem (sem deslocamento da raiz), nem no Walk nem nas skills.

VFX (não vão no arquivo; serão refeitos no Roblox)
- Não inclua partículas, brilhos, rastros ou projéteis nos arquivos.
- Para cada skill/ultimate/objeto, escreva uma ficha: nome, cada efeito que aparece, cores em hex, forma e tamanho aproximado em metros,
  de onde nasce (qual osso ou ponto), para onde vai, quanto dura, em que segundo da animação começa e termina.
- Se algum efeito usa imagem (textura de fumaça, faísca, símbolo), exporte cada uma como PNG com fundo transparente.
- Informe também, para cada ataque e skill, o segundo exato do "impacto" (momento em que o golpe acerta).

LISTA DE CONFERÊNCIA (manifest.json ou .txt na raiz)
Para cada arquivo: nome das malhas, triângulos de cada uma, tamanho em metros (largura/altura/profundidade), materiais com a cor principal em hex,
lista de ossos e, para cada clipe de animação, nome, duração em segundos, se é loop e o segundo do impacto.

ENTREGA
Um .zip com pastas: objetos/, personagens/, vfx/ (fichas e PNGs) e o manifesto na raiz.
```
