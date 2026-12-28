# Testes pendentes do Diego

Feito no Studio e salvo, mas ainda não testado em Play nem publicado. Apagar a linha quando o Diego aprovar.

## Começar por aqui: mapas de 2026-12-21 (Partida v189, nada testado ainda)

No Studio, modo Edit (clicar no mapa e apertar F):
- [ ] Vila dos Fundadores (`Mapa/Naruto/Mapa 1`): do portão circular até a torre; arena, quatro estátuas, terraços com cachoeiras, gongos, academia
- [ ] Vila dos Fundadores: quantidade de casas (131) está boa?
- [ ] Dressrosa (`Mapa/One Piece/Mapa 3`): quantidade de casas (169) está boa? Sobrou varal estranho onde saiu casa?
- [ ] Peças piscando: afastar e aproximar a câmera do piso do spawn, da arena, das muralhas e das pontes, em vários mapas
- [ ] Olhar os outros 13 mapas das sagas (acabamento novo)

Em Play (só os 12 mapas antigos estão ligados ao jogo):
- [ ] Muralhas, pontes e pisos sem piscar, e sem travar o herói
- [ ] Se algo piscar: print + nome do mapa (suspeito: modelos 3D encostados, que a busca não pega)

Decidir:
- [ ] Gerar no Claude Design os chefes da Fase 1 que faltam, 2 modelos cada (prompts em `docs/chefes/`): Shirozu, Sahrun, Iron Conductor, Umbrael. O Dredge já foi feito
- [ ] Dar identidade própria a Dressrosa e aos outros mapas das sagas
- [ ] Depois: ligar a Fase 1 ao jogo e só então separar um place por fase

## Partida (PC)
- [ ] Rolar (Q): andando, parado, contra parede, em rampa, pulando e em cima da mola
- [ ] Rolar na hora do impacto de um chefe (Admin > Spawn > New Boss): sem dano, sem prender, sem empurrar
- [ ] Digitar "q" no chat não rola; recarga aparece na HUD; B no controle e botão no celular
- [ ] Velocidade do herói (2x) e quantidade de baús; o preço dos baús pesa?
- [ ] Minimapa: tamanho, imagem, seta do herói, ícones só depois de descobertos
- [ ] Jaula das bestas: card com a tecla E aparece inteiro
- [ ] Os 12 mapas: marco no horizonte visível; herói e inimigos não travam nas cenas novas
- [ ] Coleta de XP com alcance 14
- [ ] Settings > Graphics: as 3 opções mudam na hora e continuam salvas ao voltar

- [ ] Espouk: tela de escolha com 4 cartas (tecla 4); parado, correndo e virando pro alvo
- [ ] Espouk: Twin Orbs, Fragment Orb, Guardian Orbit, Star Field (Admin > Add Move) e as 3 ultimates (nv 1, 20, 40)
- [ ] Espouk: Twin Orbs e Guardian Orbit acertando na hora (ajuste de 19/12)
- [ ] Espouk: pernas correndo enquanto os braços atacam; reação ao dano; comemoração na vitória
- [ ] Espouk: força dos golpes comparada com a dos outros heróis
- [ ] Menu: Espouk no pedestal (respirando), no cartão e na tela Skins

## Celular
- [ ] HUD da Partida e painel Settings cabem na tela
- [ ] FPS nos mapas novos, com High/All e com Low/Nearby

## Publicar
- [ ] Partida e Menu **juntos** (o Menu antigo pode apagar as opções gráficas do perfil)

## Decisões em aberto
- Inimigos comuns ~1,8x mais rápidos e parte da horda nascendo na frente de quem corre
- Aumento de preço por baú aberto: 10 → 3
- Mapas finais (Santuário, Bastião, Arena): manter 672 ou ir pra 1272
- Espouk: 2 golpes que faltam, modelos das formas 2 e 3, ícones dos golpes, skins
- Espouk: como desbloqueia quando sair de teste (hoje todo mundo tem, e os golpes dele entram no sorteio dos outros heróis)
