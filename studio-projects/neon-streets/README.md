# Neon Streets — Portal Pixel Studio

A versão 0.3.7-alpha abre o laboratório de combate M3.7 em F5. Use WASD ou o direcional para mover, Shift ou L3 para correr e J ou X para atacar. Consulte o [guia de playtest](docs/PLAYTEST.md) e o [GDD completo](../../docs/studio/streets-of-rage-remake/GDD.md).

O Godot Steam 4.7.2 local renderizou as novas poses e a composição da rua. O playtest experimental aguarda avaliação humana em movimento.

## Histórico de desenvolvimento

### M1 — protótipo de movimento
Protótipo de movimento original, não remake distribuível. Godot 4.x, Compatibility. Abra project.godot no Project Manager e pressione F5. WASD/setas ou controle para mover; K/espaço/A para salto. Arena procedural provisória, sem combate, IA, arte final ou coop. Não contém ROM ou recursos da SEGA.

## QA
Na pasta deste projeto execute:
```
godot --headless --path . --editor --import --quit
godot --headless --path . --script res://tests/test_movement.gd
godot --headless --path . --script res://tests/test_arena.gd
godot --headless --path . --quit-after 120
```
Ajuste o executável para sua instalação. Teste manual: movimento diagonal, limites de chão, salto sem deslocamento do ponto de apoio, câmera nos extremos, controle. Execução headless confirmada no GitHub Actions: 14/14 verificações aprovadas; testes manuais pendentes. Alvo de validação: Godot 4.4.1 stable. Em Git Bash/Linux, use GODOT_BIN=/caminho/godot bash tools/qa.sh. CI isolada em .github/workflows/portal-pixel-m1-qa.yml, na raiz do repositório; consulte o status no GitHub Actions. Consulte o GDD em docs/studio/streets-of-rage-remake/GDD.md na raiz do repositório.

Evidência: https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47697365307

## Laboratório M2 experimental
Abra scenes/combat_lab.tscn no editor e pressione F6 (F5 continua na arena M1), ou execute godot --path . res://scenes/combat_lab.tscn. J/X: cadeia de três golpes; K/A: salto; R/Start: reiniciar. Três brigões, HUD de vida, pontos, vitória e derrota. Ataques terrestres, alcance e profundidade por coordenadas, não Area2D nesta iteração. Janela de encadeamento a partir do startup até o fim da recuperação. Arte procedural provisória. M1 manual ainda não aprovado; não integrar esta branch como versão final. Testes: bash tools/qa.sh (inclui regressão M1, combate e laboratório).

### M2.1 — refinamento de combate
U no teclado ou B no gamepad: chute independente (18 HP, alcance 84 unidades). Impacto pausa localmente atacante e alvo por três ticks; outros atores continuam ativos. Até dois inimigos podem reservar preparação de ataque. A arte ainda é procedural; nenhuma aprovação gráfica ou de controles físicos foi registrada.

### M2.2 — Voadora, volumes e impacto
Durante o salto, J/X ou U/B inicia uma voadora por salto (22 HP, alcance 76 unidades, avanço 180 u/s), com gravidade contínua fora do hitstop e cancelamento ao aterrissar. Ataques do jogador usam volumes lógicos de ataque e corpo separados dos sprites. Efeito de impacto em raios, máximo 12 simultâneos, duração 0,18 s. A opção de efeitos reduzidos existe no componente, ainda sem menu. Arte e balanceamento provisórios.

### M2.3 — Agarramento e arremesso
E/RB perto de um inimigo à frente: agarrar; E/RB ou J/X durante a retenção: arremessar. Retenção máxima de 1,5 s, com liberação por dano, derrota, expiração ou remoção do alvo. Arremesso com arco de 24 ticks e 28 HP de dano na aterrissagem; recuperação do jogador de 18 ticks. Valores provisórios. O inimigo fixa a direção durante a preparação de ataque. Arte ainda procedural.

### M2.4 — Feedback audiovisual e aproximação
F/LB alterna efeitos visuais normais/reduzidos; M alterna áudio ativo/mudo. As preferências são locais à sessão do laboratório, sem persistência. Impactos leves e fortes usam dois sons PCM originais sintetizados por código, até quatro vozes. Tremor horizontal de até 6 unidades, 150 ms, com proteção nos limites da câmera. Três posições de aproximação alternam lateralidade e profundidade, sem teleporte. Áudio e apresentação ainda provisórios.

## Playtest 0.2.4-alpha — distribuição experimental
Nesta branch F5 abre a cena de combate. Presets Web Playtest e Windows Playtest para Godot 4.4.1. O workflow Portal Pixel Studio Playtest Builds executa QA e exporta pacotes baixáveis no GitHub Actions; os arquivos de build não são commitados na main. Consulte docs/PLAYTEST.md para execução, controles e checklist. Web sem threads, servidor HTTP local; Windows x64 sem assinatura. Ainda não há URL pública do jogo nem homologação manual.

**Downloads confirmados:** Distribuição confirmada: job playtest 146247768907 concluído com sucesso. Execução 47701953553, commit cd7942f35a2b85743a1ea0b383b8440742ac109b. Artefato Windows NeonStreets-Windows-x64-Playtest ID 16009463450, 34.131.382 bytes; Web NeonStreets-Web-Playtest ID 16008969304, 9.651.154 bytes. Ambos não expirados na consulta, expiram em 05/01/2027. Acesso: https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47701953553 (Artifacts, login GitHub). Regressão e exportação aprovadas; homologação manual, execução visual real e investigação de avisos ObjectDB pendentes. Web ainda não hospedada publicamente. Main preservada.

### M2.5 — especial e recuperação
L/Y ativa ataque especial bilateral, 30 HP, custo 50/100 de energia; golpes normais restauram 8 por alvo atingido. Queda 30 ticks, levantar 18 ticks, proteção adicional 24 ticks. Dano pesado recebido pelo jogador (20+) ou inimigo (28+) causa queda se sobreviver. Brigões atuais causam 8 HP, portanto queda do jogador exige adversário pesado futuro ou teste direto. HUD exibe energia. Playtest 0.2.5-alpha, arte provisória. Limpeza explícita de áudio e liberação imediata do placeholder; playback real não é executado em modo headless.

### Distribuição M2.5
Pacote oficial 0.2.5-alpha: execução 47703856297, commit 2a98c6b46d5d4d6b96497c31dc563e9bbf1f4ba2. Regressão, exportação e uploads concluídos com sucesso. Windows: 16010446606 (34.135.566 bytes); Web: 16009989098 (9.655.359 bytes). Ambos disponíveis até 05/01/2027. https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47703856297. Playtest manual e validação gráfica/audível ainda pendentes.

### M3.0 — primeira integração artística
Cenário original determinístico em três planos de skyline com fatores 0.15/0.35/0.65 e rua fixa, fachadas, sinalização abstrata e reflexos de asfalto. HUD em CanvasLayer com vida, energia, pontuação, adversários, opções e resultado. Atualização apenas quando os valores mudam. Personagens e áudio ainda provisórios; nenhuma alegação de sprites HD definitivos. Playtest 0.3.0-alpha exportado e disponível.

### Distribuição M3.0
Distribuição 0.3.0-alpha confirmada: execução 47707723973, commit c76b427744c389dfa82508e83d601ca240023743; 157/157 verificações aprovadas, exportações e uploads concluídos, sem aviso ObjectDB nos logs consultados. Windows: artefato 16012370415 (34.142.167 bytes); Web: 16012390356 (9.661.954 bytes), ambos disponíveis até 05/01/2027. https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47707723973. Homologação manual, avaliação artística e desempenho gráfico continuam pendentes.

### M3.1 — sprites e poses de combate
Dois atlas SVG autorais, rasterizados no import do Godot, com 44 células cada (192×192, 8 colunas, 6 linhas, pivô 96×168), transparência e filtro nearest. Quatro idle, oito walk, três jump, seis ataques com três fases, grab, três throw, duas hit, down, três getup e thrown. Mapeamento por estado real e timeline do combo, sem mover colisões. Gerador editável Node.js em tools/generate_character_atlases.mjs. O brigão compartilha estrutura anatômica e poses, com paleta/vestuário distintos; não é pixel art final desenhada à mão, e não há aprovação visual ainda. Playtest 0.3.1-alpha exportado e disponível.

### Distribuição M3.1
Distribuição 0.3.1-alpha confirmada: execução 47711171980, commit 00a9a5f7f70ed7f1c4bbb91f93db10da3a41519f; regressão, captura em janela virtual, exportação e uploads concluídos com sucesso. Windows: 16012459100 (34.389.078 bytes); Web: 16013651642 (9.908.893 bytes); prévia renderizada e atlas: 16013890893 (543.024 bytes). Disponíveis até 05/01/2027. https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47711171980. Captura gerada, inspeção estética humana e desempenho em hardware real pendentes.

### M3.2 — revisão de silhueta e animação
Atlas de 62 quadros por personagem, 1536×1536, 8×8 células, 2 vazias; pivô 96×168 preservado. Brigão mais largo, postura compacta, braços expostos, colete com rebites e cabelo próprio. Herói com costuras, bolso e acabamento de jaqueta. Segundo soco, finalizador e voadora têm poses diferenciadas. Três transições adicionais por ataque (18 por atlas), selecionadas por ticks de preparação, atividade e recuperação sem alterar colisões. Produção vetorial rasterizada de primeira revisão, não pixel art final desenhada à mão. Validação estética manual pendente.

### Distribuição M3.2
Distribuição 0.3.2-alpha confirmada: execução 47712271356, commit 1a62a09461c60839cb683f0d57d7d0521d8745a7. 186/186 verificações aprovadas (177 anteriores + 9 novas), captura gráfica, exportações e uploads concluídos. Windows: artefato 16014157020 (34.667.590 bytes), Web: 16013559044 (10.187.409 bytes), prévia e atlas PNG: 16014200656 (865.739 bytes), disponíveis até 05/01/2027. https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47712271356. Comparação visual das capturas M3.1 e M3.2: silhuetas e vestuário distinguíveis, porém acabamento geométrico ainda distante da referência pixel art HD. É um avanço técnico, não aprovação artística. Revisão animada, FPS em hardware real e playtest manual pendentes.

### M3.3 — revisão raster de oito poses
Arte original gerada para Neon Streets, recortada, removido fundo, normalizada em atlas PNG 384×192 com 8 células 96×96, 32 cores + transparência, pivô (48,84), desenhada a 2×. Quatro poses de herói e quatro de brigão. Guarda, caminhada de duas poses, golpes normais e reação do inimigo usam raster; especial, salto, agarramento, arremesso, queda e levantamento conservam o atlas anterior quando não há pose equivalente. Arte ainda híbrida e não homologada, sem alterações de combate. Versão 0.3.3-alpha.

### Distribuição M3.3
Distribuição 0.3.3-alpha confirmada: execução 47713126653, commit 31dbf3edca0d1104d1846c052ec67f021ad17b30. 196/196 verificações aprovadas (186 anteriores + 10 novas), captura gráfica 960×540, exportações e uploads concluídos. Windows: 16014221687 (34.679.712 bytes), Web: 16014715277 (10.199.518 bytes), prévia: 16014740515 (891.276 bytes), disponíveis até 05/01/2027. https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47713126653. Captura baixada e inspecionada: herói e três brigões renderizados com o novo atlas; cenário ainda geométrico, ações sem raster mantêm fallback, caminhada de duas poses e golpes compartilhados não satisfazem animação final. Aprovação estética, avaliação animada, playtest manual e FPS em hardware real pendentes. Proveniência: docs/ART_M33.md.

## M3.4 — cenário raster e continuidade de personagens
Versão 0.3.4-alpha. Atlas de 16 poses 384×384, 96×96 por célula, pivô 48×84, 2×, seleção raster para todos os estados; quadros compartilhados e ciclos ainda incompletos. Rua única 1200×270 render 2400×540, sem parallax visível independente; antigos skylines mantidos ocultos. Física, IA, dano, limites e tempo de ataques preservados. Fonte e hashes em docs/ART_M34.md. 11 novas verificações, total 207/207 aprovado; captura e exportações confirmadas. Aceite visual, áudio final e desempenho em hardware real pendentes.

### Distribuição M3.4
Distribuição 0.3.4-alpha confirmada: execução 47714321170, commit b8e196d889e35e7c7431a89134faa862e0db823b. 207/207 verificações aprovadas (196 anteriores + 11 novas), captura gráfica, exportações e uploads concluídos. Windows: 16014463326 (34.890.595 bytes); Web: 16014458156 (10.410.401 bytes); prévia: 16014617337 (1.701.326 bytes). https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47714321170. ZIP Windows baixado, CRC sem erros, manifesto confirma 0.3.4-alpha, SHA256 3b73cf9829c47f661e53d928042b92516f9fc5157d335e801fd5e8703b6ed8fc. Captura real inspecionada: cenário raster detalhado, personagens raster e HUD renderizados. Contraste entre lutadores e reflexos intensos merece revisão. Cenário composto único: parallax independente antigo oculto; 16 poses compartilhadas não equivalem a ciclos completos. Playtest manual, animação contínua, áudio final e desempenho em hardware real pendentes.

### M3.5 — profundidade e legibilidade
0.3.5-alpha: shader de cenário com deslocamento limitado na abertura central do skyline, faixa de combate ancorada, gradação por luminância e solo. Contorno em quatro passagens de atlas e iluminação por posição aproximada das luminárias; sombra com altura e variação discreta de guarda/caminhada por tick, sem mudar colisões. Os 16 quadros raster anteriores foram reutilizados; nenhuma nova sequência desenhada. Opção F/LB alterna efeitos e gradação reduzida. Capturas em duas posições. Teste manual e desempenho pendentes.

### Distribuição M3.5
Distribuição 0.3.5-alpha confirmada: execução 47716177320, commit c4d643e91ec3fc9d657ad3d2c31a51a44356f16c. 219/219 verificações aprovadas (207 anteriores + 12 novas), captura gráfica em duas posições, exportações e uploads concluídos. Windows: 16014699899 (34.892.352 bytes); Web: 16015148268 (10.412.168 bytes); prévia: 16015602328 (1.986.657 bytes); projeto editável: execução 47716177304, artefato 16014764598 (379.708 bytes), mesmo commit. https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47716177320. Capturas geradas; avaliação estética humana em movimento, FPS em hardware real e playtest manual pendentes. Sem novos desenhos ou três planos independentes; a profundidade é parcial. Não há alegação de melhoria de FPS medida.

## 0.3.6-alpha
M3.6 — caminhada raster e skyline independente. Atlas PNG RGBA 384×384, 16 novos quadros originais gerados por IA e tratados (8 herói + 8 brigão), células 96×96, pivô (48,84), escala 2×. Passos distintos: contato, transferência de peso, passagem e elevação, com alternância visual dos membros. Fase de caminhada avança pela distância efetiva no plano, normalizada para profundidade (0,6); ciclo proposto de 96 unidades para herói e 72 para brigão. Removido deslocamento vertical artificial da caminhada, preservados pivô e hitboxes. Nenhum rig IK; não comprova biomecânica humana ou ausência de deslizamento. O restante das ações conserva atlas de 16 poses M3.4. Cenário: textura independente de skyline 1200×90 derivada de recorte e repetição do skyline raster anterior e máscara de abertura 1200×270, chão/postes/fachadas fixos; dois planos de composição reais, não três panoramas completos. Arte e áudio finais, avaliação visual em movimento, desempenho e playtest pendentes. 16 verificações adicionais aprovadas; total confirmado 235/235.

### Evidência M3.6
Distribuição confirmada 0.3.6-alpha: 235/235 verificações automatizadas aprovadas (219 + 16), importação, smoke, captura gráfica e exportações Windows/Web aprovadas. Build 7fc95e70b7094cc3f1f7225a68d04d919bb1e4cc, execução https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47928804315. Artefatos Windows 16109545462 (34.975.009 bytes), Web 16107983267 (10.494.828 bytes), prévia 16108942795 (2.389.220 bytes); Godot editável 16108177872, execução 47928804200, 476.966 bytes. ZIPs Windows, editor e prévia baixados, CRC sem erros; BUILD.txt confirma versão/commit/Godot 4.4.1. Capturas de guarda e caminhada inspecionadas; atlas novo visível na arena. Julgamento de fluidez, consistência entre guarda/ataque e caminhada, contato dos pés, profiling e playtest manual pendentes. Dois planos compostos com recorte de skyline repetido, não três camadas originais completas.
