# Changelog
## 0.1.1 — M1 refinement (2026-12-06)
- Explicit floating movement mode for belt-scrolling.
- Extracted jump integration into testable helper.
- Fixed logical viewport scaling and initialized camera smoothing.
- Added unit and scene integration tests and a QA runner.
- Headless CI passed: 14/14 checks. Manual verification pending; not an approved release.

## 0.2.0-alpha — M2 combat lab (2026-12-06)
- Branch experimental, cena separada, combo de três golpes e registro de acertos por alvo.
- Vida, dano, interrupção, knockback, três inimigos com aproximação, sinal de ataque e recuperação, pontuação e reinício.
- 14 condições unitárias e 5 de integração de combate adicionadas. CI headless aprovada (33/33); validação manual pendente.

## 0.2.1-alpha — M2.1 (2026-12-06)
- Chute independente com timeline e alcance próprios, sem encadear socos.
- Hitstop local de três ticks, sem modificar Engine.time_scale.
- Coordenador de reservas de ataque: limite de dois inimigos, liberação por impacto, execução, derrota ou saída da cena.
- 11 verificações unitárias e 7 verificações de integração adicionadas. CI headless aprovada (51/51); aceite manual pendente.

## 0.2.2-alpha — M2.2 (2026-12-06)
- Voadora com movimento e gravidade, limite de uma tentativa por salto.
- Volumes lógicos independentes para os ataques do jogador e corpo dos inimigos.
- Feedback procedural de impacto com limite de recursos.
- 13 condições unitárias e 4 de integração adicionadas; CI aprovada (68/68). Aceite manual pendente.

## 0.2.3-alpha — M2.3 (2026-12-06)
- Agarramento de alvo elegível e arremesso com deslocamento, arco e dano na aterrissagem.
- Liberação de reserva de ataque ao agarrar e proteção de transições por interrupção, timeout e saída.
- Direção de ataque inimigo fixa durante a preparação.
- 11 condições unitárias e 13 de integração adicionadas. CI aprovada (92/92); aceite manual pendente.

## 0.2.4-alpha — M2.4 (2026-12-06)
- Síntese procedural original de impactos leves e pesados; quatro vozes reutilizáveis.
- Tremor horizontal amortecido, partículas e áudio com controles independentes de acessibilidade.
- Feedback de dano do jogador e impacto de arremesso sincronizado à aterrissagem.
- Aproximação por posições distintas com fallback nos limites da arena.
- Ataque inimigo usa o volume lógico compartilhado, mantendo alcance anterior.
- 15 condições unitárias e 7 de integração adicionadas; CI aprovada (114/114), aceite manual pendente.

## 0.2.4-alpha — pacote de playtest
- Branch isolada feat/studio-playtest-alpha, cena inicial de combate.
- Presets Web sem threads e Windows x64, instruções de instalação e checklist.
- Workflow de regressão, exportação, verificação de arquivos e checksums; exportação e upload confirmados.

Distribuição confirmada: job playtest 146247768907 concluído com sucesso. Execução 47701953553, commit cd7942f35a2b85743a1ea0b383b8440742ac109b. Artefato Windows NeonStreets-Windows-x64-Playtest ID 16009463450, 34.131.382 bytes; Web NeonStreets-Web-Playtest ID 16008969304, 9.651.154 bytes. Ambos não expirados na consulta, expiram em 05/01/2027. Acesso: https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47701953553 (Artifacts, login GitHub). Regressão e exportação aprovadas; homologação manual, execução visual real e investigação de avisos ObjectDB pendentes. Web ainda não hospedada publicamente. Main preservada.

## 0.2.5-alpha — M2.5
- Especial bilateral com energia, queda, recuperação e proteção temporária.
- Indicador de energia e controles L/Y.
- Limpeza de áudio, remoção imediata do placeholder e supressão de reprodução no backend dummy headless.
- 15 condições unitárias e 12 de integração adicionadas; CI e distribuição a confirmar.

### Distribuição M2.5
Pacote oficial 0.2.5-alpha: execução 47703856297, commit 2a98c6b46d5d4d6b96497c31dc563e9bbf1f4ba2. Regressão, exportação e uploads concluídos com sucesso. Windows: 16010446606 (34.135.566 bytes); Web: 16009989098 (9.655.359 bytes). Ambos disponíveis até 05/01/2027. https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47703856297. Playtest manual e validação gráfica/audível ainda pendentes.

## 0.3.0-alpha — M3.0
- Cenário urbano noturno original, parallax em três camadas e rua ancorada à arena.
- Fachadas iluminadas, reflexos estáticos e HUD gráfico.
- 16 verificações de lógica e integração adicionadas; CI aprovada.

### Distribuição M3.0
Distribuição 0.3.0-alpha confirmada: execução 47707723973, commit c76b427744c389dfa82508e83d601ca240023743; 157/157 verificações aprovadas, exportações e uploads concluídos, sem aviso ObjectDB nos logs consultados. Windows: artefato 16012370415 (34.142.167 bytes); Web: 16012390356 (9.661.954 bytes), ambos disponíveis até 05/01/2027. https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47707723973. Homologação manual, avaliação artística e desempenho gráfico continuam pendentes.

## 0.3.1-alpha — M3.1
- Atlas autorais de herói e brigão; 88 células com poses de movimentação e combate.
- Integração de sprites orientada pelos estados, pivô fixo e filtro nearest.
- Gerador editável, teste de atlas/integração e captura gráfica da arena.
- 20 verificações adicionais aprovadas (177/177).

### Distribuição M3.1
Distribuição 0.3.1-alpha confirmada: execução 47711171980, commit 00a9a5f7f70ed7f1c4bbb91f93db10da3a41519f; regressão, captura em janela virtual, exportação e uploads concluídos com sucesso. Windows: 16012459100 (34.389.078 bytes); Web: 16013651642 (9.908.893 bytes); prévia renderizada e atlas: 16013890893 (543.024 bytes). Disponíveis até 05/01/2027. https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47711171980. Captura gerada, inspeção estética humana e desempenho em hardware real pendentes.

## 0.3.2-alpha — M3.2
- Silhuetas e roupas diferenciadas, revisão de poses de golpe.
- 36 quadros intermediários adicionais (124 células ocupadas nos dois atlas).
- Recorte, margens, HUD do inimigo e mapeamento de fases refinados.
- 9 verificações novas aprovadas; distribuição confirmada.

### Distribuição M3.2
Distribuição 0.3.2-alpha confirmada: execução 47712271356, commit 1a62a09461c60839cb683f0d57d7d0521d8745a7. 186/186 verificações aprovadas (177 anteriores + 9 novas), captura gráfica, exportações e uploads concluídos. Windows: artefato 16014157020 (34.667.590 bytes), Web: 16013559044 (10.187.409 bytes), prévia e atlas PNG: 16014200656 (865.739 bytes), disponíveis até 05/01/2027. https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47712271356. Comparação visual das capturas M3.1 e M3.2: silhuetas e vestuário distinguíveis, porém acabamento geométrico ainda distante da referência pixel art HD. É um avanço técnico, não aprovação artística. Revisão animada, FPS em hardware real e playtest manual pendentes.

## 0.3.3-alpha — M3.3
- Oito poses raster originais com transparência e paleta indexada.
- Seleção de poses integrada à timeline existente, fallback explícito para ações sem sprite raster.
- Captura gráfica inclui atlas raster. 10 novas verificações aprovadas; distribuição confirmada.

### Distribuição M3.3
Distribuição 0.3.3-alpha confirmada: execução 47713126653, commit 31dbf3edca0d1104d1846c052ec67f021ad17b30. 196/196 verificações aprovadas (186 anteriores + 10 novas), captura gráfica 960×540, exportações e uploads concluídos. Windows: 16014221687 (34.679.712 bytes), Web: 16014715277 (10.199.518 bytes), prévia: 16014740515 (891.276 bytes), disponíveis até 05/01/2027. https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47713126653. Captura baixada e inspecionada: herói e três brigões renderizados com o novo atlas; cenário ainda geométrico, ações sem raster mantêm fallback, caminhada de duas poses e golpes compartilhados não satisfazem animação final. Aprovação estética, avaliação animada, playtest manual e FPS em hardware real pendentes. Proveniência: docs/ART_M33.md.

## M3.4 — cenário raster e continuidade de personagens
Versão 0.3.4-alpha. Atlas de 16 poses 384×384, 96×96 por célula, pivô 48×84, 2×, seleção raster para todos os estados; quadros compartilhados e ciclos ainda incompletos. Rua única 1200×270 render 2400×540, sem parallax visível independente; antigos skylines mantidos ocultos. Física, IA, dano, limites e tempo de ataques preservados. Fonte e hashes em docs/ART_M34.md. 11 novas verificações, total 207/207 aprovado; captura e exportações confirmadas. Aceite visual, áudio final e desempenho em hardware real pendentes.

### Distribuição M3.4
Distribuição 0.3.4-alpha confirmada: execução 47714321170, commit b8e196d889e35e7c7431a89134faa862e0db823b. 207/207 verificações aprovadas (196 anteriores + 11 novas), captura gráfica, exportações e uploads concluídos. Windows: 16014463326 (34.890.595 bytes); Web: 16014458156 (10.410.401 bytes); prévia: 16014617337 (1.701.326 bytes). https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47714321170. ZIP Windows baixado, CRC sem erros, manifesto confirma 0.3.4-alpha, SHA256 3b73cf9829c47f661e53d928042b92516f9fc5157d335e801fd5e8703b6ed8fc. Captura real inspecionada: cenário raster detalhado, personagens raster e HUD renderizados. Contraste entre lutadores e reflexos intensos merece revisão. Cenário composto único: parallax independente antigo oculto; 16 poses compartilhadas não equivalem a ciclos completos. Playtest manual, animação contínua, áudio final e desempenho em hardware real pendentes.

## 0.3.5-alpha — M3.5
- Profundidade parcial do skyline por máscara e câmera, cenário com gradação de cor e chão fixo.
- Leitura de lutadores por silhueta, luz localizada e sombra com elevação.
- Variação visual de guarda e caminhada a partir das poses existentes, sem novos desenhos.
- Capturas em dois pontos, 12 verificações novas aprovadas; distribuição confirmada.

### Distribuição M3.5
Distribuição 0.3.5-alpha confirmada: execução 47716177320, commit c4d643e91ec3fc9d657ad3d2c31a51a44356f16c. 219/219 verificações aprovadas (207 anteriores + 12 novas), captura gráfica em duas posições, exportações e uploads concluídos. Windows: 16014699899 (34.892.352 bytes); Web: 16015148268 (10.412.168 bytes); prévia: 16015602328 (1.986.657 bytes); projeto editável: execução 47716177304, artefato 16014764598 (379.708 bytes), mesmo commit. https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47716177320. Capturas geradas; avaliação estética humana em movimento, FPS em hardware real e playtest manual pendentes. Sem novos desenhos ou três planos independentes; a profundidade é parcial. Não há alegação de melhoria de FPS medida.

## 0.3.6-alpha — M3.6
M3.6 — caminhada raster e skyline independente. Atlas PNG RGBA 384×384, 16 novos quadros originais gerados por IA e tratados (8 herói + 8 brigão), células 96×96, pivô (48,84), escala 2×. Passos distintos: contato, transferência de peso, passagem e elevação, com alternância visual dos membros. Fase de caminhada avança pela distância efetiva no plano, normalizada para profundidade (0,6); ciclo proposto de 96 unidades para herói e 72 para brigão. Removido deslocamento vertical artificial da caminhada, preservados pivô e hitboxes. Nenhum rig IK; não comprova biomecânica humana ou ausência de deslizamento. O restante das ações conserva atlas de 16 poses M3.4. Cenário: textura independente de skyline 1200×90 derivada de recorte e repetição do skyline raster anterior e máscara de abertura 1200×270, chão/postes/fachadas fixos; dois planos de composição reais, não três panoramas completos. Arte e áudio finais, avaliação visual em movimento, desempenho e playtest pendentes. 16 verificações adicionais aprovadas; total confirmado 235/235.

### Evidência M3.6
Distribuição confirmada 0.3.6-alpha: 235/235 verificações automatizadas aprovadas (219 + 16), importação, smoke, captura gráfica e exportações Windows/Web aprovadas. Build 7fc95e70b7094cc3f1f7225a68d04d919bb1e4cc, execução https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47928804315. Artefatos Windows 16109545462 (34.975.009 bytes), Web 16107983267 (10.494.828 bytes), prévia 16108942795 (2.389.220 bytes); Godot editável 16108177872, execução 47928804200, 476.966 bytes. ZIPs Windows, editor e prévia baixados, CRC sem erros; BUILD.txt confirma versão/commit/Godot 4.4.1. Capturas de guarda e caminhada inspecionadas; atlas novo visível na arena. Julgamento de fluidez, consistência entre guarda/ataque e caminhada, contato dos pés, profiling e playtest manual pendentes. Dois planos compostos com recorte de skyline repetido, não três camadas originais completas.

## 0.3.7-alpha — M3.7 (2026-12-10)

- Corrida Shift/L3, aceleração progressiva e troca de cadência nas fases de apoio. Parada, reversão e combate sincronizam a pose com o deslocamento efetivo.
- Atlas raster original com 36 poses para corrida, guardas, três socos e chute do herói, e soco do brigão. A textura usa uma passagem de desenho por sprite para as novas poses.
- Plano original de telhados com parallax independente. A máscara limita a amostragem dos fundos e a gradação modera os reflexos na faixa jogável.
- Godot Steam 4.7.2 local executou 273/273 verificações, dois smokes, capturas OpenGL e exportações Windows/Web. A abertura do EXE e do Web em Chrome foi verificada.
- Comparação gráfica curta registrada no GDD e no QA. Avaliação humana de movimento, acabamento, áudio, controle físico e sessão longa pendente.
- GitHub Actions com Godot 4.4.1 confirmou 273/273 verificações, capturas e publicação dos artefatos Windows, Web e prévia. [Execução 48657934900](https://github.com/Hebersonmiliano/portal-jogos/actions/runs/48657934900).
