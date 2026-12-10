# M1 — Quality gate
Date: 2026-12-06. Runtime target: Godot 4.4.1 stable (validation target, not yet a certified version).
- Automated unit checks: eight conditions covering movement, normalization, bounds, jump and grounded state.
- Scene integration: six conditions covering floating motion, horizontal movement, independent depth, boundary and camera targets.
- Smoke: import and start main scene headlessly.
- Manual: keyboard and physical gamepad, diagonal movement, jump/landing, sprite sorting, camera smoothness, different aspect ratios, 30-minute soak and profiling.
- No local Godot binary; outbound DNS lookup failed. Remote headless runtime validation succeeded through GitHub Actions.
- CI workflow or local execution must complete, and manual tests must be recorded before M1 approval. M2 remains gated.
- Run with Git Bash/Linux: GODOT_BIN=/path/to/godot bash tools/qa.sh. On Windows use commands in README.

## Evidência de execução
Evidência CI: execução 47697365307, commit 2b1ce286b2725519e82cd37a142d5874785b29e6, Godot 4.4.1.stable.official.49a5bc7b6 em Ubuntu. Logs confirmam importação, 8 verificações unitárias com 0 falhas, 6 de integração com 0 falhas e smoke test concluído. URL: https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47697365307. Aviso não bloqueante: checkout usa Node 20, migrado pelo runner para Node 24; revisar dependência CI antes da próxima entrega. Testes manuais, gráficos, gamepad físico, exportação Windows e profiling ainda pendentes.

## M2 — laboratório experimental
14 condições unitárias de combo, alcance, profundidade, altura, deduplicação e vida; 5 condições de integração de spawn, golpe real, interrupção, pontuação e remoção de derrotados; smoke test da nova cena. CI em feat/studio-m2-combat-lab. Não confundir testes escritos com aprovados. Manual: ritmo, sensação do golpe, leitura do ataque inimigo, controles físicos, derrota/vitória e reinício. M1 manual ainda pendente. Não autorizar merge até gates satisfeitos.

### Resultado confirmado M2
CI confirmada: execução 47697876253, commit 512fb40edf0a36aaab976eb5d85932160199f98b. Godot headless: 8 verificações de movimento, 6 de integração M1, 14 de combate, 5 de integração M2; 33/33, zero falhas. Importação e smoke tests concluídos. Evidência: https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47697876253. Testes gráficos/manuais, desempenho, controles físicos e exportação Windows continuam pendentes.

## M2.1 — refinamento
11 condições unitárias: capacidade e idempotência de reservas, reutilização, chute, alcance, dano e transições. 7 condições de integração: limite de ataques, liberação por dano/derrota, ocupação por inimigo em espera, impacto, pausa da timeline e retomada sem dano repetido. Regressão esperada: 33 anteriores + 18 novas = 51. Execução confirmada conforme evidência abaixo. Testes manuais continuam obrigatórios; não homologar M1/M2 sem validação gráfica e de controles. Medir sensação de impacto, clareza de preparação e comportamento de grupo no Windows. Hitboxes Area2D, ataque aéreo, agarramentos, áudio e arte definitiva seguem pendentes.

### Evidência M2.1
CI confirmada: execução 47698558980, commit 51ea08f43b870421f495a3735fba22c2dd0108a4. Logs Godot headless: M1 movimento 8, M1 arena 6, M2 combate 14, M2 integração 5, refinamento 11, impacto 7; total 51 condições aprovadas, 0 falhas. Importação e smoke tests concluídos. https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47698558980. Aprovação restrita à execução headless; testes manuais e desempenho permanecem pendentes.

## M2.2 — volumes, voadora e efeitos
13 condições unitárias (geometria, alcance/altura, timeline, deduplicação, orçamento e expiração dos efeitos) e 4 de integração (avanço/gravidade, dano, sinal de impacto e aterrissagem). Total confirmado: 68 condições, incluindo as 51 anteriores. Validação visual e manual ainda pendente. Testar J/U durante salto, direção e altura, efeito de impacto, transições, controles físicos e desempenho.

### Evidência M2.2
CI confirmada: execução 47699118124, commit 2e6ef3909e82d3f48057003613447373ec82c280. Godot headless: 51 verificações anteriores + 13 unitárias de voadora, volume e efeitos + 4 de integração = 68 aprovadas, 0 falhas. Importação e smoke tests concluídos. Evidência: https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47699118124. Validação gráfica/manual, desempenho e exportação ainda pendentes.

## M2.3 — agarramento e arremesso
11 condições unitárias (geometria, elegibilidade, retenção, expiração, referência fraca) e 13 de integração (seleção, cancelamento de preparação e reserva, suspensão da IA, lançamento, arco, aterrissagem, dano único e liberação por dano/timeout). Regressão confirmada: 92 verificações aprovadas. Manual: testar E/RB e J/X durante retenção, leitura visual, controles, ritmo, limites do mapa e interação de múltiplos inimigos. M1/M2 continuam experimentais; homologação gráfica, física de controle, profiling e exportação Windows pendentes.

### Evidência M2.3
CI confirmada: execução 47699532755, commit ae4f15600a891d9185b63967faa3d7d2c6eb3c53. Godot headless: 68 verificações anteriores + 11 unitárias de agarramento + 13 de integração = 92 aprovadas, 0 falhas. Importação e smoke tests concluídos. Evidência: https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47699532755. Validação gráfica/manual, desempenho e exportação Windows ainda pendentes.

## M2.4 — feedback audiovisual e formação
15 condições unitárias (formato/duração de PCM, diferenciação de sons, tremor limitado e expiração, modo reduzido, formação e fallback, normalização) e 7 de integração (pool de vozes, slots distintos, sinal de impacto, limpeza e redução, roteamento de áudio e mute). Regressão confirmada: 114 verificações aprovadas. Testes headless não comprovam qualidade audível, aparência, sensação de câmera, desempenho gráfico ou controles físicos. Teste manual com áudio ativo, alternância F/LB e M, impactos simultâneos, esquiva e combate junto às bordas. Sem aprovação de arte final ou release.

### Evidência M2.4
CI confirmada: execução 47700834310, commit b8c12e02736d54a4cdcadd606f659632690b52d1. Godot headless: 92 verificações anteriores + 15 unitárias de feedback e formação + 7 de integração = 114 aprovadas, 0 falhas. Job concluído com sucesso; importação e smoke tests incluídos. Evidência: https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47700834310. Qualidade audível, aparência, sensação de câmera, controles físicos, desempenho e exportação Windows ainda pendentes.

## Gate de distribuição experimental
Regressão de 114 verificações, importação e smoke headless, exportações Web/Windows 4.4.1, existência de HTML/JS/WASM/PCK e EXE/PCK, assinaturas WASM/PE, manifesto e checksums. A execução é confirmada apenas após consulta do workflow e dos artefatos. Teste de navegador/Windows real, qualidade audiovisual, gamepad e desempenho continuam pendentes. Consulte docs/PLAYTEST.md.

### Ocorrência de exportação P0.1
Primeira execução 47701788419: regressão headless aprovada (114/114), exportação Web rejeitada pela configuração do Godot; sem artefatos. Código oficial 4.4.1 de EditorExportPlatformWeb::has_valid_project_configuration condiciona compressão móvel à importação ETC2/ASTC (https://github.com/godotengine/godot/blob/4.4.1-stable/platform/web/export/export_plugin.cpp). Correção: preset desktop Web desativa vram_texture_compression/for_mobile; commit cd7942f35a2b85743a1ea0b383b8440742ac109b. Nova execução a confirmar. Logs também revelaram avisos ObjectDB instances leaked at exit em testes de integração; investigar ciclo de vida e teardown antes da homologação. Não classificar a suíte como livre de avisos. https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47701788419

### Resultado da correção P0.1
Segunda execução 47701953553, commit cd7942f35a2b85743a1ea0b383b8440742ac109b: etapas de instalação, regressão (114 condições), exportação Web e Windows e verificação estrutural concluídas com sucesso. Upload dos artefatos ainda em andamento na consulta. https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47701953553. Testes de execução manual Windows/navegador e investigação dos avisos ObjectDB permanecem pendentes.

### Artefatos confirmados
Distribuição confirmada: job playtest 146247768907 concluído com sucesso. Execução 47701953553, commit cd7942f35a2b85743a1ea0b383b8440742ac109b. Artefato Windows NeonStreets-Windows-x64-Playtest ID 16009463450, 34.131.382 bytes; Web NeonStreets-Web-Playtest ID 16008969304, 9.651.154 bytes. Ambos não expirados na consulta, expiram em 05/01/2027. Acesso: https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47701953553 (Artifacts, login GitHub). Regressão e exportação aprovadas; homologação manual, execução visual real e investigação de avisos ObjectDB pendentes. Web ainda não hospedada publicamente. Main preservada.

## M2.5 — especial e recuperação
15 condições unitárias e 12 de integração; regressão esperada 141. Investigar avisos ObjectDB: liberar placeholder imediatamente e limpar streams/vozes na saída; não tocar áudio no backend headless (roteamento ainda testado). Verificar logs de nova execução antes de declarar ausência de vazamentos. Homologação gráfica, sonora e manual pendente.

### Evidência M2.5
CI M2.5 confirmada: execução 47703780203, commit 903ed1e55f21baa75d2d904ad02120d361b46fa7, job 146253520154 concluído com sucesso. 114 verificações anteriores + 15 unitárias + 12 integração = 141/141, zero falhas. Nenhum aviso ObjectDB encontrado nos logs desta execução; ajustes de teardown e backend dummy eliminam o sintoma observado, sem comprovar ausência de vazamentos em execução gráfica. Exportações e uploads passaram; manifesto desta execução ainda trazia 0.2.4-alpha, portanto não é o pacote oficial 0.2.5-alpha. O workflow corrigido no commit 2a98c6b46d5d4d6b96497c31dc563e9bbf1f4ba2 gera a versão com manifesto correto, execução 47703856297. https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47703780203

### Distribuição M2.5
Pacote oficial 0.2.5-alpha: execução 47703856297, commit 2a98c6b46d5d4d6b96497c31dc563e9bbf1f4ba2. Regressão, exportação e uploads concluídos com sucesso. Windows: 16010446606 (34.135.566 bytes); Web: 16009989098 (9.655.359 bytes). Ambos disponíveis até 05/01/2027. https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47703856297. Playtest manual e validação gráfica/audível ainda pendentes.

## M3.0 — cenário e HUD
16 verificações novas: fatores, limites e posição de parallax, relação de profundidade, rua fixa, proporções das barras, atualização real de HP, energia, pontuação, vitória e modo reduzido. Regressão confirmada de 157. Testes headless não validam aparência, FPS, qualidade artística ou captura de tela; aprovação manual pendente. Nenhuma alteração em física e geometria de combate.

### Evidência M3.0
CI M3.0 confirmada: execução 47707652964, commit d6f49d00d286859f04e675f9b205890c2be4920d. 157/157 verificações aprovadas (141 anteriores + 16 novas), importação, smoke, exportações e uploads passaram. Nenhum aviso ObjectDB encontrado nos logs consultados. Esta execução ainda usa o manifesto 0.2.5-alpha; distribuição 0.3.0-alpha usa o workflow atualizado no commit c76b427744c389dfa82508e83d601ca240023743, execução 47707723973. https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47707652964. Não comprova aprovação visual, FPS ou experiência manual.

### Distribuição M3.0
Distribuição 0.3.0-alpha confirmada: execução 47707723973, commit c76b427744c389dfa82508e83d601ca240023743; 157/157 verificações aprovadas, exportações e uploads concluídos, sem aviso ObjectDB nos logs consultados. Windows: artefato 16012370415 (34.142.167 bytes); Web: 16012390356 (9.661.954 bytes), ambos disponíveis até 05/01/2027. https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47707723973. Homologação manual, avaliação artística e desempenho gráfico continuam pendentes.

## M3.1 — sprites e captura gráfica
20 verificações novas: dimensões, pivô, regiões, transparência, conteúdo de 88 células, distinção entre atlas/quadros, temporização, fases de ataque e estados no laboratório. Regressão confirmada 177/177. Captura em janela virtual Xvfb, OpenGL Compatibility por software; exportação de gameplay.png e dos atlas PNG. Validação estrutural não equivale a aprovação estética, fluidez ou desempenho em hardware real. Conferir recorte/contorno e pés em movimento, legibilidade de ataques e identidade do inimigo; aprovação manual pendente.

### Evidência M3.1
Regressão M3.1 confirmada: execução 47711041305, commit c4d4a5a73412d1311ce5df0dfc4b20a8ac0e6ad3; 157 anteriores + 20 novas = 177/177, sem falhas, importação, smoke, exportação e upload aprovados. Essa execução intermediária ainda usava manifesto 0.3.0-alpha. Workflow revisado 00a9a5f7f70ed7f1c4bbb91f93db10da3a41519f deriva a versão de project.godot, inclui assets no gatilho, cancela execuções obsoletas e tenta captura gráfica; execução 47711171980. Evidência: https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47711041305. Aprovação estética e playtest manual pendentes.

### Distribuição M3.1
Distribuição 0.3.1-alpha confirmada: execução 47711171980, commit 00a9a5f7f70ed7f1c4bbb91f93db10da3a41519f; regressão, captura em janela virtual, exportação e uploads concluídos com sucesso. Windows: 16012459100 (34.389.078 bytes); Web: 16013651642 (9.908.893 bytes); prévia renderizada e atlas: 16013890893 (543.024 bytes). Disponíveis até 05/01/2027. https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47711171980. Captura gerada, inspeção estética humana e desempenho em hardware real pendentes.

## M3.2 — qualidade de sprites
9 novas verificações: divergência de máscaras alfa >8% entre silhuetas idle, margens transparentes, diferenciação dos 36 novos quadros, socos e chutes distintos, transições nas fases e índice final. Regressão confirmada 186/186 condições; captura gráfica automatizada. Testes não substituem inspeção de anatomia, fluidez e acabamento visual. Sem alteração em dano/alcance/IA.

### Distribuição M3.2
Distribuição 0.3.2-alpha confirmada: execução 47712271356, commit 1a62a09461c60839cb683f0d57d7d0521d8745a7. 186/186 verificações aprovadas (177 anteriores + 9 novas), captura gráfica, exportações e uploads concluídos. Windows: artefato 16014157020 (34.667.590 bytes), Web: 16013559044 (10.187.409 bytes), prévia e atlas PNG: 16014200656 (865.739 bytes), disponíveis até 05/01/2027. https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47712271356. Comparação visual das capturas M3.1 e M3.2: silhuetas e vestuário distinguíveis, porém acabamento geométrico ainda distante da referência pixel art HD. É um avanço técnico, não aprovação artística. Revisão animada, FPS em hardware real e playtest manual pendentes.

## M3.3 — revisão raster inicial
10 novas verificações: dimensão, transparência, conteúdo, margens, alinhamento inferior, mapeamento de guarda, caminhada, golpes, reação e fallback. Regressão confirmada 196/196. Revisão estética e animação contínua ainda pendentes; a captura não substitui playtest manual. O PNG de produção tem SHA256 b79deb35f8f9b3d334006a8862e1740da29f784c972d306dcaa5336fad0691b5.

### Distribuição M3.3
Distribuição 0.3.3-alpha confirmada: execução 47713126653, commit 31dbf3edca0d1104d1846c052ec67f021ad17b30. 196/196 verificações aprovadas (186 anteriores + 10 novas), captura gráfica 960×540, exportações e uploads concluídos. Windows: 16014221687 (34.679.712 bytes), Web: 16014715277 (10.199.518 bytes), prévia: 16014740515 (891.276 bytes), disponíveis até 05/01/2027. https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47713126653. Captura baixada e inspecionada: herói e três brigões renderizados com o novo atlas; cenário ainda geométrico, ações sem raster mantêm fallback, caminhada de duas poses e golpes compartilhados não satisfazem animação final. Aprovação estética, avaliação animada, playtest manual e FPS em hardware real pendentes. Proveniência: docs/ART_M33.md.

## M3.4 — cenário raster e continuidade de personagens
Versão 0.3.4-alpha. Atlas de 16 poses 384×384, 96×96 por célula, pivô 48×84, 2×, seleção raster para todos os estados; quadros compartilhados e ciclos ainda incompletos. Rua única 1200×270 render 2400×540, sem parallax visível independente; antigos skylines mantidos ocultos. Física, IA, dano, limites e tempo de ataques preservados. Fonte e hashes em docs/ART_M34.md. 11 novas verificações, total 207/207 aprovado; captura e exportações confirmadas. Aceite visual, áudio final e desempenho em hardware real pendentes.

### Distribuição M3.4
Distribuição 0.3.4-alpha confirmada: execução 47714321170, commit b8e196d889e35e7c7431a89134faa862e0db823b. 207/207 verificações aprovadas (196 anteriores + 11 novas), captura gráfica, exportações e uploads concluídos. Windows: 16014463326 (34.890.595 bytes); Web: 16014458156 (10.410.401 bytes); prévia: 16014617337 (1.701.326 bytes). https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47714321170. ZIP Windows baixado, CRC sem erros, manifesto confirma 0.3.4-alpha, SHA256 3b73cf9829c47f661e53d928042b92516f9fc5157d335e801fd5e8703b6ed8fc. Captura real inspecionada: cenário raster detalhado, personagens raster e HUD renderizados. Contraste entre lutadores e reflexos intensos merece revisão. Cenário composto único: parallax independente antigo oculto; 16 poses compartilhadas não equivalem a ciclos completos. Playtest manual, animação contínua, áudio final e desempenho em hardware real pendentes.

## M3.5 — qualidade de composição
12 novas verificações: limites do deslocamento de skyline, identidade da origem, luz por posição, pose/escala de guarda, caminhada e estabilidade em combate, shader ativo, opção reduzida e ancoragem da faixa jogável. Regressão confirmada 219/219. Captura gráfica em dois pontos; não mede FPS nem homologa animação ou arte final. A composição permanece baseada em uma única textura raster com abertura mascarada; não há três planos artísticos completos.

### Distribuição M3.5
Distribuição 0.3.5-alpha confirmada: execução 47716177320, commit c4d643e91ec3fc9d657ad3d2c31a51a44356f16c. 219/219 verificações aprovadas (207 anteriores + 12 novas), captura gráfica em duas posições, exportações e uploads concluídos. Windows: 16014699899 (34.892.352 bytes); Web: 16015148268 (10.412.168 bytes); prévia: 16015602328 (1.986.657 bytes); projeto editável: execução 47716177304, artefato 16014764598 (379.708 bytes), mesmo commit. https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47716177320. Capturas geradas; avaliação estética humana em movimento, FPS em hardware real e playtest manual pendentes. Sem novos desenhos ou três planos independentes; a profundidade é parcial. Não há alegação de melhoria de FPS medida.

## M3.6
M3.6 — caminhada raster e skyline independente. Atlas PNG RGBA 384×384, 16 novos quadros originais gerados por IA e tratados (8 herói + 8 brigão), células 96×96, pivô (48,84), escala 2×. Passos distintos: contato, transferência de peso, passagem e elevação, com alternância visual dos membros. Fase de caminhada avança pela distância efetiva no plano, normalizada para profundidade (0,6); ciclo proposto de 96 unidades para herói e 72 para brigão. Removido deslocamento vertical artificial da caminhada, preservados pivô e hitboxes. Nenhum rig IK; não comprova biomecânica humana ou ausência de deslizamento. O restante das ações conserva atlas de 16 poses M3.4. Cenário: textura independente de skyline 1200×90 derivada de recorte e repetição do skyline raster anterior e máscara de abertura 1200×270, chão/postes/fachadas fixos; dois planos de composição reais, não três panoramas completos. Arte e áudio finais, avaliação visual em movimento, desempenho e playtest pendentes. 16 verificações adicionais aprovadas; total confirmado 235/235.
Confirmadas 16 novas condições de atlas, transparência, unicidade, pivô, distância, mapeamento e integração de textura.

### Evidência M3.6
Distribuição confirmada 0.3.6-alpha: 235/235 verificações automatizadas aprovadas (219 + 16), importação, smoke, captura gráfica e exportações Windows/Web aprovadas. Build 7fc95e70b7094cc3f1f7225a68d04d919bb1e4cc, execução https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47928804315. Artefatos Windows 16109545462 (34.975.009 bytes), Web 16107983267 (10.494.828 bytes), prévia 16108942795 (2.389.220 bytes); Godot editável 16108177872, execução 47928804200, 476.966 bytes. ZIPs Windows, editor e prévia baixados, CRC sem erros; BUILD.txt confirma versão/commit/Godot 4.4.1. Capturas de guarda e caminhada inspecionadas; atlas novo visível na arena. Julgamento de fluidez, consistência entre guarda/ataque e caminhada, contato dos pés, profiling e playtest manual pendentes. Dois planos compostos com recorte de skyline repetido, não três camadas originais completas.

## M3.7 — Verificação em Godot local

Em 10/12/2026, Godot 4.7.2.stable.steam.ed1daf0bf local executou importação, dois smokes e 273/273 verificações, com zero falhas. O total reúne 235 condições históricas, 14 de movimento, 14 de atlas e golpe e 10 de cenário. A suíte antiga registrou 233/235 no mesmo motor devido ao teste aéreo executar deslocamento fora do tick físico. Após sincronizar o teste à física, a base isolada voltou a 235/235, com as mesmas regras de combate.

O runner usou uma cópia do binário Steam e dos templates instalados em pasta temporária para isolar preferências. A primeira importação sob sandbox registrou erros do certificado e de gravação de preferências. A execução verificada terminou sem esses erros.

As capturas a 960×540 no OpenGL 3.3 Compatibility estão em builds/preview. tools/capture_m37.gd reproduz a sequência com ações do InputMap. A renderização com câmera fixa mostrou 2.964 pixels alterados dentro da máscara ao mover só os telhados e zero alterações fora dela. As capturas antes e depois da otimização de amostragem tiveram SHA-256 idêntico.

### Microbenchmark gráfico

| Cena | 0.3.6-alpha p50 / p95 | 0.3.7-alpha p50 / p95 |
|---|---:|---:|
| Guarda | 0,740 / 0,911 ms | 0,735 / 1,026 ms |
| Caminhada | 0,761 / 1,129 ms | 0,749 / 1,109 ms |

Mediana dos percentis de três rodadas alternadas por versão, em 960×540, RTX 2060 com driver 610.88 e CPU Ryzen 5 5600. Cada cena teve 180 quadros de aquecimento e 600 amostras, quatro atores renderizados, IA suspensa, câmera fixa em x=1300 e VSync desligado. O monitor Godot registrou 28 chamadas de desenho no p50 e p95 em ambas as versões. O p95 de guarda aumentou no ensaio. A meta de desempenho em jogo exige sessão longa.

Os logs das seis rodadas e o script integram builds/qa/performance.

### Exportações e execução

As exportações Windows x64 e Web usaram os templates Godot 4.7.2 instalados. O EXE abriu em OpenGL 3.3 na RTX 2060, renderizou 120 quadros e terminou normalmente. A versão Web abriu a arena em Chrome 158 headless por HTTP local, com WebGL 2.0, canvas 960×540, carregamento de WASM/PCK e zero exceções observadas. Os manifests locais incluem commit, versão, motor e SHA-256.

O roteiro de aceite em movimento está em [PLAYTEST.md](PLAYTEST.md).

### Evidência de CI

Com Godot 4.4.1 stable, o GitHub Actions confirmou 273/273 condições, captura gráfica, exportações e uploads Windows e Web no commit 3736153839db604d6a8e6b661a481fb1cdc2a94a. Artefatos Windows 16459943397, Web 16461107049 e prévia 16459998325. Os manifests dos builds locais registram a compilação feita com Godot 4.7.2. [Execução de playtest](https://github.com/Hebersonmiliano/portal-jogos/actions/runs/48657934900) · [Pacote editável](https://github.com/Hebersonmiliano/portal-jogos/actions/runs/48657934863).
