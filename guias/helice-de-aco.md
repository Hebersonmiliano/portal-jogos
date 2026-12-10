# GDD — Hélice de Aço

**Versão do documento:** 0.20

**Versão do jogo:** 0.12.0

**Data:** 10 de dezembro de 2026

**Autor e propriedade intelectual:** Heberson Miliano / Portal Pixel

**Categoria no portal:** Naves

## 1. Visão executiva

`Hélice de Aço` é um jogo de ação tática com helicóptero, para navegador, com câmera isométrica (vista de cima, em diagonal). O jogador pilota o **HA-1 Libélula** por um arquipélago aberto, cumpre objetivos em ordem livre e precisa administrar três recursos ao mesmo tempo: **blindagem**, **combustível** e **munição**.

O gênero é inspirado nos clássicos de helicóptero isométrico dos anos 90, mas o jogo é original: nome, cenário, personagens, missões, mapa e visual são próprios do Portal Pixel.

### Pilares

1. **Pilotar é gostoso:** o helicóptero tem inércia leve e inclina nas curvas. Só voar pelo mapa já precisa ser divertido.
2. **Pensar antes de atirar:** combustível e munição são limitados. Cada fase pede um plano: o que atacar primeiro, quando buscar galões e caixas.
3. **Resgatar vale tanto quanto destruir:** o guincho é uma ferramenta central, e não um detalhe.
4. **Leitura clara:** cores fortes, sombras no chão e mini-mapa sempre mostram onde estão o perigo e o objetivo.
5. **Nativo do navegador:** um arquivo, sem instalação, com toque no celular e progresso salvo no próprio aparelho.

## 2. Público e posicionamento

- Público principal: jogadores de 10 anos ou mais que gostam de ação, aviões e naves.
- Público secundário: alunos do portal que já jogaram Enxame Ferrugem e Asfalto Turbo.
- Sessão desejada: 8 a 15 minutos por fase; uma fase completa por visita.
- Plataforma: navegadores modernos em computador e celular (deitado).
- Modelo: gratuito, sem anúncios dentro do jogo.
- Violência: apenas contra **robôs e máquinas**. Não há pessoas feridas, sangue ou guerra real. Pessoas no mapa só aparecem para serem resgatadas.

## 3. Fantasia e narrativa

O **Arquipélago Basalto** é uma cadeia de ilhas vulcânicas com faróis, vilas de pescadores e uma usina geotérmica. Uma rede de robôs de manutenção, a **Legião Engrenagem**, sofreu uma pane no seu núcleo de controle e passou a tratar tudo o que voa como ameaça. Os robôs tomaram faróis, rádios e estradas, e os moradores ficaram ilhados.

O jogador é **Iara Nunes**, piloto de resgate da Guarda Costeira do arquipélago. Com o Libélula, ela deve abrir caminho, salvar os moradores e chegar ao **Núcleo**, a central que controla a Legião.

O tom é de aventura, sem drama pesado. Entre as fases, uma tela curta de rádio, com 3 ou 4 falas, apresenta a próxima missão.

## 4. Loop principal

1. Ler o briefing da fase (objetivos e mapa).
2. Decolar da plataforma base.
3. Voar até um objetivo, destruir defesas e cumprir a tarefa.
4. Juntar galões, caixas de munição e kits de conserto pelo caminho.
5. Voltar à base quando precisar entregar pessoas resgatadas.
6. Concluir todos os objetivos obrigatórios. Os opcionais rendem estrelas.
7. Ver o resultado (tempo, resgates, estrelas) e salvar o progresso.

## 5. Controles

### Computador

| Ação | Tecla |
|---|---|
| Mover | `W A S D` ou setas (direção da tela: `W` sobe na tela) |
| Metralhadora | `Espaço` (segurar) |
| Foguetes | `J` |
| Míssil guiado | `K` |
| Guincho (baixar/subir) | `L` ou `E` |
| Mapa grande | `M` |
| Pausa | `P` ou `Esc` |

O helicóptero sempre **mira para a frente**, na direção em que está virado. Ao andar, ele gira devagar até a nova direção. Segurar `Shift` + direção faz **voo lateral** (strafe), o que permite andar de lado sem perder a mira.

A metralhadora tem **mira automática leve**: corrige até 15° em direção ao inimigo mais próximo à frente, no teclado e no toque.

### Celular

- Lado esquerdo: joystick virtual de movimento.
- Lado direito: quatro botões grandes: **Metralhadora**, **Foguete**, **Míssil** e **Guincho**.
- Enquanto o botão da metralhadora está apertado, o helicóptero **mantém a mira** (voo lateral), como o `Shift` do teclado.
- Botão de pausa no centro, em cima. Tocar no mini-mapa abre o mapa grande.

## 6. O helicóptero (HA-1 Libélula)

### Recursos

| Recurso | Máximo | Como perde | Como recupera |
|---|---|---|---|
| Blindagem | 100 | tiros e explosões | kit de conserto (+30), plataforma base (enche devagar) |
| Combustível | 100 | 0,2 por segundo voando (≈ 8 min e 20 s) | galão (+35), plataforma base (enche devagar) |
| Metralhadora | 400 balas | 10 balas por segundo | caixa de munição (+150) |
| Foguetes | 24 | 1 por disparo | caixa de munição (+8) |
| Mísseis | 6 | 1 por disparo | caixa de munição (+2) |

- Com combustível abaixo de 20, o painel pisca e toca um alarme.
- Com combustível zerado, o helicóptero começa uma **descida de emergência** de 5 segundos. Se pegar um galão nesse tempo, ele se recupera.
- Com blindagem zerada, o helicóptero cai. O jogador perde 1 das **3 vidas** e volta na plataforma base, sem perder os objetivos já feitos.

### Armas

| Arma | Dano | Alcance | Observação |
|---|---|---|---|
| Metralhadora | 4 por bala | curto | boa contra soldados-robô e jipes |
| Foguete | 30 em área pequena | médio | voa reto e é bom contra grupos |
| Míssil | 90 | longo | trava no alvo mais forte à frente e é ideal para torres e chefes |

### Guincho

- O guincho só desce com o helicóptero **parado ou bem devagar**. Pegar uma pessoa leva **1,5 segundo** em cima dela; pegar um galão ou uma caixa leva **0,8 segundo**. Se o helicóptero acelerar, o guincho sobe sozinho.
- Ele pega **pessoas**, **caixas**, **galões** e **cargas de missão**.
- Cabem até **3 pessoas** a bordo. Para entregá-las, é preciso pousar na plataforma base ou num ponto de resgate.
- Enquanto o guincho está baixado, o helicóptero fica vulnerável (não atira). Isso cria tensão no resgate.

## 7. Inimigos (Legião Engrenagem)

| Inimigo | Vida | Ataque | Comportamento |
|---|---|---|---|
| Robô-sentinela | 12 | rajada de 3 tiros (1 cada) | anda em patrulha e pula para o lado quando vê um foguete |
| Jipe-engrenagem | 40 | metralhadora (2 de dano a cada 0,8 s) | persegue o helicóptero por terra |
| Torre antiaérea | 80 | rajada de 3 tiros (2 cada) | fica parada e gira para mirar |
| Lançador de mísseis | 70 | míssil lento (20) que pode ser abatido | dispara de longe (no máximo 2 mísseis no ar) |
| Barco-patrulha | 60 | canhão (10) | anda em rotas pelo mar |
| Drone-vespa | 15 | tiro fraco (2) | voa em grupos de 3 e cerca o jogador |

Regras de justiça:

- Todo ataque forte tem um **aviso visual** antes: a torre acende uma luz vermelha 0,6 segundo antes de atirar.
- Os mísseis inimigos são lentos e podem ser destruídos com a metralhadora.
- No máximo 2 lançadores de mísseis podem atirar ao mesmo tempo.

## 8. Objetos no mapa

- **Galão de combustível** (amarelo): +35 de combustível.
- **Caixa de munição** (verde): recarrega as três armas.
- **Kit de conserto** (azul): +30 de blindagem.
- **Morador** (acena com os braços): pode ser resgatado com o guincho.
- **Carga de missão** (laranja, com ícone): item que um objetivo pede.
- **Construções:** os **armazéns** da Legião guardam um item cada. As **casas** dos moradores só sofrem dano de foguetes e mísseis (as balas passam por cima). Destruir uma casa **tira 500 pontos** e conta como falha no objetivo "Sem danos à vila". O farol não pode ser destruído.

## 9. Conteúdo da versão 0.1 — Fase 1: Ilha do Farol

Mapa de 64 × 64 blocos: uma ilha com farol ao norte, vila de pescadores a leste, estrada até um morro com antenas e a plataforma base ao sul.

### Objetivos

1. **Calar o rádio:** destruir as 3 antenas da Legião no morro (obrigatório).
2. **Resgate na vila:** levar 6 moradores da vila até a plataforma base. São 2 viagens, porque cabem 3 por vez (obrigatório).
3. **Apagar o farol falso:** destruir o gerador ao pé do farol. Ele é protegido por 2 torres antiaéreas (obrigatório).
4. **Chefe — Guardião do Farol:** aparece quando os objetivos 1, 2 e 3 estão feitos. É um robô-guindaste blindado com 600 de vida. Ele alterna entre 2 padrões: girar o braço com eletroímã, que puxa o helicóptero, e lançar pacotes de 3 mísseis lentos. Sua parte fraca, o núcleo no peito, abre por 4 segundos depois de cada ataque; fechado, ele recebe só 10% do dano (obrigatório). Quando ele surge, a base manda uma caixa de munição, um kit e um galão para perto.
5. **Sem danos à vila:** não destruir nenhuma casa (opcional, vale estrela).

### Estrelas

- ★ Concluir a fase.
- ★★ Concluir sem perder nenhuma vida.
- ★★★ Concluir em menos de 12 minutos e cumprir o objetivo opcional.

### Pontuação

- Inimigo destruído: 50 a 300 pontos, conforme o tipo.
- Morador entregue: 500.
- Objetivo concluído: 1.000.
- Bônus no final: blindagem e combustível que sobraram × 10.

## 9b. Conteúdo da versão 0.3 — Fase 2: Estreito dos Barcos

Liberada ao terminar a Fase 1 (para testar sem jogar a Fase 1, abra o jogo com `?todas` no endereço).

**Regra para todas as fases:** cada fase tem ambiente, tecnologia inimiga, "soldados", construções e plantas que não aparecem em nenhuma outra. Só o helicóptero, a interface e os itens (galão, munição, kit) são comuns.

### Ambiente

Ilhas de basalto vulcânico ao pôr do sol (luz roxa e laranja por cima de tudo), mar mais escuro, arbustos e colunas de basalto no lugar de palmeiras. Ilha sul com a base e um galpão de metal; ilha norte com um **porto de contêineres** (chão de concreto com faixas amarelas, contêineres coloridos e guindastes); uma ilhota a leste; estreito de mar aberto no meio.

### Inimigos: Legião Naval (só nesta fase)

| Inimigo | Onde | O que faz |
|---|---|---|
| Aerobarco-patrulha | mar | Rápido, rajadas de 4 tiros; são os 6 do objetivo |
| Mina flutuante | rota da balsa | Explode quando a balsa encosta (22 de dano) |
| Lancha-bomba | emboscada leste | Corre até a balsa e explode (18 de dano) |
| Boia-canhão | perto da ilhota | Torreta flutuante, rajada com aviso |
| Plataforma de mísseis | mar aberto | Lança mísseis guiados |
| Guindaste-canhão | porto | Joga 3 cargas explosivas em leque, com aviso |
| Caranguejo-robô | porto e morro | Anda de lado e atira rajadas |
| Gaivota-robô | ar | Circula e atira; o chefe também lança gaivotas |

### Objetivos

1. **Escoltar a balsa:** a balsa (200 de vida) espera no cais sul e sai quando o helicóptero chega perto. Atravessa em cerca de 45 segundos por 4 pontos de rota. Quando há uma mina à frente, ela **para e pede ajuda** pelo rádio (espera até 8 s). Emboscadas: 3 lanchas-bomba pelo leste depois do primeiro ponto e 3 gaivotas pelo oeste no terceiro. Se a balsa afundar, a missão fracassa.
2. **Afundar a patrulha:** 6 aerobarcos-patrulha.
3. **Resgatar náufragos:** 5 pessoas boiando com boia laranja; levar até a base H com o guincho.
4. **Chefe — Couraçado Ferrugem:** navio gigante (700 de vida) que entra pelo leste e circula pelo estreito. Ciclo: leque de 5 tiros de canhão → escotilha verde aberta 3,5 s → lança 2 gaivotas → escotilha aberta → leque. Fechado, recebe 15% do dano. Abaixo da metade da vida, o leque tem 7 tiros e ele também lança um míssil.
5. **Balsa inteira:** a balsa chega com mais da metade da vida (opcional, vale estrela).

### Balanceamento (simulação)

- Sem fazer nada: a balsa afunda.
- Só destruindo as minas: chega com cerca de 98 de 200 (perde a estrela).
- Destruindo minas e lanchas: cerca de 134 (ganha a estrela).
- Defendendo tudo: cerca de 198.

## 9c. Conteúdo da versão 0.5 — Fase 3: Usina Geotérmica

Liberada ao terminar a Fase 2.

### Ambiente

**Noite** numa ilha vulcânica: a tela fica escura e só aparece o que tem luz (farol do helicóptero, lava, base, inimigos, itens, explosões, cristais). Chão de cinzas, rocha escura, **dois rios de lava** que descem da cratera ao norte e uma poça de lava ao sul. No meio, a **usina geotérmica** (concreto, duas torres de resfriamento soltando vapor). Plantas: árvores queimadas e cristais que brilham. Fumarolas soltam fumaça. Tile novo `LAVA` (conta como chão para voar; inimigos de terra não entram, só as salamandras).

### Inimigos: Legião Térmica (só nesta fase)

| Inimigo | O que faz |
|---|---|
| Holofote | Varre o chão com um cone de luz (6,2 de alcance). Se pegar o helicóptero: **alarme** por 6 s, a luz fica vermelha e segue você, chovem 3 bombas de vapor a cada 2,1 s e as mariposas perto acordam. |
| Salamandra de lava | Anda rápido, até em cima da lava; cospe 2 bolas de fogo |
| Tatu blindado | Rola como bola atrás de você (recebe só 20% do dano) e abre para atirar rajadas |
| Mariposa-drone | Voa em volta e atira; acorda mais perto (9) que os outros drones |
| Torre tesla | Carrega (aviso azul) e solta um raio se você estiver a menos de 6,4 |
| Canhão de vapor | Bola de vapor pesada, com aviso, alcance 12 |
| Tanque de resfriamento | Construção com suprimentos dentro |

### Objetivos

1. **Desligar as bombas:** 4 bombas de magma (130 de vida cada).
2. **Fechar as válvulas:** 3 válvulas de vapor. Mecânica nova: parar em cima (velocidade baixa) por 2,5 s; o círculo verde mostra o progresso. A cada 6,5 s a válvula **borbulha** (aviso vermelho, 1,2 s) e solta um **jato** que tira 7 de blindagem de quem estiver em cima; durante o jato o progresso não anda.
3. **Resgatar os técnicos:** 5 técnicos de capacete amarelo; levar até a base H.
4. **Chefe — Forja Viva (800 de vida), em duas etapas:**
   - **Etapa 1:** sai do lago de lava da cratera. Ciclo: **erupções** (4 círculos vermelhos no chão, um embaixo de você; depois de 1,3 s sobe uma coluna de lava que tira 12) → porta da fornalha aberta 3,5 s → **leque** de 3 rajadas de 7 bolas de fogo → porta aberta → erupções. Fechada, recebe 12% do dano.
   - **Etapa 2 (metade da vida):** a carcaça quebra e o **Núcleo Ardente** sai voando em volta do helicóptero. A cada ciclo carrega (aviso), solta um raio (10 de dano se você estiver a menos de 7) e um anel de 8 bolas de fogo; a cada 3 ciclos chama 2 mariposas. Sem carcaça, recebe dano cheio.
5. **Sem alarme:** não deixar nenhum holofote ver você (opcional, vale estrela).

### Balanceamento (teste)

- Parado no meio da usina, sem atirar: cai em cerca de 9 s (com alarme). Parado perto da base: perde cerca de 20 de blindagem em 12 s.
- A fase foi jogada até a vitória por simulação, com as duas etapas do chefe, sem erros.

## 9d. Conteúdo da versão 0.7 — Fase 4: O Núcleo

**Ambiente:** uma fortaleza quadrada de metal no meio do mar, ao amanhecer (luz rosa por cima e azul por baixo). O chão tem placas e circuitos ciano que brilham; um fosso de água cerca o Núcleo, com quatro pontes. Nada de vegetação: a decoração são painéis solares, módulos de metal e postes de luz. A base H fica no píer ao sul.

**Objetivos (ordem livre):**
1. **Derrubar os escudos:** 4 pilones criam bolhas azuis de raio 4,8. Qualquer inimigo dentro de uma bolha não leva dano (aparece "ESCUDO"); só o pilone pode ser atingido.
2. **Desligar os servidores:** 3 cargas EMP ficam no píer. O jogador pega uma com o guincho (ela fica pendurada embaixo do helicóptero), voa até um servidor e para em cima por 1,5 s. O servidor apaga, o portal ligado a ele para de fabricar aranhas e os robôs pequenos em volta caem. Se o helicóptero cair, a carga volta ao píer.
3. **Libertar os tripulantes:** 4 jaulas. Atirar na jaula solta um tripulante (roupa branca e azul), que é levado à base pelo guincho.
4. **O Núcleo:** acorda quando os três primeiros estão feitos.

**Guarda do Núcleo (inimigos só desta fase):**

| Inimigo | O que faz | Aviso |
|---|---|---|
| Aranha-robô | anda pela fortaleza e dá rajadas curtas | — |
| Olho-vigia | voa em círculos em volta do helicóptero e dispara um laser direto | brilho rosa |
| Emissor de raio | mastro que gira dois raios de laser; o raio queima quem passa | o próprio raio visível |
| Tanque flutuante | desliza de um lado para o outro e atira 3 bolas de plasma | brilho antes do tiro |
| Nanodrone | enxame pequeno que persegue e explode no helicóptero | — |
| Portal | fabrica uma aranha a cada 8 s (até 3) enquanto o servidor dele estiver ligado | anel ciano |
| Pilone | cria a bolha de escudo (objetivo) | — |

**Chefe: O Núcleo** (1100 de vida), uma esfera gigante sobre um pedestal no centro, em três etapas:
1. **Escudo:** 4 orbes giram em volta e atiram plasma; dois raios rosa giram a partir do Núcleo. Ele não leva dano até as orbes caírem.
2. **Olho aberto:** alterna anéis de energia que se espalham pelo chão (passe pela abertura do anel) e enxames de nanodrones com um míssil. Fora do olho aberto, ele só leva 15% do dano.
3. **Fúria (abaixo de 30%):** três raios giratórios e dois anéis de cada vez.

**Estrela opcional:** sem tocar em nenhum raio ou anel de energia.

**Fim da história:** antes de cair, o Núcleo manda um sinal para outras bases da Legião, o gancho para as Fases 5 a 8. A tela de fim da campanha já está pronta no código (`telaFinal`) e vai aparecer depois da Fase 8, a fase marcada com `final:true`. Ela mostra o texto do fim da história, as estrelas, a medalha e o recorde de cada fase, a soma dos recordes e o título "Piloto lendário" para quem tem ouro em todas.

**Música:** trilha eletrônica em Si menor, 128 bpm, e uma trilha própria para o chefe final (Mi menor, 146 bpm). Som ambiente: zumbido baixo de máquinas.

### Balanceamento (teste)

- Parado no meio do campo de escudos, sem atirar: cai em cerca de 9 s. Parado no píer, perto da base: não perde blindagem.
- A fase foi jogada até a vitória por simulação, com as três etapas do chefe e a tela final, sem erros.

## 9e. Conteúdo da versão 0.8 — Fase 5: Cânion das Dunas

**Ambiente:** uma ilha de deserto de dia, com areia dourada e marcas de duna, cinco mesas de pedra vermelha, um oásis com água e grama no meio e uma estrada de terra em laço. Plantas e decoração só desta fase: cactos, pedras vermelhas em camadas, moinhos de vento de metal, um poço, tendas dos exploradores e crânios na areia.

**Clima: tempestade de areia.** A cada 55 s, durante 12 s, a tela fica coberta de areia, o mini-mapa mostra só "AREIA!" e o vento empurra o helicóptero (mais fraco no modo fácil). A base avisa 6 s antes.

**Objetivos (ordem livre):**
1. **Parar a caravana:** 3 carretas-robô dão voltas na estrada em laço e atiram rajadas curtas. Cada uma deixa suprimentos ao ser destruída.
2. **Torres-espelho:** 4 torres em cima das mesas. Elas miram (linha amarela tracejada por 1,3 s) e disparam um raio de sol nessa linha.
3. **Salvar os exploradores:** 5 exploradores nos acampamentos, levados à base pelo guincho.
4. **Verme-Rei:** aparece quando os três primeiros estão feitos.

**Legião das Dunas (inimigos só desta fase):**

| Inimigo | O que faz | Aviso |
|---|---|---|
| Escorpião-robô | anda perto de casa e atira um ferrão verde | brilho antes do tiro |
| Verme de areia | anda por baixo da areia (um monte que se mexe) atrás do helicóptero e morde por baixo; só leva dano quando sai | círculo vermelho piscando |
| Abutre-drone | voa em círculos e atira | — |
| Torre-espelho | raio de sol numa linha | linha amarela |
| Carreta-robô | dá voltas na estrada e atira | — |

**Chefe: Verme-Rei** (900 de vida). Nada debaixo da areia atrás do helicóptero, avisa com um círculo vermelho grande, sai mordendo e fica alguns segundos de fora cuspindo bolas de areia em leque. Debaixo da areia não leva dano. Abaixo da metade da vida fica furioso: chama 3 vermes, nada mais rápido e cospe 5 bolas.

**Estrela opcional:** nenhuma mordida de verme.

**Música:** Ré com a escala árabe (frígio dominante), 108 bpm, com zumbido grave. Som ambiente: vento, que fica forte na tempestade.

### Balanceamento (teste)

- Parado na base: não perde blindagem. Parado no meio do deserto: perde cerca de 57 em 12 s.
- Parado colado numa torre-espelho, sem atirar: perde quase toda a blindagem em 12 s (parecido com o campo de escudos da Fase 4).
- A fase foi jogada até a vitória por simulação, sem erros.

## 9f. Conteúdo da versão 0.9 — Fase 6: Geleira Polar

Ilha de neve no extremo norte, seguindo o sinal que o Núcleo mandou. Lago congelado no meio, geleira azul ao norte, pinheiros nevados, iglus, a Estação Aurora (prédio laranja dos cientistas) e icebergs boiando no mar escuro. Neve cai o tempo todo na tela.

**Mecânica da fase: frio no rotor.** Um termômetro aparece abaixo dos objetivos. Voando longe dos mastros aquecedores (laranja, com um círculo quente no chão) ele sobe; perto deles ou pousado na base ele desce rápido. Bolas de gelo dos criocanhões e o sopro do chefe também esfriam. Com o termômetro cheio o rotor congela e o helicóptero fica com 55% da velocidade até esquentar.

**Aliados no campo.** Três patrulheiros estão presos em blocos de gelo que só quebram com foguete ou míssil. Soltos, eles andam de motoneve laranja: atacam o robô mais perto (até 8,5 de distância) e, sem robôs por perto, seguem o helicóptero. Os robôs atiram neles quando estão mais perto deles do que do helicóptero. Eles se consertam devagar sem inimigos perto e rápido na base. O objetivo opcional "Equipe inteira" pede que nenhum seja derrubado.

**Legião Glacial:** pinguins-robô (perseguem a sombra do helicóptero), morsas-tanque (3 pingentes em leque), corujas-drone (bando de 3) e criocanhões (objetivo, 4; bolas de gelo que esfriam o rotor).

**Objetivos:** soltar os 3 patrulheiros, desligar os 4 criocanhões, levar 5 cientistas para a base e vencer o **Urso-Glacial**, que sai da geleira. Ele anda atrás do helicóptero e alterna sopro gelado em cone (aviso amarelo, depois jato azul que segue devagar), patada (círculo vermelho; dano e um anel de pingentes) e chamado de pinguins. Com metade da vida fica furioso: mais rápido e com mais pingentes.

**Música:** Lá menor a 96 bpm, com sinos (onda quadrada duas oitavas acima) e som ambiente de vento.

## 9g. Conteúdo da versão 0.10 — Fase 7: Pântano das Tempestades

Pântano no sul, à noite e debaixo de chuva. Terra baixa cortada por canais de água escura, uma lagoa a leste, manchas de lama, mangues, passarelas de madeira e casas de palafita com luz acesa.

**Mecânica da fase: raios.** A cada 6 a 8,5 segundos (4,5 no difícil) 1 ou 2 círculos amarelos aparecem no chão, um deles perto do helicóptero. Depois de 1,6 s o raio cai: 12 de dano no helicóptero e 40 nos robôs que estiverem no círculo. Se o círculo ficar a menos de 3,5 de um **para-raios**, o raio cai no mastro (marca azul) e não machuca ninguém, então os para-raios são zonas seguras.

**Aliado no campo: o Gavião.** Um helicóptero verde pilotado pelo Téo espera numa plataforma. Três torres roxas de interferência cortam o rádio; quando todas caem ele decola, voa ao lado do helicóptero e atira no robô mais perto (até 7,5 de distância). Os robôs atiram nele também. Se for derrubado, vai consertar na base e volta em 25 segundos. A 3ª estrela pede que ele nunca seja derrubado.

**Legião do Pântano:** jacarés-robô (só andam na água, seguem o helicóptero quando ele está sobre os canais), sapos-robô (pulam e cospem ácido), mosquitos-drone (bandos de 3, fracos) e dragas de lama (objetivo, 4; ficam na água e atiram bolas de lodo).

**Objetivos:** derrubar as 3 torres roxas, afundar as 4 dragas, levar 5 ribeirinhos para a base e vencer a **Garça-Trovão**, que desce das nuvens. Ela anda atrás do helicóptero e alterna bicada (círculo vermelho no lugar marcado), leque de 7 penas e chamado de raios em volta do helicóptero. Com metade da vida fica furiosa: mais raios e chama mosquitos.

**Música:** Mi frígio a 100 bpm, mais escura, com som de chuva no ambiente.

## 9h. Conteúdo da versão 0.11 — Fase 8: Cidadela das Nuvens (Ato 1)

A fase final da campanha é maior e vem em **3 atos**, um por versão (0.11, 0.12 e 0.13). É a única fase com mapa de **96 × 96** (as outras têm 64 × 64): o tamanho do mapa agora depende da fase (`TAM_MAPA`), e o chão e o minimapa se ajustam sozinhos.

**Cenário:** arquipélago de ilhas flutuando acima das nuvens, ao pôr do sol. No lugar do mar há o vazio do céu, com duas camadas de nuvens que andam mais devagar que as ilhas (parece fundo). As ilhas têm a parte de baixo de pedra, cerejeiras rosadas e cristais lilases, e são ligadas por pontes. No centro fica a **Cidadela da Legião**, protegida por um escudo que empurra o helicóptero para fora (ele cai no Ato 2). Há **3 postos de combustível**: parar em cima enche o tanque.

**Ato 1 — A chegada:**
- **Escoltar o dirigível Esperança:** ele espera no oeste e começa a voar quando o helicóptero chega perto. Segue uma rota até a doca, ao lado da base. Para quando tem robô a menos de 5,5 ou quando o helicóptero se afasta. Os robôs atacam o dirigível quando ele está mais perto do que o helicóptero. Duas ondas de robôs aparecem no caminho. Se ele cair, a fase termina.
- **A ilha que cai:** uma ilhota começa a afundar quando o helicóptero se aproxima (uns 55 segundos até sumir). Parar em cima do heliponto por 2,5 segundos faz o helicóptero pousar e os 4 aeronautas embarcarem de uma vez.
- **Gaiolas penduradas:** 3 gaiolas presas por correntes embaixo da beira de uma ilha. Atirar na corrente solta a gaiola, que cai devagar; é preciso pegá-la com o guincho antes que suma (cerca de 16 segundos). Cada gaiola traz 2 aeronautas.
- **Todos na base:** levar os 10 aeronautas até a base H.

Se a ilha ou uma gaiola sumir nas nuvens, as pessoas se salvam de paraquedas, mas a 3ª estrela (**resgate perfeito**) se perde; ela também pede que o dirigível chegue com mais da metade da vida.

**Robôs do céu:** balões-mina (flutuam e explodem ao encostar), gaviões-de-ferro (circulam e mergulham com aviso vermelho), torres-canhão (nas bordas das ilhas) e engrenagens voadoras (giram em volta e soltam um anel de 6 tiros).

**Ao terminar o Ato 1** aparece "Ato 1 de 3 concluído" e o jogo guarda em `save.atos` que o jogador pode seguir para o Ato 2. Enquanto a fase está incompleta (`emObras`), ela não libera o Fênix nem o troféu de fim da campanha.

**Música:** Ré maior, 128 bpm, mais épica.

## 9i. Conteúdo da versão 0.12 — Fase 8, Ato 2: As defesas

Ao terminar o Ato 1, a fase **continua sem parar**: aparece "ATO 2: AS DEFESAS", o progresso é salvo (`save.atos`) e os objetivos mudam. O ato que está sendo jogado fica em `ATO8`, e a definição da fase muda objetivos, montagem, alvos, painel, zonas e falas conforme o ato. Quem já terminou o Ato 1 vê, ao escolher a Fase 8, a tela **"De qual ato?"** (continuar do Ato 2 ou começar do Ato 1). "Tentar de novo" recomeça do ato atual.

**Objetivos do Ato 2:**
- **Carregar o canhão:** 3 baterias na Ilha das Baterias (oeste). Cada uma vai no guincho, como as cargas EMP da Fase 4, até o canhão aliado; parar em cima por 1,5 segundo encaixa a bateria.
- **Anéis de vento:** 6 anéis no ar perto da Ilha do Vento. Passar pelo primeiro liga um relógio (40 segundos; 55 no fácil, 32 no difícil). É preciso passar por todos na ordem; se o tempo acabar, volta para o primeiro.
- **Cidade de baixo:** parar 1,5 segundo em cima do buraco nas nuvens (ao norte) leva o helicóptero para uma cidade antiga embaixo das nuvens, escura, com casas de pedra e uma torre do relógio. Lá há 4 moradores, torres-canhão e engrenagens. Para voltar, para-se 2 segundos na luz verde do meio da cidade (ela também enche o tanque). A cidade fica num canto do mesmo mapa, escondida por um mar de nuvens. Os robôs de cima não descem e os de baixo não sobem.
- **Derrubar o escudo:** com os três prontos, o canhão aliado atira um raio na Cidadela e o escudo cai.

**Aliados nas pontes:** o Gavião (Téo) voa com o helicóptero e 3 patrulheiros ficam nas pontes. A cada 45 segundos a Legião manda gaviões-de-ferro e uma engrenagem contra um patrulheiro. A 3ª estrela pede que nenhum aliado seja derrubado.

## 10. Progressão e metajogo

### História, curiosidades e controle (versão 0.8.4)

Pacote "história e escola" escolhido pelo professor.

**Quadrinhos:** antes de jogar uma fase pela primeira vez aparecem 3 quadros com legenda e balão de fala. O cenário de cada quadro é desenhado com os próprios sprites do jogo sobre um céu da cor da fase (dia, fim de tarde, noite, amanhecer, deserto). Dá para pular, e o botão "História" na tela inicial relê os capítulos das fases liberadas.

**Você sabia?:** cada ambiente tem 4 ou 5 curiosidades reais (faróis e ilhas vulcânicas; estreitos e marés; energia geotérmica e lava; robôs, PEM e data centers; dunas, escorpiões, cactos e cânions). Uma aparece sorteada na pausa, na vitória e na derrota.

**Controle de videogame:** usa a Gamepad API no padrão Xbox/PlayStation. O analógico esquerdo ou o direcional pilotam; A metralhadora, X foguete, Y míssil, B guincho, RB/RT água, LB/LT voo lateral, Start pausa, Back mapa. Nos menus o direcional muda o botão em foco e o A confirma. Por dentro, o controle imita as teclas do teclado.

### Troféus, desafio do dia e Oficina maior (versão 0.8.3)

Pacote de prêmios escolhido pelo professor.

**Troféus:** 19 conquistas numa "sala de troféus" (botão na tela inicial). Cada uma dá 5 peças. Algumas são de uma vez (vencer a primeira fase, derrotar um chefe, vencer sem perder vida, 3 estrelas, vencer em menos de 7 minutos, platina, vencer a última fase) e outras somam todas as partidas, com barra de progresso: 50 e 200 pessoas salvas, 100 e 500 robôs, 30 robôs congelados, os 5 chefes, 5 melhorias e Oficina completa, 2 helicópteros vencedores, 1 e 7 desafios do dia, ouro em todas as fases. Quem já jogava ganha na hora os troféus que já merecia.

**Desafio do dia:** a data sorteia uma fase já liberada e uma regra: só metralhadora (sem foguetes, mísseis e água), tanque furado (+60% de consumo), sem perder vida, contra o relógio (menos de 10 minutos), robôs blindados (+60% de vida) ou mestre da água (congelar 8 robôs). Vencer cumprindo a regra dá 15 peças, uma vez por dia. Recomeçar a fase mantém o desafio; escolher outra fase sai dele.

**Oficina:** três melhorias novas, com 3 níveis cada como as outras: Motor (+6% de velocidade por nível), Guincho (−15% de tempo para pegar pessoas) e Tanque d'água (+1 bomba por nível).

### Bomba d'água e modo difícil (versão 0.8.2)

Escolhidos pelo professor numa lista de sugestões.

**Bomba d'água** (tecla B ou Q; botão ÁGUA no toque). O tanque leva 3 bombas; a base enche uma a cada 1,5 s e a caixa de munição dá mais uma. A bomba cai do helicóptero e, ao bater no chão, abre um círculo de raio 2,3:
- robôs comuns levam 6 de dano e ficam **congelados por 3,5 s** (param de andar, mirar e atirar; os raios giratórios param e não queimam);
- chefes não congelam, só levam 15 de dano;
- vermes de areia são forçados a sair (ficam vulneráveis), e o Verme-Rei também;
- tiros inimigos dentro do círculo se apagam, assim como as erupções da Fase 3 e o fogo dos destroços.

**Dificuldade:** o botão da tela inicial alterna fácil, normal e difícil. O difícil só aparece depois de vencer uma fase. Nele os robôs têm 30% mais vida e atacam 20% mais rápido, o helicóptero leva 40% mais dano e gasta 25% mais combustível. Vencer uma fase com 3 estrelas no difícil (sem trocar a dificuldade no meio) dá a **medalha de platina**, que aparece no lugar do ouro na lista de fases.

### Helicópteros (versão 0.8.1)

Ideia do professor: escolher o helicóptero no início, ter um com cores do exército e um secreto para quem termina o jogo. A escolha fica na tela inicial e é salva. O rádio chama o helicóptero pelo nome escolhido.

| Helicóptero | Visual | Velocidade | Dano recebido | Combustível | Metralhadora | Foguetes | Guincho (pessoa) |
|---|---|---|---|---|---|---|---|
| Libélula (resgate) | creme e verde-água | 100% | 100% | 100% | 100% | +0 | 70% do tempo |
| Jararaca (exército) | verde-oliva camuflado, casulos de foguetes | 86% | 72% | 120% | 120% | +8 | 100% |
| Fênix (secreta) | preta e dourada, asas vermelhas | 115% | 80% | 80% | 130% | +4 | 70% |

A Fênix aparece como uma sombra com cadeado até o jogador vencer a última fase da lista (hoje a Fase 5; quando a Fase 8 existir, a Fase 8). Quem libera uma vez fica com ela para sempre.

- O progresso, as estrelas e o recorde de cada fase ficam salvos no navegador.
- Fases futuras são liberadas em ordem.
- **Oficina** (a partir da versão 0.3): as estrelas compram melhorias simples, que não são obrigatórias para vencer:
  - tanque maior (+15 de combustível);
  - blindagem reforçada (+20);
  - carregador extra (+4 foguetes);
  - guincho rápido (1,0 s em vez de 1,5 s).

## 11. Interface e direção de arte

- **Câmera isométrica** em proporção 2:1 (blocos de 32 × 16 pixels numa tela interna de 640 × 360, ampliada para o tamanho da janela), que segue o helicóptero com suavidade e se adianta um pouco na direção do voo.
- O helicóptero voa a uma **altura fixa**, e a **sombra no chão** mostra a posição real. Isso ajuda a mirar.
- Paleta: mar azul-esverdeado, rocha vulcânica escura, grama viva. Os robôs da Legião são cobre e laranja; os objetos bons são em cores chapadas (amarelo, verde, azul).
- Os objetos usam **sprites em pixel art** gerados a partir de pequenos modelos de voxels (cubinhos) pelo programa `ferramentas/helice-de-aco/sprites.py`. Ele desenha cada modelo na mesma projeção do jogo (1 bloco = 8 voxels) com contorno escuro, gira o helicóptero em 16 direções e o jipe e o barco em 8, e salva tudo em `jogos/helice-de-aco/sprites.js`. Para mudar um sprite, edite o modelo no programa e rode `python ferramentas/helice-de-aco/sprites.py`.
- O chão, as hélices, os canos das torres, o braço do chefe, os tiros, as explosões e as luzes continuam desenhados pelo código. Se o arquivo de sprites faltar, o jogo volta a desenhar tudo por código.
- **HUD:**
  - canto superior esquerdo: barras de blindagem e combustível;
  - canto superior direito: munição das três armas, pessoas a bordo (0/3) e moradores salvos (0/6);
  - logo abaixo: mini-mapa em losango com objetivos (estrela), base (H), moradores (azul) e inimigos fortes (vermelho). Ele fica em cima para não ficar embaixo dos botões de toque;
  - centro: seta discreta na borda da tela apontando para o próximo objetivo.
- Explosões curtas com fumaça; o helicóptero solta faíscas com blindagem baixa.

## 12. Áudio

- Sons gerados na hora com Web Audio, sem arquivos: hélice (zumbido contínuo que muda com a velocidade), tiros, explosões, alarme de combustível, guincho e voz de rádio (bipes).
- **Música gerada na hora** (versão 0.6), sem arquivos. Cada trilha tem 4 compassos de acordes, duas melodias que se revezam (8 compassos até repetir), baixo, acompanhamento e bateria sintetizada. As trilhas ficam no objeto `TRILHAS` e as melodias são escritas como texto (`"E5:2"` = nota Mi 5 durante 2 semicolcheias, `".:4"` = pausa).

| Trilha | Clima | Tom e andamento | Instrumentos |
|---|---|---|---|
| Fase 1 · Ilha do Farol | aventura tropical, alegre | Dó maior, 120 bpm | melodia quadrada, arpejo, baixo saltitante, bateria completa |
| Fase 2 · Estreito dos Barcos | pôr do sol, melancólica | Ré menor, 104 bpm | melodia suave (triângulo), colchão de acordes, tambores |
| Fase 3 · Usina Geotérmica | noite tensa | Mi frígio, 92 bpm | baixo pulsando, zumbido grave, melodia com eco, batidas de metal |
| Chefe | urgente | Lá menor, 138 bpm, muda de tom em cada fase | baixo em oitavas, arpejo rápido |
| Menu e Oficina | tranquila | Sol maior, 84 bpm | melodia suave e arpejo |

- Vinhetas curtas de vitória (fanfarra) e de derrota (notas descendo).
- **Som ambiente:** ondas do mar nas fases 1 e 2 e o ronco grave do vulcão na fase 3, com borbulhas de lava de vez em quando.
- Explosões com uma batida grave por baixo do chiado; jato de vapor das válvulas com chiado próprio.
- O som começa no primeiro toque ou tecla, e a música do menu já toca na tela inicial.
- Botão de som ligado/desligado na pausa, e a escolha fica salva.

## 13. Arquitetura técnica

- Um único arquivo: `jogos/helice-de-aco/index.html` (HTML, CSS e JavaScript juntos), igual aos outros jogos do portal.
- `canvas` 2D com laço de jogo por `requestAnimationFrame` e passo fixo de lógica (60 vezes por segundo).
- O mundo é guardado em coordenadas normais (x, y) e só é convertido para isométrico na hora de desenhar. Os objetos são ordenados por profundidade (x + y) antes de desenhar.
- A fase é descrita por dados (um objeto com mapa, inimigos, itens e objetivos), para facilitar novas fases.
- Salvamento em `localStorage` com a chave `heliceDeAco.v1` (recorde, estrelas e melhor tempo por fase, som e música).
- `?capa` no endereço monta uma cena parada para capturar a capa do portal (1280 × 720).
- Pausa automática quando a aba perde o foco.
- Constante `VERSAO` no jogo, igual à `versao` do catálogo.

### Modelo de dados da fase (resumo)

```js
{
  id: "ilha-do-farol",
  nome: "Ilha do Farol",
  mapa: ["...", "..."],            // linhas de blocos: mar, areia, grama, rocha, estrada
  base: { x: 32, y: 58 },
  inimigos: [{ tipo: "torre", x: 30, y: 10 }],
  itens: [{ tipo: "galao", x: 40, y: 40 }],
  moradores: [{ x: 50, y: 30 }],
  objetivos: [
    { id: "radio", tipo: "destruir", alvos: ["antena1", "antena2", "antena3"] },
    { id: "vila", tipo: "resgatar", quantidade: 6 },
    { id: "semDanos", tipo: "preservar", opcional: true }
  ]
}
```

## 14. Privacidade

- Não há conta, login nem envio de dados. Tudo fica no navegador do jogador.

## 15. Balanceamento

### Referências iniciais

- Um jogador médio deve terminar a Fase 1 em 10 a 14 minutos.
- Ao fazer os objetivos em qualquer ordem, o jogador deve precisar de **1 ou 2 paradas** para combustível. As duas viagens obrigatórias até a base já reabastecem. Os galões ficam espalhados de forma que nunca falte um a menos de 25 segundos de voo.
- A torre antiaérea sozinha não deve tirar mais de 30% da blindagem de quem a ataca de frente com mísseis.

### Processo

1. Jogar a fase 5 vezes anotando o tempo, as vidas perdidas e o combustível no fim.
2. Ajustar um número por vez.
3. Testar no celular, porque o toque é mais difícil que o teclado.

## 16. Roadmap

### 0.1 — Protótipo jogável

Voo, três armas, guincho, os seis inimigos, Fase 1 completa com chefe, HUD, mini-mapa, controles de toque e salvamento. O jogo entra no catálogo do portal na categoria **Naves**.

### 0.2 — Polimento

Ajuste de dificuldade, efeitos de tela (tremor leve nas explosões), música, tela de briefing com rádio e tutorial de 1 minuto no início da Fase 1.

Feito na versão 0.2.0 (a Fase 1 passa a ser o modelo para as próximas):

- **Controles:** o helicóptero balança de leve no ar; o guincho desce até mais rápido e encaixa o helicóptero sozinho em cima do item; clarão no cano da metralhadora; colchetes amarelos mostram o alvo da metralhadora e vermelhos mostram o míssil travado; no celular, um círculo mostra onde arrastar.
- **Visual:** explosões com onda de choque, clarão e pedaços; marcas queimadas no chão; escombros soltando fumaça; vento do rotor faz ondas na água e poeira na terra; sombras de nuvens; borda vermelha na tela quando o helicóptero leva dano ou está com pouca blindagem.
- **Missões e roteiro:** lista de objetivos sempre visível à esquerda com contadores; o nome de cada área aparece na primeira visita (Morro das Antenas, Vila Coqueiral, Farol da Ponta Norte) junto com falas no rádio; o rádio mostra quem fala com cor (Base, Iara, moradores); faixa grande de "objetivo concluído" e de alerta do chefe; moradores agradecem ao subir; dicas de tutorial aparecem na hora certa, uma de cada vez.
- **Dificuldade:** a base H também recarrega a munição; modo fácil (dano x0,55 e combustível gasto x0,6), na tela inicial e na pausa; barra de vida do Guardião com aviso de núcleo aberto; abaixo da metade da vida ele solta mais mísseis; a tela de derrota dá uma dica.

### 0.3 — Fase 2: Estreito dos Barcos (feito)

Missão sobre o mar: escoltar uma balsa de moradores, afundar barcos-patrulha e resgatar náufragos. Também trouxe a tela de escolher a fase e o objeto `FASES`, que guarda tudo o que muda de uma fase para outra.

### 0.4 — Oficina e medalhas (feito)

- **Peças:** vencer uma fase dá 1 peça a cada 1000 pontos e 5 por estrela conquistada pela primeira vez; perder dá 1 peça a cada 2000 pontos, para o aluno que ainda está aprendendo também avançar.
- **Melhorias** (3 níveis cada, custo 6, 12 e 20 peças; 152 peças para completar tudo):

| Melhoria | Efeito por nível |
|---|---|
| Blindagem | −12% de dano recebido |
| Tanque | −15% de combustível gasto no voo |
| Metralhadora | +25% de dano por bala |
| Arsenal | +6 foguetes e +2 mísseis na carga máxima |

- **Medalhas:** 1 estrela = bronze, 2 = prata, 3 = ouro; aparecem na tela de vitória e na escolha de fase.
- A Oficina abre na tela inicial, na vitória e na derrota. Tudo fica salvo em `heliceDeAco.v1` (`pecas` e `oficina`).

### 0.5 — Fase 3: Usina Geotérmica (feito)

Missão noturna com holofotes inimigos, válvulas de vapor e um chefe em duas etapas (seção 9c).

### 0.6 — Som e música (feito)

Uma trilha por fase, música de chefe e de menu, vinhetas e som ambiente (seção 12).

### 0.7 — Fase 4: O Núcleo e o desembarque (feito)

Fortaleza de metal ao amanhecer e chefe em três etapas (seção 9d). Ao pousar na base, os resgatados descem um por um e andam até o hangar, um pedido do teste com o professor. A ideia antiga de fazer a fase na cratera do vulcão mudou, porque o vulcão já é o ambiente da Fase 3.

### Campanha com 8 fases (decidido em 10 de dezembro de 2026)

Depois do teste das três primeiras fases (controles, música e dificuldade aprovados), a campanha cresce para 8 fases. Cada uma tem ambiente, clima, inimigos, tecnologia, construções e plantas próprios.

| Versão | Fase | Ambiente | Ideia principal |
|---|---|---|---|
| 0.8 | 5 · Cânion das Dunas (feito) | deserto de dia, com tempestades de areia que escondem a tela | Legião das Dunas: escorpiões-robô, vermes de areia e caravanas (seção 9e) |
| 0.9 | 6 · Geleira Polar | neve caindo, gelo que racha e mar congelado | Legião Polar: robôs de neve, quebra-gelos e pesquisadores presos |
| 0.10 | 7 · Pântano das Tempestades | selva alagada sob chuva, névoa e raios | Legião Verde: robôs camuflados entre árvores gigantes |
| 0.11 | 8 · Cidadela das Nuvens | cidade no topo de uma montanha, acima das nuvens | fonte do sinal da Legião, chefe final da história e tela de fim da campanha |

### 1.0 — Lançamento

Depois das 8 fases: polimento a partir do que os jogadores disserem, revisão de textos e de dificuldade, nova capa e anúncio no portal.

## 17. Critérios de qualidade

- Roda a 60 quadros por segundo num notebook escolar comum e num celular intermediário.
- Dá para jogar a Fase 1 inteira só com toque.
- Nenhum objetivo fica impossível: se um morador ou uma carga cair num lugar sem acesso, ele volta ao ponto inicial.
- O jogador sempre sabe o próximo passo, pelo mini-mapa, pela seta e pela lista de objetivos na pausa.
- Nenhum texto fica cortado em telas de 360 px de largura (celular deitado).

## 18. Riscos e respostas

| Risco | Resposta |
|---|---|
| Visão isométrica confunde a mira | sombra no chão, mira automática leve e linha de mira tracejada |
| Celular fica lento com muitos objetos | limitar partículas e desenhar só o que está na tela |
| Combustível frustra iniciantes | alarme cedo, descida de emergência e galões bem distribuídos |
| Parecer cópia de jogo comercial | cenário, nomes, missões e visual próprios; nada de guerra real |
| Arquivo único crescer demais | fases descritas por dados e funções curtas por sistema |

## 19. Definição de pronto para uma fase nova

1. Mapa, inimigos, itens e objetivos descritos por dados.
2. Briefing de rádio escrito.
3. Pelo menos 1 objetivo opcional que vale estrela.
4. Testada 5 vezes no computador e 2 no celular.
5. Tempo médio dentro da faixa planejada.
6. `VERSAO`, catálogo, novidades e este GDD atualizados.

## 20. Histórico do documento

- **0.20 (10 de dezembro de 2026):** Fase 8, Ato 2: baterias para o canhão aliado, anéis de vento, cidade embaixo das nuvens, aliados nas pontes e escolha de ato com progresso salvo (versão 0.12.0 do jogo, seção 9i).
- **0.19 (10 de dezembro de 2026):** Fase 8, Cidadela das Nuvens, Ato 1: mapa maior (96 × 96), dirigível para escoltar, ilha que cai, gaiolas penduradas e robôs do céu (versão 0.11.0 do jogo, seção 9h).
- **0.18 (10 de dezembro de 2026):** Fase 7, Pântano das Tempestades, com raios e para-raios, o Gavião (helicóptero aliado) e a chefe Garça-Trovão (versão 0.10.0 do jogo, seção 9g).
- **0.17 (10 de dezembro de 2026):** Fase 6, Geleira Polar, com frio no rotor, patrulheiros aliados e o chefe Urso-Glacial (versão 0.9.0 do jogo, seção 9f).
- **0.16 (10 de dezembro de 2026):** quadrinhos, curiosidades e controle de videogame (versão 0.8.4 do jogo, seção 10).
- **0.15 (10 de dezembro de 2026):** troféus, desafio do dia e três melhorias novas na Oficina (versão 0.8.3 do jogo, seção 10).
- **0.14 (10 de dezembro de 2026):** bomba d'água e modo difícil com platina (versão 0.8.2 do jogo, seção 10).
- **0.13 (10 de dezembro de 2026):** escolha de helicóptero, Jararaca e Fênix secreta (versão 0.8.1 do jogo, seção 10).
- **0.12 (10 de dezembro de 2026):** Fase 5, Cânion das Dunas (versão 0.8.0 do jogo, seção 9e).
- **0.11 (10 de dezembro de 2026):** Fase 4, O Núcleo, e o desembarque dos resgatados (versão 0.7.0 do jogo, seção 9d); campanha ampliada para 8 fases (seção 16).
- **0.10 (10 de dezembro de 2026):** música e som ambiente da versão 0.6.0 do jogo (seção 12).
- **0.9 (10 de dezembro de 2026):** Fase 3 (Usina Geotérmica) feita na versão 0.5.0 do jogo (seção 9c).
- **0.8 (8 de dezembro de 2026):** Oficina e medalhas feitas na versão 0.4.0 do jogo (seção 16, 0.4).
- **0.1 (2 de dezembro de 2026):** primeira versão. Define o conceito, os controles, os recursos, os inimigos, a Fase 1 e o roadmap.
- **0.3 (2 de dezembro de 2026):** sprites em pixel art gerados por voxels para o helicóptero, os inimigos, o chefe, as construções, os itens, as palmeiras e os moradores.
- **0.7 (4 de dezembro de 2026):** a Fase 2 foi refeita com ambiente e inimigos só dela (Legião Naval, porto de contêineres, basalto ao pôr do sol) e ficou registrada a regra de que nenhuma fase repete ambiente ou inimigos. Os soldados-robô da Fase 1 ganharam sprite novo e os moradores perderam a caixa preta em volta (erro no contorno do gerador de sprites).
- **0.6 (4 de dezembro de 2026):** Fase 2 (Estreito dos Barcos) feita na versão 0.3.0 do jogo; a Oficina passou para a 0.4.
- **0.5 (3 de dezembro de 2026):** jogo 0.2.1 passa a usar o direcional clássico por padrão (cima vai para onde o bico aponta, baixo dá ré, lados giram, Shift + lados voa de lado), como nos jogos de helicóptero dos anos 90; o direcional pela tela continua como opção na tela inicial e na pausa.
- **0.4 (3 de dezembro de 2026):** registra o polimento da versão 0.2.0 do jogo (seção 16, 0.2).
- **0.2 (2 de dezembro de 2026):** ajustes feitos ao programar a versão 0.1.0 do jogo. O guincho passou para `L`/`E`, porque `Shift` é o voo lateral. O combustível gasta 0,2 por segundo (antes 0,5, que obrigava paradas demais). Os itens são pegos em 0,8 s. As casas só sofrem dano de explosões. O mini-mapa foi para cima. Os números dos inimigos foram ajustados depois dos primeiros testes.
