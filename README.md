# Portal Pixel (nome provisório)

## 🎮 EM DESTAQUE — Portal Pixel Studio: Neon Streets

> **Playtest Alpha 0.3.5** — laboratório experimental de combate com cenário raster com profundidade parcial, iluminação, HUD e 16 poses de personagens (animação em revisão); não é o jogo final.

| Acesso rápido | Link |
|---|---|
| 🖥️ Baixar jogo Windows x64 (34,9 MB) | [DOWNLOAD WINDOWS](https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47716177320/artifacts/16014699899) |
| 🌐 Baixar versão Web (10,4 MB) | [DOWNLOAD WEB](https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47716177320/artifacts/16015148268) |
| 📦 Central de builds e próximas versões | [GitHub Actions — Playtest Builds](https://github.com/Hebersonmiliano/portal-jogos/actions/workflows/portal-pixel-playtest.yml?query=branch%3Afeat%2Fstudio-playtest-alpha) · [Execução confirmada](https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47716177320) |
| 🎨 Prévia real e atlas PNG | [BAIXAR PRÉVIA](https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47716177320/artifacts/16015602328) |
| 🛠️ Projeto editável Godot | [DOWNLOAD PROJETO](https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47716177304/artifacts/16014764598) |
| 📘 GDD e instruções | [GDD](https://github.com/Hebersonmiliano/portal-jogos/blob/feat/studio-playtest-alpha/docs/studio/streets-of-rage-remake/GDD.md) · [Como jogar](https://github.com/Hebersonmiliano/portal-jogos/blob/feat/studio-playtest-alpha/studio-projects/neon-streets/docs/PLAYTEST.md) |

**Windows:** entre no GitHub, baixe o ZIP, extraia tudo e abra `NeonStreets.exe`. Não precisa instalar o Godot. Os downloads desta execução expiram em 05/01/2027; consulte a central de builds para novas versões. Web ainda não hospedada. 219 verificações automatizadas aprovadas; playtest manual pendente.

---

Site de jogos estático: HTML, CSS e JavaScript puros, sem instalação e sem build.
Abra `index.html` com dois cliques para testar.

## Estrutura

```
index.html            vitrine (destaque, filtros, busca, favoritos, recentes)
jogo.html             página de cada jogo (?id=...)
jogos.js              CATÁLOGO: nome do site, gêneros e lista de jogos
assets/               estilo e scripts do site
jogos/<id>/           cópia de cada jogo (index.html na raiz da pasta)
atualizar-jogos.ps1   copia os jogos das pastas de desenvolvimento para jogos/
_headers              cabeçalhos COOP/COEP (Cloudflare Pages / Netlify) para Godot
```

## Adicionar um jogo

### Hélice de Aço

Jogo de helicóptero com câmera isométrica em jogos/helice-de-aco/index.html: um único arquivo HTML com Canvas 2D e Web Audio, sem bibliotecas nem imagens externas. Versão 0.12.0 com oito fases (a Fase 6, Geleira Polar, tem frio no rotor e patrulheiros aliados; a Fase 7, Pântano das Tempestades, tem raios, para-raios e o Gavião, helicóptero aliado; a Fase 8, Cidadela das Nuvens, tem o maior mapa e chega em 3 atos, com os Atos 1 e 2 já prontos), a Oficina e música própria para cada fase (melhorias de blindagem, tanque, metralhadora e arsenal, pagas com peças ganhas nas missões; medalha de bronze, prata ou ouro por fase). Fase 1 (Ilha do Farol): quatro objetivos em ordem livre, guincho para resgatar moradores e pegar itens, blindagem, combustível e três armas, seis tipos de inimigo e o chefe Guardião do Farol. Fase 2 (Estreito dos Barcos): ambiente próprio (basalto ao pôr do sol, porto de contêineres) e inimigos próprios da Legião Naval, escolta de uma balsa, náufragos no mar e o chefe Couraçado Ferrugem. Fase 3 (Usina Geotérmica): missão noturna (tela escura com buracos de luz) numa ilha vulcânica com rios de lava, holofotes que dão alarme, inimigos da Legião Térmica, válvulas de vapor para fechar pairando em cima e o chefe em duas etapas Forja Viva / Núcleo Ardente. Fase 4 (O Núcleo): fortaleza de metal ao amanhecer, pilones com bolhas de escudo, raios giratórios, cargas EMP levadas no guincho até os servidores, jaulas com tripulantes e o chefe O Núcleo (orbes, anéis de energia e fúria). Fase 5 (Cânion das Dunas): deserto com mesas de pedra e oásis, caravana de carretas em laço (CARAVANA), vermes de areia escondidos, torres-espelho, tempestade de areia a cada 55 s (vento e mini-mapa escondido) e o chefe Verme-Rei. Na tela inicial o jogador escolhe o helicóptero (lista HELIS: Libélula, Jararaca do exército e a Fênix secreta, liberada ao vencer a última fase; save.heli e save.fenix); cada um muda velocidade, dano recebido, consumo, dano da metralhadora, foguetes e tempo do guincho. História em quadrinhos antes de cada fase (HIST, telaQuadrinho, save.hist), curiosidades reais por ambiente (SABIA) e controle de videogame pela Gamepad API (gamepad(), que imita as teclas). Troféus (CONQ, save.conq e contadores em save.est; 5 peças cada), desafio do dia sorteado pela data (DESAFIOS, desafioDoDia, save.diaFeito; 15 peças) e Oficina com 7 melhorias (motor, guincho e tanque d'água novos). Bomba d'água (tecla B/Q, 3 por tanque, função splash): congela robôs (e.gelo), apaga tiros e erupções e tira vermes da areia. Dificuldade fácil/normal/difícil (save.dificil): o difícil libera após vencer uma fase e dá medalha de platina com 3 estrelas. Ao pousar na base, os resgatados descem um por um e andam até o hangar (lista G.desemb). O plano vai até a Fase 8; a tela de fim da campanha (telaFinal) aparece na fase marcada com final:true. Regra do projeto: cada fase nova tem ambiente, inimigos, construções e plantas que não aparecem em outra fase. Cada fase fica no objeto FASES do jogo (mapa, inimigos, objetivos, áreas, rádio e chefe), o modelo para as próximas. Recorde, estrelas, melhor tempo, peças e melhorias da Oficina ficam no localStorage (heliceDeAco.v1). Os sprites ficam em jogos/helice-de-aco/sprites.js e são gerados por python ferramentas/helice-de-aco/sprites.py (modelos de voxels; precisa de Pillow). O documento de design (GDD) fica em guias/helice-de-aco.md. A capa (assets/helice-de-aco/capa.jpg) sai do próprio jogo: abra jogos/helice-de-aco/index.html?capa e capture a tela em 1280x720.

### Enxame Ferrugem

Jogo de nave com rolagem lateral em jogos/enxame-ferrugem/index.html: um único arquivo HTML com Canvas 2D, sem bibliotecas nem imagens externas. Tiro carregado, o Núcleo (esfera que bloqueia tiros e pode ser lançada e chamada de volta) com três armas, cinco tipos de inimigo e a Mãe-Colmeia no fim do túnel. Recorde no localStorage (enxame-hi). É o primeiro jogo do gênero Naves, que também ganhou link no menu do topo. A capa (assets/enxame-ferrugem/capa.jpg) sai do próprio jogo: abra jogos/enxame-ferrugem/index.html?capa e capture a tela em 1280x720.

Os sprites (pixel art) ficam em jogos/enxame-ferrugem/sprites.png, com o mapa em sprites.js. Os dois são gerados por `python ferramentas/sprites-enxame/gerar.py`, que também cria a prancha assets/enxame-ferrugem/kit-sprites.png para ver o kit inteiro. Para mudar um sprite, edite o desenho no gerador e rode de novo.

### Asfalto Turbo

Corrida pseudo-3D em jogos/asfalto-turbo/index.html: um único arquivo HTML com Canvas 2D e Web Audio, sem bibliotecas nem imagens externas (carros, cenários e sons são gerados por código). Quatro pistas, três carros, sete rivais, nitro, campeonato com pontos e recordes no localStorage. É o primeiro jogo do gênero Corrida, que também ganhou link no menu do topo. A capa (assets/asfalto-turbo/capa.jpg) sai do próprio jogo: abra jogos/asfalto-turbo/index.html?capa e capture a tela em 1280x720.

### FAÍSCA 2 — Castelo das Cinzas

Campanha Web 0.5.0 em jogos/faisca-2/, com execução JS/WASM/PCK versionada. O projeto Godot permanece no repositório privado; esta é a cópia de distribuição autorizada para jogar no portal. O catálogo, carrossel e aba de apresentação incluem o jogo, com oito capturas, arte do Faísca, história sem revelar o desfecho e explicações das mecânicas. assets/faisca2.js e assets/faisca2.css compõem a apresentação; as imagens ficam em assets/faisca-2/.

O iframe só é criado após clicar em jogar. Recomendado para computador; sem controles de toque. A campanha está em polimento. O link j/faisca-2/ contém os metadados para divulgação com a imagem previas/faisca-2.jpg. A versão publicada é copiada do pacote builds/FAISCA2-CAMPANHA-WEB.zip do projeto, sem .git, scripts de desenvolvimento ou arquivos .import. Testes: node --test tests/apresentacao.test.cjs.

1. Coloque o jogo em `jogos/<id>/` (ou adicione a origem em `atualizar-jogos.ps1` e rode o script).
2. Adicione uma entrada em `jogos.js` copiando uma existente.
3. Opcional: uma imagem `capa.png` (16:9, por exemplo 640×360) e o caminho dela no campo `capa`.

Campos úteis: `status: "em-breve"` mostra o jogo na seção "Em breve", sem botão de jogar;
`destaque: true` permite que ele apareça no banner; o selo "Novo" aparece sozinho nos 30 dias após `lancamento`.

## Card de SECURITY TEST

O campo `vitrineIndustrial` no catálogo apresenta o robô original, uma chamada e três textos sobre o desafio. O card aparece na página inicial conforme a busca e o gênero selecionados, e na página do jogo antes de iniciar. O botão do card inicia o mesmo jogador existente. O cartão da grade também mostra o robô e um resumo. Os textos são de apresentação; não são avaliações de visitantes.

Os estilos ficam em `assets/security-test.css`; `assets/security-test/` contém o sprite do robô e o fundo industrial, copiados dos recursos originais do projeto Godot. Esses arquivos de apresentação ficam fora da pasta da exportação para serem preservados quando ela for atualizada.

## Do Zero ao Império Industrial 2

A sequência fica em `jogos/imperio-industrial-2/` (cópia de distribuição do repositório `Do-Zero-ao-Imp-rio-Industrial-2`: `index.html`, `style.css` e `js/`, com o Three.js local). A apresentação usa o campo `vitrineImperio2` no catálogo, `assets/imperio-industrial-2.js` e `.css`, e sete capturas reais do jogo em `assets/imperio-industrial-2/`. Aparece na página do jogo (completa, com cenas, recursos e botão de jogar) e na vitrine da página inicial (resumida). Para atualizar, copie os três itens do repositório do jogo, aumente `versao` no catálogo e acrescente a versão em `novidades`.

O guia completo fica em `guias/imperio-industrial-2.html` (campo `guia` no catálogo, com links no destaque e no fim da apresentação). Ele é gerado do `docs/GUIA.md` do repositório do jogo, para os dois ficarem iguais:

```bash
python3 ferramentas/guias/gerar.py ../Do-Zero-ao-Imp-rio-Industrial-2/docs/GUIA.md imperio-industrial-2
```

O estilo das páginas de guia está em `assets/guia.css`.

Verificação: `node tests/imperio-industrial-2.cjs`.

## Godot (FoxAventura)

`SECURITY TEST` está integrado em `jogos/security-test/`, com a exportação Web sem threads do Godot 4.7.2. O catálogo oferece teclado, Xbox e toque, e usa uma capa capturada do jogo. A origem de desenvolvimento, na estrutura local, é `../teste-de-seguranca/builds/web/`; o atualizador copia essa exportação e conserva a capa. Para atualizar, reexporte, copie os arquivos Web, aumente `versao` no catálogo e atualize a chave de cache de `jogos.js` nas páginas.

Exporte com o preset **Web** para `jogos/foxaventura/` e renomeie o HTML gerado para `index.html`.
Se exportar **sem threads** (Godot 4.3+), ele roda em qualquer hospedagem e no celular. Com threads,
o site precisa dos cabeçalhos do arquivo `_headers`.

## Publicar

### Pixel Quiz Ao Vivo

Disponível em `jogo.html?id=pixel-quiz`, em `jogos/pixel-quiz/` (um único `index.html`). Versão 1.3.0. Plataforma de quiz ao vivo para a sala de aula, com seis tipos de atividade: múltipla escolha, verdadeiro ou falso, digite a resposta (aceita acentos e um erro de digitação), ordenar, estimativa e enquete.

- **Editor:** os quizzes ficam no `localStorage` do navegador (`pixelquiz.quizzes.v1`) e podem ser baixados e importados em JSON. Na primeira visita aparece um quiz de demonstração com um exemplo de cada tipo.
- **Importar:** quizzes prontos entram pelo botão **Importar arquivo** (.json no formato do botão Baixar, ou uma lista de perguntas). O gerador com IA da versão 1.1 foi removido na 1.2.
- **Ao vivo:** o navegador do apresentador é a sala. A conexão é feita por WebRTC com a biblioteca PeerJS (CDN unpkg, versão 1.5.4) e o servidor público de sinalização do PeerJS, sem backend próprio. Os alunos entram por `jogos/pixel-quiz/index.html?pin=NNNNNN` ou pelo QR Code (gerado com `assets/vendor/qrcode.js`). Se a aba do apresentador fechar, a partida acaba.
- **Pontuação:** até 1000 pontos por acerto, conforme a rapidez (o dobro nas perguntas “valendo dobro”), mais um bônus de 100 por acerto seguido (até 500). Na estimativa, a pontuação cai conforme a distância da resposta dentro da margem. Enquete não vale pontos. No fim, o apresentador baixa o resultado em CSV.
- **Treinar:** joga o quiz sozinho neste aparelho, sem conexão.
- **Música:** gerada no navegador (Web Audio, sem arquivos), com temas para sala, pergunta (acelera nos últimos 5 segundos), ranking e pódio. Toca no telão e no treino; os celulares só têm os efeitos. O botão “Música” liga e desliga, e a escolha fica salva no navegador.

### Arena Dev

Disponível em `jogo.html?id=arena-dev`, em `jogos/arena-dev/` (um único `index.html`, HTML5, CSS3 e JavaScript puros, sem bibliotecas). Versão 1.0.0. Torneio eliminatório para Desenvolvimento de Sistemas: o aluno enfrenta adversários do computador em quartas, semifinal e final; quem acerta primeiro marca o ponto e vence quem fizer 5. As perguntas são geradas na hora em seis categorias (aritmética, precedência de operadores em JavaScript, binário/hexadecimal, potências de 2, lógica booleana e resto/divisão inteira), em três níveis. Há também Treino de 60 segundos e modo 2 jogadores.

Ranking: com a turma escolhida, a melhor pontuação vai para o banco do Portal de Avaliações (jogo `arena-dev`, trilhas `torneio` e `treino`, até 15000 pontos), com as abas Escola, Minha turma e Este aparelho. Depende da entrada `arena-dev` em `server/games.mjs` do repositório `portal-de-avaliacoes` publicada; até lá o jogo guarda as pontuações numa fila no navegador e mostra o ranking do aparelho.

Apresentação: o campo `vitrineArena` no catálogo usa `assets/arena-dev.js` e `.css`, com a capa, as capturas e o GIF reais do jogo em `assets/arena-dev/`. Aparece na página do jogo e na vitrine da página inicial; o jogo também está no carrossel. O link de compartilhamento fica em `j/arena-dev/`.

### Trilha Dev (antes Missão HTML5)

Disponível em `jogo.html?id=missao-html5`, em `jogos/missao-html5/` (um único `index.html`, sem bibliotecas). Versão 1.7.0. Com uma turma escolhida, o jogo envia o melhor resultado de cada fase ao banco do Portal de Avaliações (repositório `portal-de-avaliacoes`, que publica uma cópia do jogo em `trilha-dev.html`); sem turma, tudo fica no navegador. O id, as pastas e os arquivos continuam como `missao-html5`, para não quebrar os links já compartilhados nem o progresso salvo dos alunos. Jogo de perguntas para o curso de Desenvolvimento de Sistemas, com seis trilhas (HTML5, CSS, JavaScript, lógica de programação, banco de dados e Git), 21 fases e 210 questões. Cada fase sorteia 5 questões; há vidas, cronômetro de 40 segundos que pode ser desligado, XP, patentes, ranking salvo no navegador e um certificado por trilha.

A apresentação usa o campo `vitrineMissao` no catálogo, `assets/missao-html5.js` e `.css`, e a capa e as capturas reais em `assets/missao-html5/`. Aparece na página do jogo e na vitrine da página inicial, e lista as atualizações a partir do campo `novidades`.

A documentação do jogo (GDD) fica em `guias/missao-html5.md` e vira a página `guias/missao-html5.html` (campo `guia` no catálogo):

```bash
python3 ferramentas/guias/gerar.py guias/missao-html5.md missao-html5 "Documento de design (GDD) de Trilha Dev: objetivos, mecânicas, conteúdo das 21 fases, telas, arquitetura, testes e histórico de versões."
```

Para publicar uma versão nova: altere o jogo, aumente `VERSAO` no jogo e `versao` no catálogo, acrescente a versão no início de `novidades`, atualize o GDD, gere o guia de novo e troque a chave de cache de `jogos.js` nas duas páginas. O link de compartilhamento fica em `j/missao-html5/`.

### Brisa

Disponível em `jogo.html?id=brisa`, com a cópia de distribuição em `jogos/brisa/` (um único `index.html`, HTML5 com Canvas 2D e Web Audio, sem bibliotecas). Versão 0.2.0: jogo cozy de sobrevivência e crafting em pixel art isométrica, com personagem articulado, casa em seis fases com interior, pesca no lago e no mar, machado, picareta e minérios, Bancada, Forno e Fogão, horta e trilha lo-fi gerada no navegador. Funciona no computador e no celular e salva no `localStorage`.

A capa `jogos/brisa/capa.png` é uma captura real do jogo (casa pronta, horta e lago no fim da tarde). O link de compartilhamento fica em `j/brisa/`.

Fonte do jogo: https://github.com/Hebersonmiliano/Brisa . Para atualizar, copie o `index.html` do repositório para `jogos/brisa/` (a capa fica preservada), aumente `versao` no catálogo, acrescente a versão em `novidades` e atualize a chave de cache de `jogos.js` nas duas páginas.

### Profundezas

Disponível em `jogo.html?id=profundezas`, com a cópia de distribuição em `jogos/profundezas/` (`index.html`, `css/` e `js/`, HTML5 puro, sem bibliotecas). Versão 1.5.0: baú novo com abas, organizar e favoritos, chefes corrompidos e a Chama Corrompida no andar 100, guia completo, formulário Dar opinião, alquimista e joalheiro com ingredientes, elixires e gemas, conjuntos de equipamento com bônus de 2 e 4 peças, você escolhe o que vestir (equipar automático opcional), escolha de classe, arco, cajado e martelo com ataques próprios, 9 espaços de equipamento (capacete, luvas, botas, amuleto, dois anéis e asas), asas dos chefes que transformam a esquiva num voo, árvore de habilidades com degraus e supremas, nova curva de dificuldade, chave do andar, efeitos especiais nos itens, modificadores nas Profundezas Infinitas, vila explorável com moradores, diálogos com retratos, cenas ilustradas, história com capítulos, quadro de missões, Profundezas Infinitas, decoração e iluminação por bioma, mochila maior, equipar melhores, vender tudo, Runa e Portal de Retorno, suporte a controle (Xbox, PlayStation e genéricos), inimigos que contornam paredes, tutorial com dicas, comportamentos próprios para os 20 inimigos, mapas variados com armadilhas, salas secretas e salas especiais, animações, sprites próprios para 20 inimigos e 5 chefes, árvore de habilidades (Guerreiro, Caçador e Arcano), ataques exclusivos dos chefes, trilha sonora original em chiptune (vila, cinco biomas e chefes, tecla M liga/desliga), 50 andares procedurais em cinco biomas, chefe a cada 10 andares, loot em cinco raridades, vila com estalagem, mercado, ferreiro, alfaiate e baú. Funciona no computador e no celular (controles de toque) e salva o progresso no `localStorage` do navegador.

A capa `jogos/profundezas/capa.png` é uma captura real das Ruínas Submersas (v1.3, herói com asas de fogo e conjunto da Brasa). O link de compartilhamento fica em `j/profundezas/`.

O guia fica em `guias/profundezas.html` (campo `guia` no catálogo), gerado do `docs/GUIA.md` do repositório do jogo, com as imagens em `assets/profundezas/`:

```bash
python3 ferramentas/guias/gerar.py ../profundezas/docs/GUIA.md profundezas "Guia completo de Profundezas: controles, classes, armas, equipamento, conjuntos, asas, habilidades, alquimista, joalheiro e dicas para os chefes."
```

O gerador aceita uma descrição opcional da página como terceiro argumento. Jogos com o campo `guia` ganham o botão "📖 Guia" na linha de ações da página do jogo.

Fonte do jogo: https://github.com/Hebersonmiliano/Profundezas . Para atualizar, copie `index.html`, `css/` e `js/` do repositório para `jogos/profundezas/` (a capa fica preservada), aumente `versao` no catálogo, acrescente a versão em `novidades` e atualize a chave de cache de `jogos.js` nas duas páginas.

### Café com Patas

Disponível em `jogo.html?id=cafe-com-patas`, com a exportação Godot 4.7.2 sem threads em `jogos/cafe-com-patas/`. Versão 1.3: bandeja com dois produtos, oito clientes em três minutos, música com contrabaixo e controle de graves na tecla B. Computador com teclado; esta versão não tem controles por toque.

O catálogo inclui capa, carrossel, busca e guia. A apresentação `assets/cafe-com-patas.js` e `.css` usa capturas e sprites locais em `assets/cafe-com-patas/`. O guia imprimível fica em `guias/cafe-com-patas.html`; o link de compartilhamento fica em `j/cafe-com-patas/`. Equipe: Emilly Lima, Ana Júlia Rodrigues e Prof. Heberson Miliano, 2º ano técnico de Programação de Jogos Digitais, para o Mundo SENAI.

Fonte do jogo: https://github.com/Hebersonmiliano/cafe-com-patas . Para atualizar, exporte Web sem threads, substitua os arquivos em `jogos/cafe-com-patas/`, preserve os links para Portal Pixel/guia, aumente `versao` no catálogo e a chave de cache de `jogos.js` nas duas páginas. O motor Web é o mesmo já distribuído por outros jogos do portal. Testes: `node --test tests/apresentacao.test.cjs`.

### SETOR 404

Versão 3.0.0: cinco fases, ferramentas conquistadas nas bancadas com E, secundária no L, troca no Q e pulso no R. A chave no J é gratuita. A Fundição acrescenta barreiras e blindagens para a marreta; o Controle Central encerra a campanha. Créditos de Thamyris Lopes e Maria Luiza, com orientação do Prof. Heberson, para a Semana da Indústria no SENAI: aparecem após a Fase 5 e no botão de apresentação do jogo. `weapons.js` concentra os recursos e efeitos; os movimentos das pernas são preservados. O card e as instruções públicas refletem os cinco estágios. Esta versão continua sem salvamento permanente.

Atualização 2.0.0: campanha com três fases, seleção direta pelos botões FASES no jogo e continuação após cada vitória. `campaign.js` mantém as regras da Fase 1 e acrescenta esteiras, prensas, soldadores, portas de circuito, plataformas móveis, Braço MX-02 e Sentinela 404. Os arquivos de articulação da Maya não foram alterados. As imagens de Montagem e Núcleo são capturas do renderizador das novas fases. Recarregar reinicia a sessão; não há salvamento permanente. O jogo estático continua sem dependências ou build.

O card de apresentação aparece na vitrine e na página do SETOR 404. Usa `assets/setor404.js`, `assets/setor404.css`, o campo `cardSetor404` no catálogo e imagens em `assets/setor-404/`: retrato articulado de Maya e três capturas do renderizador do jogo. Informa missão, setores, robôs, reparos, checkpoints e requisitos de teclado sem apresentar avaliações fictícias. O botão da página reutiliza o jogador existente e recolhe a apresentação ao iniciar. Na vitrine, o card acompanha os filtros e a busca. Não modifica o destaque principal nem as regras do jogo.

`SETOR 404` está disponível em `jogo.html?id=setor-404`, com a Fase 1 em `jogos/setor-404/` e capa em `assets/setor-404/capa.png`. É um jogo HTML5 para computador com teclado, sem instalação, compilação ou controles de toque. Os recursos são carregados por caminhos relativos para funcionar no subdiretório do GitHub Pages. Música e efeitos começam apenas após clicar em **INICIAR FASE 1**.

O repositório principal do jogo permanece privado. Esta pasta é a cópia de distribuição pública necessária para jogar no portal: ela não contém credenciais nem metadados Git. O jogo conserva a movimentação, a esquiva e a Fase 1 da versão aprovada. Para atualizar, substitua somente os arquivos dessa pasta, aumente `versao` no catálogo e atualize a chave de cache de `jogos.js` nas duas páginas do portal.

Verificação: `node --test tests/apresentacao.test.cjs`. Os testes incluem catálogo, busca, filtros, início do jogador, recursos locais e integridade da cópia distribuída.

Cloudflare Pages ou Netlify: crie um projeto, aponte para esta pasta (ou para um repositório GitHub)
e não configure comando de build. O domínio próprio (.com.br) pode ser ligado depois.

## Apresentação de jogos de investigação

O campo opcional `apresentacao` de um jogo em `jogos.js` ativa um destaque com elenco, cartão com retratos e uma página com personagens, ambientes e recursos. Jogos sem esse campo seguem a apresentação original.

A apresentação de A Última Transmissão usa os retratos e cenários já presentes no jogo. Os textos não revelam os códigos, as respostas dos enigmas ou a solução do caso. Os números de ambientes, pistas e enigmas correspondem ao capítulo 2.0.0.

- `selo`, `chamada`, `resumo` e `convite`: chamada e contexto do mistério.
- `card`: texto curto exibido no cartão do catálogo.
- `recursos`: números e rótulos dos recursos jogáveis.
- `personagens`: nome, papel, imagem e uma frase sem revelar a solução.
- `galeria`: imagens, títulos e textos dos ambientes.
- `beneficios`: informações práticas sobre a experiência.

Os estilos específicos ficam em `assets/investigacao.css`. A página só cria o iframe depois do clique em jogar; os retratos e a galeria usam carregamento tardio. O botão de início da apresentação abre o mesmo jogador da página, sem criar instâncias extras.

Verificação sem dependências: `node --test tests/apresentacao.test.cjs`. Os cinco testes usam um DOM mínimo e cobrem cartão, destaque, filtros, busca, elenco, galeria, início do iframe, jogos sem apresentação e integridade dos recursos. Eles não substituem a conferência visual em um navegador real.
