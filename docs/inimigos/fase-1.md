# Inimigos comuns da Fase 1 (5 mapas, 4 por mapa)

**Status (2026-12-29):** lista aprovada pelo Diego; prompt único abaixo, aguardando os modelos. Nada feito no Studio.
Nomes, tamanhos e tempos são proposta minha, ajustar no teste. Chefes: `docs/chefes/`.

| Mapa | Básico | Rápido | Tanque | Especial |
|---|---|---|---|---|
| 1 `VilaFundadores` | `Masked_Rogue` | `White_Viper` | `Sealed_Brute` | `Snake_Caller` (atirador) |
| 2 Terra das Ondas | `Dock_Bandit` | `Mist_Claw` | `Anchor_Thug` | `Water_Double` (explode) |
| 3 `VilaDaAreia` | `Dune_Raider` | `Sand_Scorpion` | `Sand_Golem` | `Needle_Puppet` (atirador) |
| 4 Esconderijo da Akatsuki | `Cloaked_Henchman` | `Paper_Crow` (voa) | `Rod_Husk` | `Walking_Tag` (explode) |
| 5 Vale do Fim | `Ghost_Soldier` | `Fire_Fox` | `Cracked_Samurai` | `Spectral_Archer` (atirador) |

- Elite = o mesmo modelo, maior e com contorno dourado. Mini-chefe = o tanque do mapa em tamanho grande.
- **Atenção ao ligar no jogo:** hoje o inimigo comum é 1 MeshPart rígido, movido em lote, sem animação. Usar os clipes exige mudar o
  `InimigoRenderController` e medir o custo com a horda cheia. Por isso o prompt pede malha única, poucos ossos e repouso que já
  serve de pose parada (se a animação pesar, o modelo funciona rígido, como hoje).

## Prompt único (conversa nova no Claude Design, com o Forgetful_Monk anexado)

```
Crie 20 inimigos comuns 3D originais para o meu jogo de Roblox, um jogo de sobrevivência com hordas e tema de anime ninja. São 5 mapas com 4 inimigos cada.

COMO TRABALHAR
- Faça um mapa por vez, na ordem, com os 4 inimigos dele completos (modelo e animações). Mostre os 4 lado a lado e siga para o próximo mapa.
- Se não couber tudo em uma resposta, pare no fim de um mapa e me diga em qual parou. Eu respondo "continue" e você segue do próximo, com as mesmas regras.
- Não simplifique os últimos mapas para caber: prefiro receber em partes.

ESTILO (vale para todos)
- Blocky, estilo avatar R6 do Roblox, igual ao Forgetful_Monk anexado: humanoides com cabeça, tronco, 2 braços e 2 pernas em blocos retangulares, cores chapadas em textura-paleta, detalhes como peças de geometria (não pintados). Animais e criaturas seguem a mesma linguagem de blocos.
- São vistos de longe, de cima e em grupos grandes: silhueta simples e única, cabeça e mãos um pouco maiores, poucas cores e bem contrastadas. Poucos detalhes grandes valem mais que muitos pequenos.
- Os 4 inimigos de um mapa parecem da mesma família (mesma paleta), mas cada um se reconhece só pela silhueta.
- Os papéis se repetem em todos os mapas: BÁSICO (simples, aparece em bando), RÁPIDO (baixo e inclinado para a frente), TANQUE (largo e pesado), ESPECIAL (tem um item bem visível que avisa o que ele faz).
- Desenhos originais, sem símbolos nem personagens de obras existentes. Jogo para todas as idades: sem sangue e sem violência gráfica.

MAPA 1: VILA DOS FUNDADORES (vila ninja na floresta). Paleta: verde-musgo #4F6B3A, marfim #E8E0CC, roxo #5B3A78, madeira #7A5232.
1. Masked_Rogue (básico, 1,6 m): ninja renegado. Máscara de pano marfim cobrindo o rosto todo, com dois furos para os olhos; colete verde-musgo, faixa roxa na cintura com a ponta solta, adaga curta e larga na mão direita.
   Walk: corre abaixado, com os braços para trás. Attack: corte rápido de lado com a adaga.
2. White_Viper (rápido, 1,8 m de comprimento, 0,7 m de altura): cobra branca de blocos, corpo em 5 segmentos, cabeça grande e triangular, listra roxa nas costas, olhos amarelos.
   Walk: desliza em S, com a cabeça erguida. Attack: recolhe o pescoço e dá o bote com a boca aberta.
3. Sealed_Brute (tanque, 2,3 m): brutamontes de tronco enorme e cabeça pequena, sem camisa, com marcas geométricas roxas em relevo no peito e nos ombros. Corda grossa na cintura, punhos enfaixados do tamanho da cabeça.
   Walk: passos pesados, balançando os ombros. Attack: ergue os dois punhos e bate no chão.
4. Snake_Caller (especial, atira; 1,7 m): invocador magro de manto roxo comprido e capuz, com um pergaminho aberto enorme nas costas e uma cobrinha branca enrolada no braço direito.
   Walk: passos curtos, o manto balança. Attack: gira o braço e o estica para a frente; a cobrinha aponta e o tiro sai da mão.

MAPA 2: TERRA DAS ONDAS (porto com névoa). Paleta: azul-petróleo #1F4E5F, cinza-névoa #A9B8BF, couro #6B4A2F, laranja de boia #D9772B.
5. Dock_Bandit (básico, 1,6 m): bandido do porto. Bandana laranja, colete de couro aberto, calça curta, sandálias, um gancho de carga na mão direita.
   Walk: corre torto, gancho no alto. Attack: puxa com o gancho de cima para baixo.
6. Mist_Claw (rápido, 1,5 m): ninja da névoa. Roupa cinza justa, respirador quadrado com dois filtros, um cachecol comprido e três garras largas de metal em cada mão.
   Walk: corre quase deitado para a frente, garras abertas para os lados. Attack: dois arranhões cruzados em X.
7. Anchor_Thug (tanque, 2,3 m): marinheiro largo e barrigudo, gorro azul-petróleo, barba quadrada, camiseta listrada; carrega no ombro uma âncora maior que ele, com um pedaço de corrente.
   Walk: arrasta um passo de cada vez. Attack: gira o corpo e desce a âncora no chão.
8. Water_Double (especial, explode; 1,6 m): cópia de água em forma de pessoa, sem rosto, azul-clara #5FB7D4 e opaca, em blocos empilhados e desencontrados como se escorresse; dentro do peito aberto, uma bolha laranja bem visível.
   Walk: corre mole, os blocos balançam fora de ritmo. Attack: para, abre os braços e incha o peito (os blocos se afastam pela posição dos ossos), avisando que vai explodir.

MAPA 3: VILA DA AREIA (cidade no deserto). Paleta: ocre #C98F3C, areia #D9B06A, índigo #2A3C7A, bronze #8C5A2B.
9. Dune_Raider (básico, 1,6 m): nômade saqueador. Turbante índigo cobrindo a boca, túnica ocre, óculos quadrados contra areia, lança curta de ponta curva.
   Walk: corre com a lança apontada para a frente. Attack: estocada reta.
10. Sand_Scorpion (rápido, 1,7 m de comprimento, 0,9 m de altura): escorpião de carapaça bronze, duas pinças grandes, seis patas em blocos e a cauda arqueada por cima, com um ferrão índigo.
   Walk: patas alternadas bem rápidas, cauda balançando. Attack: a cauda recua e bate para a frente por cima da cabeça.
11. Sand_Golem (tanque, 2,4 m): golem de blocos de areia compactada, sem pescoço, dois olhos índigo, braços até o chão, um pedaço de muro com janela preso no ombro esquerdo.
   Walk: anda apoiando os punhos no chão. Attack: um braço sobe e esmaga na frente.
12. Needle_Puppet (especial, atira; 1,7 m): marionete de madeira com juntas de bronze aparentes, cabeça de lado, boca de encaixe, um braço comum e o outro trocado por um tubo com agulhas grossas; pedaços de fio soltos nos ombros.
   Walk: movimento quebrado, como puxada por fios. Attack: o braço-tubo trava apontado para a frente e dá um tranco para trás ao atirar.

MAPA 4: ESCONDERIJO (caverna de uma organização secreta, chuva e metal). Paleta: grafite #2B2D33, carvão #14151A, vinho #7A1F2B, papel #E9E2D0.
13. Cloaked_Henchman (básico, 1,6 m): capanga de manto grafite liso com gola alta que cobre metade do rosto, forro vinho, chapéu cônico de palha largo e um bastão curto de metal.
   Walk: o manto quase não mexe, só os pés, como se deslizasse. Attack: o bastão sai do manto em uma batida de lado.
14. Paper_Crow (rápido, voa; 1,5 m de asa a asa): corvo dobrado em papel, como origami, cor de papel com pontas das asas em carvão, bico vinho, dobras em planos retos. Modele com o corpo na altura do chão: quem o deixa no ar é o jogo.
   Walk: batida de asas em loop. Attack: fecha as asas, mergulha o bico para a frente e reabre.
15. Rod_Husk (tanque, 2,3 m): corpo artificial enorme e curvado, pele cinza, máscara lisa de metal sem boca, seis hastes pretas grossas saindo das costas em leque, correntes nos pulsos.
   Walk: passos lentos e iguais, cabeça parada. Attack: o tronco cai para a frente e os dois braços batem juntos.
16. Walking_Tag (especial, explode; 1,3 m): um talismã de papel retangular em pé, grosso como um livro, com pernas e braços curtinhos, um olho só no centro e uma moldura vinho com símbolos inventados; a ponta de cima é um pavio.
   Walk: corridinha apressada, a folha dobra de um lado para o outro. Attack: para, treme e se curva para trás com os braços abertos, avisando que vai explodir.

MAPA 5: VALE DO FIM (campo de uma guerra antiga, com cachoeira). Paleta: azul-espectral #6FA8C9, ferro #4A4F5A, vermelho queimado #A33A24, dourado velho #B8913A.
17. Ghost_Soldier (básico, 1,7 m): soldado fantasma azul-espectral, capacete de ferro com aba, peitoral simples, rosto só com dois olhos claros, espada reta lascada; as pernas afinam em pontas, sem pés.
   Walk: flutua baixo, inclinado para a frente, com a espada arrastando atrás. Attack: corte de cima para baixo.
18. Fire_Fox (rápido, 1,6 m de comprimento, 1,0 m de altura): raposa vermelho queimado com uma única cauda grande em blocos de chama laranja #F08A2C, patas escuras, orelhas compridas, olhos dourados.
   Walk: galope baixo e esticado. Attack: salto curto com mordida.
19. Cracked_Samurai (tanque, 2,4 m): armadura vazia de samurai, ferro com bordas douradas, elmo com dois chifres largos, máscara de cara fechada, rachaduras em relevo azul-espectral no peito e um machado de guerra de lâmina larga.
   Walk: marcha pesada, as placas dos ombros batem. Attack: gira o machado de um lado ao outro na frente.
20. Spectral_Archer (especial, atira; 1,8 m): arqueiro fantasma alto e magro, capuz rasgado, um arco maior que ele na mão esquerda e uma aljava com três flechas grossas nas costas.
   Walk: flutua com o arco baixo. Attack: ergue o arco, puxa a corda até o peito, segura e solta.

ANIMAÇÕES (3 clipes separados e nomeados por inimigo, 60 no total)
- Walk (loop perfeito, 0,6 a 1,0 s; é o clipe que mais aparece): cada um com o jeito próprio descrito acima, legível de longe.
- Attack (0,8 s, impacto exato em 0,4 s; começa e termina na primeira pose do Walk): preparação clara, golpe rápido, volta. Nos que atiram, 0,4 s é quando o tiro sai. EXCEÇÃO: nos dois que explodem (Water_Double e Walking_Tag), o Attack dura 1,0 s e termina na pose mais inchada ou tensa, e o jogo faz a explosão nesse instante.
- Death (0,6 s, não é loop): queda rápida e exagerada, de desenho animado, diferente entre os papéis; termina caído ou desmontado no chão.
- O corpo inteiro participa de cada movimento.

REGRAS TÉCNICAS (se alguma não for possível, me avise qual e por quê, em vez de adaptar em silêncio)
- Aparecem dezenas ou centenas ao mesmo tempo, então precisam ser MUITO leves: até 1.000 triângulos cada (tanques até 1.500). Remova faces internas que nunca aparecem.
- UMA malha só por inimigo, com arma e acessórios juntos nela, UM material e UMA textura-paleta de 64x64 embutida. Todas as cores em textura, não só cor de material. Nada transparente.
- Até 12 ossos por inimigo. Humanoides: Root, Body (filho do Root), Torso, Head, Arm_L, Arm_R, Leg_L, Leg_R e até 4 extras. Bichos e criaturas: Root, Body e só os ossos necessários. A arma segue o osso do braço.
- Esqueleto em repouso = pose natural em pé, braços para baixo e arma na mão (NÃO use T-pose): o modelo também será usado parado, sem animação, e precisa ficar bonito assim. Mesmo nessa pose, todo osso tem rotação 0 e escala 1 no repouso.
- GLB com textura embutida: um <Nome>_Base.glb (malha + esqueleto em repouso) e um <Nome>_<Animacao>.glb por animação, usando os nomes exatos desta lista.
- glTF puro: metros, eixo Y para cima, frente virada para +Z, pivô no chão, no centro. Transformações aplicadas. Malhas fechadas, com volume, normais para fora.
- Toda animação em ossos, com keyframes gravados a 30 fps: sem IK, constraints nem shape keys. NÃO anime a escala dos ossos (o Roblox ignora): para inchar, afaste as peças movendo os ossos.
- Osso Root sempre parado na origem, fora da influência dos vértices. Até 4 ossos por vértice. Todo clipe começa no tempo 0.
- Animações no lugar: quem desloca o inimigo pelo mapa é o jogo.
- Não inclua partículas, brilhos, luzes, câmeras nem projéteis: os efeitos serão feitos no Roblox.

ENTREGA
- Um .zip com uma pasta por mapa e, dentro, uma pasta por inimigo: 1_Vila_dos_Fundadores, 2_Terra_das_Ondas, 3_Vila_da_Areia, 4_Esconderijo, 5_Vale_do_Fim.
- Um manifest.json na raiz com, por inimigo: mapa, papel, triângulos, tamanho em metros, lista de ossos e, por clipe, duração, se é loop e o segundo do impacto. Para os que atiram, informe também a cor e o tamanho do projétil e de qual osso ele sai; para os que explodem, as cores da explosão.
- Antes de entregar, confira cada inimigo contra as regras técnicas e me diga o que não passou.

Comece pelo Mapa 1.
```
