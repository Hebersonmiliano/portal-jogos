# Portal Pixel Studio — Game Design Document
**Projeto:** Neon Streets
**Versão do GDD:** 0.5.7-alpha | **Build:** 0.3.7-alpha | **Data:** 10/12/2026 | **Estado:** Playtest M3.7 experimental, aguardando aceite humano
**Direção:** Heberson Miliano | **Estúdio:** Portal Pixel Studio

## 1. Carta de qualidade do estúdio (diretriz permanente)
**PROFISSIONALISMO MÁXIMO E ALTA QUALIDADE NO DESENVOLVIMENTO DE JOGOS.**
Adotar padrão de desenvolvimento de estúdio independente. Cada recurso deverá contribuir para a identidade visual, a qualidade do combate e a imersão do jogador. O objetivo é uma obra memorável, não apenas um jogo funcional. Qualidade acima de quantidade. Nenhum avanço de fase sem critérios de aceite atendidos e evidências registradas. Nenhuma imagem conceitual será declarada asset final sem validação; nenhum desempenho será anunciado sem medição. Aplicar esta diretriz a todos os projetos futuros do Portal Pixel Studio.
- Identidade: consistência de paleta, silhueta, proporções, iluminação, tipografia e áudio.
- Jogabilidade: resposta rápida, previsibilidade, legibilidade, equilíbrio e acessibilidade.
- Imersão: narrativa ambiental, ritmo, feedback audiovisual e coesão.
- Engenharia: código modular, versionado, revisado, testado e documentado.
- Produção: conceito, protótipo, revisão, integração, QA, refinamento, aprovação e versionamento.
- Não sacrificar estabilidade para aumentar escopo. Registrar decisões, riscos e resultados reais.

## 2. Estúdio e visão
Portal Pixel Studio é o nome escolhido para o estúdio independente. Portal Pixel permanece como plataforma de jogos e divulgação: https://hebersonmiliano.github.io/portal-jogos/.
Slogan proposto: Clássicos reinventados. Experiências inesquecíveis.
Missão: combinar a essência dos clássicos com tecnologia moderna e experiências originais. Valores: criatividade, originalidade, excelência, inovação, respeito ao jogador. Disponibilidade de marca ainda não verificada.
Projeto inicial: beat 'em up 2D com profundidade simulada, inspirado em Streets of Rage (1991), com Pixel Art HD neon-noir e cooperação local. Windows offline inicialmente, eventual Steam e Web após validação. Godot 4, GDScript, VS Code e Codex. Meta de 1080p/60 FPS em hardware a definir. Três personagens, oito fases. A fase 01 será a vertical slice; expandir somente após aprovação.

## 3. Direitos, limites e estado real
Streets of Rage, Axel, Adam, Blaze, Antonio e demais nomes são referências da SEGA, não propriedade do estúdio. Distribuição de remake fiel requer autorizações; alternativa comercial é criar nomes, personagens, cenários, narrativa, áudio e identidade próprios. Não incluir ROM, sprites extraídos, músicas protegidas ou marcas sem autorização. O repositório atual é público: registrar somente documentação, sem segredos ou recursos não autorizados. Projeto de produção em repositório dedicado, preferencialmente privado. Nenhuma ROM foi examinada; imagens geradas na conversa são referências conceituais, não atlases finais. Código-fonte e builds de playtest documentados por versão. A M3.7 tem execução headless e gráfica local registrada na seção 34. A homologação humana e a disponibilidade comercial seguem pendentes. Valores abaixo são propostas de design, não medições do original.

## 4. Narrativa, público e ciclo de jogo
Uma cidade dominada por organização criminosa é o palco de uma campanha de resistência. Três arquétipos: equilibrado (referência Axel), pesado (Adam), ágil (Blaze). Ciclo: escolher lutador → explorar → enfrentar ondas → coletar itens → avançar → chefe → resultado. Público: fãs de ação arcade; PT-BR inicialmente. Campanha offline, dificuldade ajustável, vidas, pontuação, continues, finais a especificar. Modo solo e coop local para dois.

## 5. Mapa de campanha
| Fase | Ambiente | Diferencial |
|---|---|---|
| 1 | Ruas da cidade | Tutorial integrado, ondas, chefe com projétil |
| 2 | Bairro degradado | Espaços estreitos e inimigos rápidos |
| 3 | Praia | Parallax marítimo, adversário pesado |
| 4 | Ponte | Perigos ambientais sinalizados |
| 5 | Navio | Convés e dupla de chefes |
| 6 | Fábrica | Esteiras, máquinas e obstáculos |
| 7 | Elevador | Ondas em plataforma móvel |
| 8 | Quartel-general | Reencontros e confronto final |
Fases 2–8 são planejamento, não mapas prontos. Cada fase deverá ganhar ficha de produção com mapa, encounters, chefes, áudio, arte e testes após aprovação da primeira.

## 6. Vertical slice — Fase 01: Ruas da Cidade
Cidade noturna, vitrines quentes, neon magenta/ciano, asfalto molhado, postes, cercas, cabine telefônica, vegetação e prédios. Perspectiva belt-scrolling; faixa de circulação delimitada e coerente com arte. Comprimento inicial: 12.000 unidades de referência em 1080p (6.000 se escala lógica 2×); ajustar após playtest.

| Setor | Intervalo X de referência | Brigões | Ágeis | Armados | Objetivo |
|---|---:|---:|---:|---:|---|
| 1 Entrada | 0–2000 | 3 | 0 | 0 | Aprender movimento e ataque |
| 2 Comércio | 2000–4000 | 3 | 2 | 0 | Priorizar alvos |
| 3 Rua principal | 4000–6000 | 3 | 1 | 2 | Introduzir armas |
| 4 Beco | 6000–8000 | 3 | 3 | 1 | Emboscada legível |
| 5 Confronto | 8000–10000 | 3 | 3 | 2 | Dominar ondas |
| 6 Arena | 10000–12000 | 0 | 0 | 0 | Derrotar chefe |
Total: 29 comuns e um chefe. Máximo inicial de quatro inimigos ativos; balancear. Encounter bloqueia câmera, ativa ondas, espera derrota, libera passagem e indicador de avanço. Spawn fora de visão ou sinalizado, nunca em cima do jogador. Checkpoint por setor no modo assistido; vidas/continues no arcade. Duração proposta 8–12 minutos, a testar. Tempo arcade 99 s por setor, desativável. Resultado, vitória, derrota e reinício previstos para M4.

## 7. Personagens e controles
Equilibrado 100 HP, pesado 120 HP, ágil 85 HP; três vidas iniciais. Movimento em oito direções, normalização diagonal, velocidade proposta 300 unidades/s horizontal e 180 profundidade na escala de referência. Salto com altura simulada independente do Y de chão; sombra e ordenação nos pés.
InputMap por jogador, remapeável: mover, atacar, pular, especial, correr, interagir, pausa. P1 WASD, J ataque, K salto, L especial, Shift corrida, E interação. Gamepad direcional/analógico, X ataque, A salto, Y especial, L3 corrida e RB agarramento no playtest M3.7 (rótulos conforme dispositivo). P2 gamepad independente. Desconexão pausa e permite reconectar. Não duplicar comandos em dois personagens.

## 8. Combate
FSM: idle, walk, run, jump, attack, aerial_attack, grab, throw, special, hitstun, knockdown, getup, defeat, victory. Prioridade derrota > dano > ações permitidas. AttackData define startup/active/recovery, dano, alcance, altura, tolerância de profundidade, knockback, hitstun e cancelamento.
| Ataque | Startup/ativo/recuperação (ticks 60 Hz) | Dano |
|---|---|---:|
| Soco 1 | 5/3/10 | 10 |
| Soco 2 | 6/3/11 | 12 |
| Finalizador | 8/4/16 | 20 |
| Chute | 9/4/16 | 18 |
Valores provisórios. Buffer de entrada 6 ticks; combos só em janelas permitidas. Hitbox e hurtbox independentes da textura, filtros de equipe/altura e identificador de ataque com deduplicação por alvo. Agarramento exige distância e estado elegível; liberar alvo ao concluir ou interromper. Ataque aéreo, traseiro e especial limitado; especial policial original apenas referência, alternativa original a definir. Hitstop 3–6 quadros, tremor e partículas moderados e desativáveis. Invulnerabilidade breve após levantar. Friendly fire desligado por padrão. Armas coletáveis com durabilidade, alimentos com limite de HP, props destrutíveis com loot. Feedback legível e responsivo.

## 9. IA, chefes e pontuação
FSM inimigo: spawn, approach, align, telegraph, attack, recover, hit, knockdown, dead. Coordenador distribui posições e tokens (dois atacantes simultâneos inicialmente), evitando sobreposição. Brigão 40 HP, ágil 60 HP, armado 80 HP. Pontuação proposta 100/200/300. IA não lê entradas futuras; golpes sinalizados e oportunidades claras.
Chefe 01 (referência Antonio): 500 HP; golpe próximo, projétil retornável, agressividade em três patamares (>70%, 35–70%, <35%). Projetil com duração finita, limpar ao concluir encounter. Pontuação proposta 10.000. Bônus por tempo/vida no resultado. Ajustar tudo por playtest; separar lógica de arte.

## 10. Bíblia de arte e animação
Pixel Art HD neon-noir, silhueta legível, contraste quente/frio, reflexos, profundidade, partículas controladas. Paleta proposta: #10204C azul, #E83CE8 magenta, #28B9FF ciano, #FFB341 âmbar, #111522 sombra. Canvas lógico sugerido 960×540 com escala 2× para 1080p, filtro nearest; sprites em células iniciais 192×192 lógicas, altura visível 110–130 px, pivô de chão consistente. Ajustar escala após testes; não forçar deformações. Camadas: céu/cidade 0,15; prédios 0,35; estruturas 0,65; rua/fachadas 1,0; foreground independente. Objetos interativos jamais incorporados ao fundo. Panoramas com continuidade e faixa jogável consistente. Iluminação e reflexos com orçamento de GPU.
| Animação | Quadros planejados |
|---|---:|
| Idle | 6 |
| Walk | 8 |
| Run | 8 |
| Soco 1/2/3 | 4/4/6 |
| Chute | 6 |
| Salto | 6 |
| Voadora | 6 |
| Agarrar | 4 |
| Arremessar | 8 |
| Dano | 4 |
| Cair | 6 |
| Levantar | 6 |
| Especial | 12 |
| Vitória | 8 |
| Total | 102 |
Orçamento, não frames prontos. Pipeline: pose mestre, frames individuais, revisão de anatomia, roupa, iluminação, paleta, pivô; atlas PNG RGBA uniforme, metadados de animação/eventos, teste em movimento e aprovação. Checkerboard desenhado não é transparência. Efeitos separados do corpo. Flip horizontal somente quando assimetria permitir. Nome de asset: hero_balanced_idle_01.png; preservar fontes editáveis. Rejeitar halos, deformações, mudanças de roupa e deslocamento involuntário de pés. Priorizar idle, walk, punch, hit, fall. Referências conceituais existentes: gameplay noturno, painéis, panoramas e ficha do lutador, não anexados nesta revisão.

## 11. Interface, áudio e acessibilidade
Menu, seleção, opções, pausa, HUD P1/P2, barra chefe, resultado e créditos. HUD retrato, HP, vidas, score, tempo opcional, setor. Safe area, contraste, legibilidade, navegação por teclado/gamepad, remapeamento, redução de tremor/flashes, opções de áudio e indicadores não dependentes só de cor. Música eletrônica original com loops contínuos, transições para chefe; SFX distintos para impacto, dano, item, UI. Buses Master/Music/SFX/Ambience, sem clipping. Não reutilizar trilha protegida.

## 12. Arquitetura Godot 4
Compatibility é o renderizador do playtest. A validação local M3.7 usa Godot 4.7.2.stable.steam.ed1daf0bf. O workflow de regressão e exportação usa Godot 4.4.1 stable. Estrutura proposta para o projeto dedicado:
- project.godot, README.md, CHANGELOG.md, .gitignore
- assets/{concept,source,characters,enemies,bosses,stages,props,ui,audio,fx}/
- scenes/{boot,menus,actors,combat,stages,props,ui}/
- scripts/{actors,states,combat,ai,stage,services,ui}/
- resources/{characters,attacks,enemies,encounters,stages}/
- shaders/, tests/, docs/{GDD.md,ART_BIBLE.md,ASSET_REGISTER.md,QA.md,decisions/}

Player/Enemy CharacterBody2D com visual filho, AnimationPlayer/AnimatedSprite2D, Area2D hit/hurt, colisão de chão. Stage Node2D com camadas parallax, Y-sort, StageDirector, EncounterDirector, SpawnPoints, Camera2D e CanvasLayer HUD. Resources tipados CharacterData, AttackData, EnemyData, EncounterData, StageData. Signals health_changed, defeated, encounter_cleared, score_changed. Serviços mínimos GameSession, AudioService, SaveService; evitar globais desnecessários. Física fixa 60 Hz, timers de gameplay em ticks, pausa consistente. Câmera coop segue centro dos dois, bloqueio de arena, limites suaves, sem jogador fora de tela. Save local versionado user://, escrita temporária e substituição segura, recuperação de erros; não salvar no meio de golpes. Exportar Windows e testar sem editor.

## 13. QA e critérios de aceite
- Vertical slice: atravessar seis setores, vencer chefe, mostrar resultado e reiniciar; solo/coop, sem crash, softlock, inimigo inacessível ou dano duplicado.
- Meta 60 FPS/16,67 ms por quadro na máquina de referência ainda a definir. Registrar profiler, média, 1% low, picos, memória, hardware e teste de 30 min. Não declarar resultado antecipadamente.
- Testar profundidade, altura, cancelamento, combo, agarramento, dano simultâneo, morte, pausa, desconexão, troca de foco, 720p/1080p/4K e efeitos reduzidos.
- Automatizar testes de dano, estados, pontuação, encounters e save; smoke test headless, importação e exportação Windows. Registrar logs e evidências.
- Playtest com pelo menos cinco participantes; observar clareza, responsividade, ritmo e satisfação. Meta proposta 4/5 concluem dificuldade normal sem ajuda; revisar feedback.
- P0 crash/perda de progresso; P1 bloqueio funcional; P2 defeito importante; P3 cosmético. Não liberar com P0/P1 abertos; P2 exige aceite explícito.
- Revisão artística: consistência com referência, silhueta, contraste, legibilidade, estabilidade de animações e perspectiva. Revisão sonora: volume, loops, mixagem, feedback. Avaliar diversão e impacto além da estética.

## 14. Processo de estúdio e GitHub
GDD é fonte oficial viva. Atualizar especificações antes de alterar comportamento relevante. Issues com contexto, critérios de aceite e evidência. Branch por tarefa, commits pequenos convencionais (feat, fix, docs, art, test, perf), PR com revisão e checklist. Não sobrescrever recursos aprovados sem registrar decisão. Ignorar .godot/, builds temporários e segredos; Git LFS para binários grandes quando configurado. Inventário por asset: ID, caminho, autor/origem, licença, data, estado, versão, restrições, teste e aprovação. Estados: conceito → em produção → revisão → integrado → validado. ADR registra contexto, decisão, alternativas e consequências. QA e changelog por versão.
Definition of Done: critérios funcionais, integração, revisão artística, teste, desempenho adequado, acessibilidade aplicável, licença registrada, documentação atualizada e commit rastreável. Codex deve ler GDD antes de implementar, preservar código existente, produzir mudanças verificáveis e relatar falhas. Não criar imagens conceituais repetidas no lugar de assets utilizáveis ou de código. Não declarar sucesso sem validação.

## 15. Roadmap e backlog
| Marco | Entrega | Estado |
|---|---|---|
| M0 | GDD, identidade, arte conceitual | Documentado |
| M1 | Projeto Godot, arena cinza, movimento, câmera | CI aprovada (14/14); testes manuais pendentes |
| M2 | Combate base, hitboxes, inimigos, HUD | M2.5 experimental; CI aprovada (141/141), aceite manual pendente |
| M3 | Assets finais do setor 1, animações, áudio | M3.7 experimental com corrida, guarda, golpes e três planos visíveis. Arte final e aprovação humana pendentes |
| M4 | Seis setores, ondas, itens, chefe | Pendente |
| M5 | Coop, acessibilidade, polimento, QA | Pendente |
| M6 | Vertical slice exportada e aprovada | Pendente |
| M7 | Fases 2–8 e elenco completo | Bloqueado por M6 |
| M8 | Beta, otimização, distribuição | Pendente |
A próxima decisão depende da avaliação humana da M3.7, com registro de controle, articulação, apoios, fluidez e contraste. A homologação M3 também exige acabamento de arte e áudio. M1/M2 permanecem com aceite manual pendente; os laboratórios isolados não equivalem a homologação. Separar escopo essencial (combate, movimentação, câmera, encounters, chefe, HUD, áudio) de extras (efeitos avançados, expansão de combos, web, Steam).

## 16. Riscos e decisões abertas
Direitos da SEGA e nome comercial; disponibilidade da marca Portal Pixel Studio; consistência de arte gerada; custo de animações; desempenho de iluminação; coop local e colisões; hardware alvo; versão exata do Godot; licença de cada recurso; balanceamento e dificuldade; repositório dedicado. Mitigar com assets originais/licenciados, revisão por lote, vertical slice, testes e escopo controlado. Não há aprovação formal de orçamento ou prazo; cronograma por marcos, sem promessas não verificadas.

## 17. Histórico
- 0.1.0: planejamento inicial, oito fases, primeira fase e direção visual (documento anterior).
- 0.2.0: identidade Portal Pixel Studio, carta permanente de excelência, especificação consolidada da vertical slice, arte, combate, arquitetura, QA, roadmap e governança. Documento público em branch separada; site publicado não deve ser alterado por esta revisão.

- 0.3.0: código inicial M1 e registro de validação estática.

## 18. Registro técnico M1 — 06/12/2026
Projeto em studio-projects/neon-streets/, branch feat/studio-m1-arena. Identificador Neon Streets provisório, não marca aprovada. Arena procedural de 2400 unidades, viewport 960×540, renderizador Compatibility, personagem placeholder original, movimento normalizado em oito direções (150×90 unidades/s), limites de circulação, salto com altura independente, sombra, ordenação Y, câmera lateral suavizada e limitada, teclado/gamepad e HUD de instruções. Código modular em três scripts. Nenhum recurso SEGA incluído. Site e main não alterados.
QA executado: leitura dos nove arquivos gravados e resolução das seis referências res:// (6/6). Cinco condições de teste de movimento foram escritas em GDScript, mas não executadas. Godot não disponível neste ambiente; importação, compilação, controles, salto, câmera, profiling e exportação pendentes. Não declarar 60 FPS medidos. Arte procedural é provisória. Gate M1: executar testes headless e manuais no Godot, corrigir problemas e registrar evidências antes de M2. Combate, inimigos, áudio, coop e fase completa ainda pendentes. Próxima etapa: validação do M1.

## 19. Revisão M1.1 — qualidade e automação (06/12/2026)
Implementação: CharacterBody2D em modo flutuante, física de salto extraída para Motion.step_jump, viewport lógico 960×540 com proporção preservada e filtro nearest, referência persistente de câmera e reset inicial de suavização. Nenhuma arte final incorporada. Godot 4.4.1 stable escolhido como alvo reproduzível de validação (não versão homologada). 
QA: oito condições unitárias e seis de integração escritas, além de importação e smoke test headless, runner tools/qa.sh com falha por código de saída/erros registrados. Workflow .github/workflows/portal-pixel-m1-qa.yml criado na branch de desenvolvimento, com permissão somente de leitura e escopo restrito. Verificação estática confirmada por releitura de 13 arquivos, nove referências res:// resolvidas. O ambiente não possui Godot, e tentativa de baixar o executável falhou por DNS; nenhuma execução do motor confirmada. Primeira consulta não retornou execução; consulta posterior confirmou aprovação, conforme evidência abaixo. Teste manual de controle, câmera, salto, proporções, profiling e estabilidade pendente. M2 continua bloqueado até M1 aprovado. Nenhuma alteração na main ou portal publicado.
Documentos: README, CHANGELOG e docs/QA.md dentro do projeto. Próximo gate: executar teste manual e registrar resultados; CI headless aprovada. Não avançar para combate antes da aprovação.
- 0.3.1: revisão técnica M1, testes ampliados e configuração CI.

### Evidência confirmada de CI — M1.1
Evidência CI: execução 47697365307, commit 2b1ce286b2725519e82cd37a142d5874785b29e6, Godot 4.4.1.stable.official.49a5bc7b6 em Ubuntu. Logs confirmam importação, 8 verificações unitárias com 0 falhas, 6 de integração com 0 falhas e smoke test concluído. URL: https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47697365307. Aviso não bloqueante: checkout usa Node 20, migrado pelo runner para Node 24; revisar dependência CI antes da próxima entrega. Testes manuais, gráficos, gamepad físico, exportação Windows e profiling ainda pendentes.
M1 permanece condicionado ao aceite manual. M2 não iniciado.

## 20. M2.0 — Laboratório de combate experimental
Decisão: desenvolver M2 em branch feat/studio-m2-combat-lab, derivada da M1, sem integrar na main nem substituir a cena principal. Mantém o gate de aprovação manual M1; o laboratório permite testar hipóteses sem alterar a base aprovada em CI. Cena scenes/combat_lab.tscn, F6 no editor.
Implementado: combo de três golpes com startup/ativo/recuperação em ticks conforme tabela GDD (10/12/20 HP); alcance 54/60/72 unidades lógicas, tolerância de profundidade 18 e altura 24, ataque frontal e registro de alvo por golpe; vida limitada, dano idempotente após derrota, interrupção e deslocamento de impacto. Janela de encadeamento simplificada após startup até final da recuperação (buffer exato de seis ticks continua pendente). Três inimigos de 40 HP, aproximação, preparação visual de 22 ticks, golpe de 8 HP, recuperação de 40 ticks, dano e remoção. HUD de HP, pontuação (100 por inimigo), contador, vitória/derrota e reinício. Teclas J/R e botões X/Start, além dos controles M1. Arte procedural e efeitos de impacto simples; não são sprites finais. Detecção por coordenadas nesta versão, não hitbox/hurtbox Area2D; sem ataque aéreo, chute, agarramento, hitstop, coordenação multi-inimigo ou chefe. Sem direitos SEGA incorporados.
QA: 14 novas condições unitárias, 5 de integração, regressão M1 e smoke da cena. Workflow restrito à branch. Execução confirmada conforme evidência abaixo; testes manuais e desempenho gráfico pendentes. Não promover a M3 antes de validar M1 e concluir M2. Próxima entrega: validar CI, ajustar sensação de combate e implementar hitboxes, chutes e controle de múltiplos inimigos. Versão GDD 0.4.0-alpha; não é lançamento comercial.

### Evidência de execução M2.0
CI confirmada: execução 47697876253, commit 512fb40edf0a36aaab976eb5d85932160199f98b. Godot headless: 8 verificações de movimento, 6 de integração M1, 14 de combate, 5 de integração M2; 33/33, zero falhas. Importação e smoke tests concluídos. Evidência: https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47697876253. Testes gráficos/manuais, desempenho, controles físicos e exportação Windows continuam pendentes.

## 21. M2.1 — impacto e coordenação (06/12/2026)
Implementado na branch feat/studio-m2-combat-lab, mantendo a cena M1 como entrada padrão. Chute independente U/B, índice 3, 9/4/16 ticks, 18 HP, alcance frontal de 84 unidades lógicas, mesmas tolerâncias de altura/profundidade; não encadeia socos nem interrompe ataque ativo. Hitstop local de 3 ticks (50 ms a 60 Hz): atacante pausa timeline, alvo pausa IA, outros atores continuam. Durante hitstop do atacante, solicitação de soco pode ser armazenada segundo a janela existente. Sem Engine.time_scale global. Coordenador de reservas compartilhado limita a preparação simultânea a dois inimigos; libera slot após golpe, dano, derrota, saída da cena e derrota do jogador. Ainda não há distribuição espacial de posições, prioridade de fila ou sistema de dificuldade. Detecção por coordenadas permanece; Area2D, chute aéreo, agarramentos, arremessos, áudio e partículas finais pendentes. A representação do chute é procedural e não um sprite aprovado.
QA: 11 condições unitárias e 7 de integração novas, somadas às 33 anteriores. CI do commit 51ea08f43b870421f495a3735fba22c2dd0108a4 aprovada, conforme evidência abaixo. Aceite manual M1 e M2, desempenho gráfico e exportação Windows continuam pendentes. Valores são provisórios para playtest, não medidas do original. Site e main preservados; nenhum recurso SEGA incorporado. Não avançar a M3 antes de completar o combate e os gates.

### Evidência de execução M2.1
CI confirmada: execução 47698558980, commit 51ea08f43b870421f495a3735fba22c2dd0108a4. Logs Godot headless: M1 movimento 8, M1 arena 6, M2 combate 14, M2 integração 5, refinamento 11, impacto 7; total 51 condições aprovadas, 0 falhas. Importação e smoke tests concluídos. https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47698558980. Aprovação restrita à execução headless; testes manuais e desempenho permanecem pendentes.

## 22. M2.2 — volumes de combate, voadora e efeitos de impacto (06/12/2026)
Implementação na branch feat/studio-m2-combat-lab, cena experimental combat_lab.tscn. Voadora (índice 4) acionada por ataque ou chute no ar, uma por salto, 4/8/10 ticks, 22 HP, alcance 76 unidades lógicas, avanço horizontal 180 u/s, gravidade mantida fora do hitstop, cancelamento ao pousar. Volumes lógicos independentes de textura: retângulo frontal e tolerância vertical, corpo inimigo com semiextensões 8×5, extensão vertical adicional 24 para voadora; soma dos limites para interseção inclusiva. Preservada API pontual para os testes anteriores. Não são nós Area2D/hurtboxes de motor; ataque inimigo mantém verificação anterior, migração pendente. Efeito procedural por sinal de acerto, raios de impacto quentes (5 ou 8), duração 0,18 s, limite de 12 bursts, descarte do mais antigo. Controle enabled para reduzir efeitos ainda não exposto em menu. Sem novos assets SEGA. Valores provisórios para playtest. Arte final, hitboxes físicas, ataque inimigo por volume, agarramentos, áudio, tremor configurável e posicionamento estratégico pendentes. QA: 13 novas verificações unitárias e 4 de integração; regressão confirmada de 68. CI do commit 2e6ef3909e82d3f48057003613447373ec82c280 aprovada. Aceite manual M1/M2, profiling, exportação e aprovação visual pendentes. Main e portal publicados preservados.

### Evidência de execução M2.2
CI confirmada: execução 47699118124, commit 2e6ef3909e82d3f48057003613447373ec82c280. Godot headless: 51 verificações anteriores + 13 unitárias de voadora, volume e efeitos + 4 de integração = 68 aprovadas, 0 falhas. Importação e smoke tests concluídos. Evidência: https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47699118124. Validação gráfica/manual, desempenho e exportação ainda pendentes.

## 23. M2.3 — agarramentos e arremessos (06/12/2026)
Laboratório experimental na branch feat/studio-m2-combat-lab; entrada principal M1 preservada. Agarramento E/RB, alvo mais próximo à frente, alcance 42, profundidade 12, somente no solo, sem ataque, stun, hitstop ou recuperação. Retenção de 90 ticks, referência fraca, IA suspensa e reserva de ataque liberada. E/RB ou J/X durante a retenção lança alvo; recuperação do atacante 18 ticks, voo de 24 ticks, velocidade horizontal 260 u/s, arco visual máximo 48 unidades e 28 HP de dano na aterrissagem, sem dano duplicado. Alvo em voo não recebe ataques normais do jogador; limites de movimentação preservados. Retenção encerrada por dano ao jogador/alvo, expiração, remoção, derrota ou saída da cena. Inimigo não muda orientação durante preparação, evitando golpes que acompanhem instantaneamente o jogador para trás. Representação gráfica procedural, sem animações finais. QA: 11 condições unitárias e 13 de integração; regressão confirmada de 92. CI do commit ae4f15600a891d9185b63967faa3d7d2c6eb3c53 aprovada. Pendências: posicionamento estratégico de grupo, áudio, tremor configurável, menu de acessibilidade, migração completa de volumes, arte final, validação manual e desempenho. Não avançar para M3 antes do aceite de M1/M2. Main e site publicados preservados.

### Evidência de execução M2.3
CI confirmada: execução 47699532755, commit ae4f15600a891d9185b63967faa3d7d2c6eb3c53. Godot headless: 68 verificações anteriores + 11 unitárias de agarramento + 13 de integração = 92 aprovadas, 0 falhas. Importação e smoke tests concluídos. Evidência: https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47699532755. Validação gráfica/manual, desempenho e exportação Windows ainda pendentes.

## 24. M2.4 — feedback audiovisual e aproximação dos adversários (06/12/2026)
Implementação experimental na branch feat/studio-m2-combat-lab. Dois sons originais PCM mono 16-bit, 22.050 Hz, 90/150 ms, sintetizados uma vez ao iniciar laboratório, sem dependência de material de terceiros. Quatro AudioStreamPlayer reutilizados; se ocupados, novo som é descartado para limitar simultaneidade. Tremor horizontal amortecido de 150 ms, amplitude leve 2,5 ou forte 6 unidades lógicas, limitado aos extremos da câmera; sem deslocamento vertical e sem interferir em física. F/LB ativa/desativa partículas e tremor e limpa efeitos existentes; M silencia áudio e interrompe vozes ativas, independente do modo reduzido. Preferências apenas na sessão, persistência/menu final pendentes. Golpes do jogador e inimigo e aterrissagem do arremesso emitem feedback; o lançamento não gera impacto antecipado. Inimigos usam volume lógico compartilhado de ataque com alcance e limites anteriores, não nós Area2D. Aproximação com três posições distintas alternando lados e profundidade, deslocamento normalizado e fallback na borda; ataques já próximos mantêm lógica existente. Não é sistema completo de navegação, fila ou separação de corpos; sobreposição ainda possível. QA: 15 novas verificações unitárias e 7 de integração, regressão confirmada de 114. CI do commit b8c12e02736d54a4cdcadd606f659632690b52d1 aprovada. Áudio sintetizado, personagens e cenário ainda provisórios; faltam ataque especial, knockdown/getup, menu persistente, arte e áudio final, validação visual/audível, controles físicos, profiling, exportação Windows. M1/M2 não homologados; main e site publicados preservados.

### Evidência de execução M2.4
CI confirmada: execução 47700834310, commit b8c12e02736d54a4cdcadd606f659632690b52d1. Godot headless: 92 verificações anteriores + 15 unitárias de feedback e formação + 7 de integração = 114 aprovadas, 0 falhas. Job concluído com sucesso; importação e smoke tests incluídos. Evidência: https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47700834310. Qualidade audível, aparência, sensação de câmera, controles físicos, desempenho e exportação Windows ainda pendentes.

## 25. P0 — distribuição antecipada do playtest (06/12/2026)
Decisão: priorizar participação do diretor no playtest antes de expandir M2.5. Branch feat/studio-playtest-alpha derivada de feat/studio-m2-combat-lab, sem merge na main nem alteração do Portal Pixel publicado. Cena inicial combat_lab.tscn apenas nesta branch; export_presets.cfg para Web sem threads/extensões e Windows x64 não assinado, Godot 4.4.1. Workflow .github/workflows/portal-pixel-playtest.yml instala templates compatíveis, roda a suíte de 114 verificações, exporta HTML/JS/WASM/PCK e EXE/PCK, verifica presença e cabeçalhos de binários e publica dois artefatos temporários de 30 dias, com manifesto do commit e SHA256. Execução e artefatos confirmados conforme evidência abaixo. docs/PLAYTEST.md documenta comandos, controles, checklist de teste manual e feedback. Web requer servidor HTTP local, não URL pública; Windows não requer editor. Nenhum build foi homologado em navegador ou Windows. Arte e áudio provisórios. Não confundir playtest de três adversários com primeira fase completa. M2.5, M3 e demais marcos permanecem pendentes. Próximo gate: validar downloads, executar playtest manual, registrar problemas e retomar M2.5. Main e portal preservados.

### Ocorrência de exportação P0.1
Primeira execução 47701788419: regressão headless aprovada (114/114), exportação Web rejeitada pela configuração do Godot; sem artefatos. Código oficial 4.4.1 de EditorExportPlatformWeb::has_valid_project_configuration condiciona compressão móvel à importação ETC2/ASTC (https://github.com/godotengine/godot/blob/4.4.1-stable/platform/web/export/export_plugin.cpp). Correção: preset desktop Web desativa vram_texture_compression/for_mobile; commit cd7942f35a2b85743a1ea0b383b8440742ac109b. Nova execução a confirmar. Logs também revelaram avisos ObjectDB instances leaked at exit em testes de integração; investigar ciclo de vida e teardown antes da homologação. Não classificar a suíte como livre de avisos. https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47701788419

### Resultado da correção P0.1
Segunda execução 47701953553, commit cd7942f35a2b85743a1ea0b383b8440742ac109b: etapas de instalação, regressão (114 condições), exportação Web e Windows e verificação estrutural concluídas com sucesso. Upload dos artefatos ainda em andamento na consulta. https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47701953553. Testes de execução manual Windows/navegador e investigação dos avisos ObjectDB permanecem pendentes.

### Entrega de playtest confirmada
Distribuição confirmada: job playtest 146247768907 concluído com sucesso. Execução 47701953553, commit cd7942f35a2b85743a1ea0b383b8440742ac109b. Artefato Windows NeonStreets-Windows-x64-Playtest ID 16009463450, 34.131.382 bytes; Web NeonStreets-Web-Playtest ID 16008969304, 9.651.154 bytes. Ambos não expirados na consulta, expiram em 05/01/2027. Acesso: https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47701953553 (Artifacts, login GitHub). Regressão e exportação aprovadas; homologação manual, execução visual real e investigação de avisos ObjectDB pendentes. Web ainda não hospedada publicamente. Main preservada.

## 26. M2.5 — especial, queda, recuperação e estabilidade
Branch feat/studio-playtest-alpha. Especial original L/Y, bilateral, alcance 100 e profundidade 36 unidades lógicas, 8/6/24 ticks, 30 HP, custo 50 de energia (máximo 100), restauração 8 por alvo em golpe normal; especial não restaura energia. Estado de queda 30 ticks, levantar 18, proteção 24 após levantar; proteção também durante queda/levantada, sem dano ou agarramento. Jogador cai com dano >=20 e inimigo >=28, se sobreviver; brigão atual causa 8, queda do jogador validada por dano direto em teste, não por inimigo pesado no laboratório. Representação procedural, HUD energia. Liberação imediata do placeholder e limpeza de áudio no encerramento; backend headless não inicia playback, ainda testa roteamento. Avisos ObjectDB anteriores registrados, resolução a confirmar. QA: 15+12 novas condições, total esperado 141. Exportações Windows/Web 0.2.5-alpha condicionadas à regressão. Versões anteriores preservadas. Arte final, áudio real, controles físicos e profiling ainda pendentes. M2 não homologado.

### Evidência M2.5
CI M2.5 confirmada: execução 47703780203, commit 903ed1e55f21baa75d2d904ad02120d361b46fa7, job 146253520154 concluído com sucesso. 114 verificações anteriores + 15 unitárias + 12 integração = 141/141, zero falhas. Nenhum aviso ObjectDB encontrado nos logs desta execução; ajustes de teardown e backend dummy eliminam o sintoma observado, sem comprovar ausência de vazamentos em execução gráfica. Exportações e uploads passaram; manifesto desta execução ainda trazia 0.2.4-alpha, portanto não é o pacote oficial 0.2.5-alpha. O workflow corrigido no commit 2a98c6b46d5d4d6b96497c31dc563e9bbf1f4ba2 gera a versão com manifesto correto, execução 47703856297. https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47703780203

### Distribuição M2.5
Pacote oficial 0.2.5-alpha: execução 47703856297, commit 2a98c6b46d5d4d6b96497c31dc563e9bbf1f4ba2. Regressão, exportação e uploads concluídos com sucesso. Windows: 16010446606 (34.135.566 bytes); Web: 16009989098 (9.655.359 bytes). Ambos disponíveis até 05/01/2027. https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47703856297. Playtest manual e validação gráfica/audível ainda pendentes.

## 27. M3.0 — integração visual inicial
Decisão: iniciar camada artística em paralelo ao aceite manual pendente de M1/M2; não promover para fase completa. Branch feat/studio-playtest-alpha; versão 0.3.0-alpha. Cenário original procedural determinístico (sementes fixas), largura 2400 e altura 540 unidades, três skylines em camadas 0.15/0.35/0.65 e rua/fachadas fixas 1.0. Parallax arredondado para pixels e limitado ao movimento da câmera; desenhos estáticos em CanvasItem sem reconstrução por frame. Paleta noturna, janelas, sinais abstratos, postes/antenas, fachada e asfalto molhado com marcas de reflexo; sem material SEGA. HUD em CanvasLayer, barras de HP e energia limitadas a 0..100%, pontuação e inimigos, estado de opções, vitória/derrota e instruções. Invalidação somente quando estado muda. Nenhuma alteração às colisões, spawns, câmera ou regras de combate. A apresentação ainda é procedural, não sprites HD ou arte final. Personagens, animações e áudio final pendentes. QA: 16 condições adicionais, total confirmado 157, CI aprovada. Validação visual, FPS, controles físicos e playtest pendentes.

### Evidência M3.0
CI M3.0 confirmada: execução 47707652964, commit d6f49d00d286859f04e675f9b205890c2be4920d. 157/157 verificações aprovadas (141 anteriores + 16 novas), importação, smoke, exportações e uploads passaram. Nenhum aviso ObjectDB encontrado nos logs consultados. Esta execução ainda usa o manifesto 0.2.5-alpha; distribuição 0.3.0-alpha usa o workflow atualizado no commit c76b427744c389dfa82508e83d601ca240023743, execução 47707723973. https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47707652964. Não comprova aprovação visual, FPS ou experiência manual.

### Distribuição M3.0
Distribuição 0.3.0-alpha confirmada: execução 47707723973, commit c76b427744c389dfa82508e83d601ca240023743; 157/157 verificações aprovadas, exportações e uploads concluídos, sem aviso ObjectDB nos logs consultados. Windows: artefato 16012370415 (34.142.167 bytes); Web: 16012390356 (9.661.954 bytes), ambos disponíveis até 05/01/2027. https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47707723973. Homologação manual, avaliação artística e desempenho gráfico continuam pendentes.

## 28. M3.1 — atlas autorais e animação por estado
Branch feat/studio-playtest-alpha; versão 0.3.1-alpha. Dois atlas originais SVG rasterizados no import Godot, 1536×1152, 8×6 células de 192×192 (44 ocupadas por personagem, quatro vazias), grade de autoria 96×96 escalada 2×, pivô (96,168), transparência, nearest. Preserva o padrão de células 192 do GDD; substitui sugestão anterior de 128 para acomodar golpes extensos. Gerador editável tools/generate_character_atlases.mjs, sem dependência externa, poses articuladas e preenchimentos angulares com contornos, sombras, luz, roupa e paleta. Herói em petróleo/ciano, brigão em vinho/âmbar, estrutura de poses compartilhada; identidade/silhueta do brigão deve ser diferenciada em revisão. Frames 0–3 idle, 4–11 walk, 12–14 jump, 15–32 ataques 0–5 com 3 fases cada, 33 grab, 34–36 throw, 37–38 hit, 39 down, 40–42 getup, 43 thrown. Ataque sincronizado pelo tick real, hitstop preservado, espelhamento horizontal por transformação, altura independente do chão; efeitos e barras separados. Sem alteração de dano, alcance, IA ou geometria. Sprite ilustrado vetorial com aspecto pixelado, não atlas final pintado à mão; três poses de ataque são uma primeira iteração e não os 102 frames finais planejados. QA 20 novas condições, regressão confirmada 177/177; tentativa de captura gráfica automatizada com Xvfb e atlas PNG. Aceite manual, revisão de anatomia/poses, áudio, FPS e aprovação artística pendentes. Não promover a M3 final sem playtest.

### Evidência M3.1
Regressão M3.1 confirmada: execução 47711041305, commit c4d4a5a73412d1311ce5df0dfc4b20a8ac0e6ad3; 157 anteriores + 20 novas = 177/177, sem falhas, importação, smoke, exportação e upload aprovados. Essa execução intermediária ainda usava manifesto 0.3.0-alpha. Workflow revisado 00a9a5f7f70ed7f1c4bbb91f93db10da3a41519f deriva a versão de project.godot, inclui assets no gatilho, cancela execuções obsoletas e tenta captura gráfica; execução 47711171980. Evidência: https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47711041305. Aprovação estética e playtest manual pendentes.

### Distribuição M3.1
Distribuição 0.3.1-alpha confirmada: execução 47711171980, commit 00a9a5f7f70ed7f1c4bbb91f93db10da3a41519f; regressão, captura em janela virtual, exportação e uploads concluídos com sucesso. Windows: 16012459100 (34.389.078 bytes); Web: 16013651642 (9.908.893 bytes); prévia renderizada e atlas: 16013890893 (543.024 bytes). Disponíveis até 05/01/2027. https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47711171980. Captura gerada, inspeção estética humana e desempenho em hardware real pendentes.

## 29. M3.2 — silhueta, vestuário e animação intermediária
Branch feat/studio-playtest-alpha, versão 0.3.2-alpha. Revisão de atlas vetoriais rasterizados: 62 quadros/atlas (124 células ocupadas), 1536×1536, 8×8, pivô 96×168 preservado. Brigão tem ombros e membros mais largos, postura compacta, braços expostos, colete com rebites e cabelo próprio; herói com jaqueta, costuras e bolso. Poses distintas para segundo soco, finalizador e voadora. IDs antigos 0–43 preservados; 44–61: três poses intermediárias por ataque, escolhidas na segunda metade de startup/active/recovery. Tempos e volumes de combate inalterados. Indicador do inimigo reposicionado acima da silhueta. Testes de máscara alfa, transparência e quadros intermediários; regressão confirmada 186/186. Não representa o atlas final de pixel art HD desenhado à mão; falta avaliação estética de movimento e hardware real. Arte e áudio final, fase completa e homologação permanecem pendentes.

### Distribuição M3.2
Distribuição 0.3.2-alpha confirmada: execução 47712271356, commit 1a62a09461c60839cb683f0d57d7d0521d8745a7. 186/186 verificações aprovadas (177 anteriores + 9 novas), captura gráfica, exportações e uploads concluídos. Windows: artefato 16014157020 (34.667.590 bytes), Web: 16013559044 (10.187.409 bytes), prévia e atlas PNG: 16014200656 (865.739 bytes), disponíveis até 05/01/2027. https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47712271356. Comparação visual das capturas M3.1 e M3.2: silhuetas e vestuário distinguíveis, porém acabamento geométrico ainda distante da referência pixel art HD. É um avanço técnico, não aprovação artística. Revisão animada, FPS em hardware real e playtest manual pendentes.

## 30. M3.3 — primeira revisão raster de produção
Branch feat/studio-playtest-alpha; versão 0.3.3-alpha. Nova arte original gerada por IA, oito poses em grade 4×2, recorte individual e remoção de fundo por máscara de componente principal, redimensionamento, paleta de 32 cores + transparência, alinhamento manual de pivô. Atlas PNG 384×192, células 96×96, pivô (48,84), renderizado 2× no espaço lógico, nearest. Herói guarda, passo, soco, chute; brigão guarda, passo, soco, reação. Quadros antigos preservados para ações sem correspondência; caminhada raster alterna duas poses e golpes normais compartilham poses de impacto, não equivalendo a animação completa. Especial, salto, queda, levantamento, agarramento, arremesso continuam provisórios no atlas anterior. Sem alteração de dano, volumes, IA ou tempos de ataque. Captura gráfica inclui raster; QA 10 novas condições, regressão confirmada 196/196. Arte original não significa aprovação comercial ou exclusividade jurídica. Limitações: consistência entre poses geradas, falta de todos os frames raster, transições entre estilos, visual de cenário e áudio ainda provisórios; aprovação humana e desempenho pendentes.

### Distribuição M3.3
Distribuição 0.3.3-alpha confirmada: execução 47713126653, commit 31dbf3edca0d1104d1846c052ec67f021ad17b30. 196/196 verificações aprovadas (186 anteriores + 10 novas), captura gráfica 960×540, exportações e uploads concluídos. Windows: 16014221687 (34.679.712 bytes), Web: 16014715277 (10.199.518 bytes), prévia: 16014740515 (891.276 bytes), disponíveis até 05/01/2027. https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47713126653. Captura baixada e inspecionada: herói e três brigões renderizados com o novo atlas; cenário ainda geométrico, ações sem raster mantêm fallback, caminhada de duas poses e golpes compartilhados não satisfazem animação final. Aprovação estética, avaliação animada, playtest manual e FPS em hardware real pendentes. Proveniência: docs/ART_M33.md.

## M3.4 — cenário raster e continuidade de personagens
Versão 0.3.4-alpha. Atlas de 16 poses 384×384, 96×96 por célula, pivô 48×84, 2×, seleção raster para todos os estados; quadros compartilhados e ciclos ainda incompletos. Rua única 1200×270 render 2400×540, sem parallax visível independente; antigos skylines mantidos ocultos. Física, IA, dano, limites e tempo de ataques preservados. Fonte e hashes em docs/ART_M34.md. 11 novas verificações, total 207/207 aprovado; captura e exportações confirmadas. Aceite visual, áudio final e desempenho em hardware real pendentes.

### Distribuição M3.4
Distribuição 0.3.4-alpha confirmada: execução 47714321170, commit b8e196d889e35e7c7431a89134faa862e0db823b. 207/207 verificações aprovadas (196 anteriores + 11 novas), captura gráfica, exportações e uploads concluídos. Windows: 16014463326 (34.890.595 bytes); Web: 16014458156 (10.410.401 bytes); prévia: 16014617337 (1.701.326 bytes). https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47714321170. ZIP Windows baixado, CRC sem erros, manifesto confirma 0.3.4-alpha, SHA256 3b73cf9829c47f661e53d928042b92516f9fc5157d335e801fd5e8703b6ed8fc. Captura real inspecionada: cenário raster detalhado, personagens raster e HUD renderizados. Contraste entre lutadores e reflexos intensos merece revisão. Cenário composto único: parallax independente antigo oculto; 16 poses compartilhadas não equivalem a ciclos completos. Playtest manual, animação contínua, áudio final e desempenho em hardware real pendentes.

## 32. M3.5 — composição, profundidade parcial e legibilidade
Branch feat/studio-playtest-alpha, 0.3.5-alpha. Mantido atlas raster M3.4 de 16 poses e cenário 1200×270 renderizado 2400×540. Shader CanvasItem de Compatibility desloca apenas uma abertura central do skyline com máscara suave e limite de 48 px lógicos, sem alterar o chão, postes e fachadas principais; três âncoras anteriores permanecem para futura separação de planos, não são camadas gráficas independentes. Gradação do cenário por luminância e altura preserva letreiros e reduz competição com os lutadores. Contorno escuro por quatro deslocamentos de 2 px da célula, sombra dependente da elevação, iluminação aproximada de luminárias em posições fixas, variação de 0–3 px e escala de respiração até 1,016; IDs, dano, volume e IA preservados. F/LB alterna gradação reduzida com feedback. Capturas em posições oeste/leste e 12 testes novos aprovados (219/219 condições). Decisões: reutilizar arte raster existente; nenhuma nova sequência desenhada ou camada completa; aproximação de luz sem PointLight2D. Custo adicional de desenho de contorno deve ser avaliado em hardware real; playtest e aprovação artística pendentes. Pacote editável criado pelo workflow portal-pixel-editor-package.yml e disponibilizado separadamente do executável.

### Distribuição M3.5
Distribuição 0.3.5-alpha confirmada: execução 47716177320, commit c4d643e91ec3fc9d657ad3d2c31a51a44356f16c. 219/219 verificações aprovadas (207 anteriores + 12 novas), captura gráfica em duas posições, exportações e uploads concluídos. Windows: 16014699899 (34.892.352 bytes); Web: 16015148268 (10.412.168 bytes); prévia: 16015602328 (1.986.657 bytes); projeto editável: execução 47716177304, artefato 16014764598 (379.708 bytes), mesmo commit. https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47716177320. Capturas geradas; avaliação estética humana em movimento, FPS em hardware real e playtest manual pendentes. Sem novos desenhos ou três planos independentes; a profundidade é parcial. Não há alegação de melhoria de FPS medida.

## 33. M3.6 — biomecânica visual e separação de profundidade
M3.6 — caminhada raster e skyline independente. Atlas PNG RGBA 384×384, 16 novos quadros originais gerados por IA e tratados (8 herói + 8 brigão), células 96×96, pivô (48,84), escala 2×. Passos distintos: contato, transferência de peso, passagem e elevação, com alternância visual dos membros. Fase de caminhada avança pela distância efetiva no plano, normalizada para profundidade (0,6); ciclo proposto de 96 unidades para herói e 72 para brigão. Removido deslocamento vertical artificial da caminhada, preservados pivô e hitboxes. Nenhum rig IK; não comprova biomecânica humana ou ausência de deslizamento. O restante das ações conserva atlas de 16 poses M3.4. Cenário: textura independente de skyline 1200×90 derivada de recorte e repetição do skyline raster anterior e máscara de abertura 1200×270, chão/postes/fachadas fixos; dois planos de composição reais, não três panoramas completos. Arte e áudio finais, avaliação visual em movimento, desempenho e playtest pendentes. 16 verificações adicionais aprovadas; total confirmado 235/235.
Diretriz reforçada pelo diretor: articulações e deslocamento de todos os lutadores devem ter continuidade anatômica, alternância de braços e pernas, transferência de peso, pés plantados, curvas de movimento consistentes e transições naturais, sem simular profissionalismo com deformações ou simples deslocamento de uma imagem. Aprovação em movimento por pessoa permanece obrigatória. Próximo incremento: ciclos de ataque e guarda, transições e ajuste fino de contato de pés por fase. Proveniência docs/ART_M36.md.

## Diretriz permanente de movimento e articulações
Personagens e inimigos devem ter animações naturais, anatômicas, suaves e coerentes. Alternar braços e pernas, flexionar quadris, joelhos, tornozelos, ombros e cotovelos, antecipar e recuperar golpes, transferir peso e plantar pés; alinhar pivôs, sincronizar cadência com deslocamento real e evitar deslizamento e deformação. Produzir quadros distintos, avaliar transições, testar em movimento e documentar evidências. Não confundir número de imagens ou testes automatizados com homologação biomecânica; aceitar somente após avaliação humana. Cenários de alta qualidade, planos independentes, contraste e continuidade são requisitos de produção.

### Evidência M3.6
Distribuição confirmada 0.3.6-alpha: 235/235 verificações automatizadas aprovadas (219 + 16), importação, smoke, captura gráfica e exportações Windows/Web aprovadas. Build 7fc95e70b7094cc3f1f7225a68d04d919bb1e4cc, execução https://github.com/Hebersonmiliano/portal-jogos/actions/runs/47928804315. Artefatos Windows 16109545462 (34.975.009 bytes), Web 16107983267 (10.494.828 bytes), prévia 16108942795 (2.389.220 bytes); Godot editável 16108177872, execução 47928804200, 476.966 bytes. ZIPs Windows, editor e prévia baixados, CRC sem erros; BUILD.txt confirma versão/commit/Godot 4.4.1. Capturas de guarda e caminhada inspecionadas; atlas novo visível na arena. Julgamento de fluidez, consistência entre guarda/ataque e caminhada, contato dos pés, profiling e playtest manual pendentes. Dois planos compostos com recorte de skyline repetido, não três camadas originais completas.


## 34. M3.7 — guarda, corrida e continuidade do combate

### Movimento e combate

Shift ou L3 aciona a corrida do herói. A velocidade horizontal interpola de 150 a 225 unidades lógicas/s em aproximadamente 200 ms. A fase usa um ciclo de 96 a 132 unidades conforme a velocidade e avança pelo deslocamento efetivo. A troca dos ciclos ocorre no começo de cada meia passada. A parada tem até quatro ticks de assentamento visual. Reversão e entrada no combate realinham a fase ao apoio. Os tempos e volumes de dano seguem a lógica do combo e da IA.

### Arte, luz e composição

O atlas original de 36 células de 96×96 inclui oito poses de corrida do herói, quatro guardas por lutador e vinte poses de ataque. Três socos e um chute do herói e o soco do brigão têm preparação, extensão e recuperação. O pivô de solo é (48,84) e duas poses de corrida têm elevação de 3 px no atlas. Os demais estados usam recursos anteriores. As bordas escuras da nova textura permitem desenhar o sprite em uma passagem.

A composição tem skyline, telhados e rua em três planos visíveis na abertura entre fachadas. Skyline e telhados se deslocam até 48 e 26 unidades lógicas, respectivamente, em texel inteiro. A gradação modera reflexos na faixa jogável. O shader limita as leituras dos fundos à máscara. Com câmera fixa, o deslocamento isolado dos telhados mudou 2.964 pixels dentro das aberturas e zero no restante da imagem. A autoria e os hashes estão em studio-projects/neon-streets/docs/ART_M37.md.

### Validação e distribuição experimental

Em 10/12/2026, Godot 4.7.2.stable.steam.ed1daf0bf local executou importação, dois smokes e 273/273 verificações, com zero falhas. O total reúne 235 condições históricas, 14 de movimento, 14 de atlas e golpe e 10 de cenário. A suíte antiga registrou 233/235 no mesmo motor devido ao teste aéreo executar deslocamento fora do tick físico. Após sincronizar o teste à física, a base isolada voltou a 235/235, com as mesmas regras de combate.

As capturas no OpenGL Compatibility 3.3 registram oeste e leste da arena e 32 amostras de guarda, caminhada, corrida e ataque com entrada simulada pelo Godot.

| Cena | 0.3.6-alpha p50 / p95 | 0.3.7-alpha p50 / p95 |
|---|---:|---:|
| Guarda | 0,740 / 0,911 ms | 0,735 / 1,026 ms |
| Caminhada | 0,761 / 1,129 ms | 0,749 / 1,109 ms |

Mediana dos percentis de três rodadas alternadas por versão, em 960×540, RTX 2060 com driver 610.88 e CPU Ryzen 5 5600. Cada cena teve 180 quadros de aquecimento e 600 amostras, quatro atores renderizados, IA suspensa, câmera fixa em x=1300 e VSync desligado. O monitor Godot registrou 28 chamadas de desenho no p50 e p95 em ambas as versões. O p95 de guarda aumentou no ensaio. A meta de desempenho em jogo exige sessão longa.

As exportações Windows x64 e Web usaram os templates Godot 4.7.2 instalados. O EXE abriu em OpenGL 3.3 na RTX 2060, renderizou 120 quadros e terminou normalmente. A versão Web abriu a arena em Chrome 158 headless por HTTP local, com WebGL 2.0, canvas 960×540, carregamento de WASM/PCK e zero exceções observadas. Os manifests locais incluem commit, versão, motor e SHA-256. A revisão é versionada na branch feat/studio-m37.

### Evidência de CI

Com Godot 4.4.1 stable, o GitHub Actions confirmou 273/273 condições, captura gráfica, exportações e uploads Windows e Web no commit 3736153839db604d6a8e6b661a481fb1cdc2a94a. Artefatos Windows 16459943397, Web 16461107049 e prévia 16459998325. Os manifests dos builds locais registram a compilação feita com Godot 4.7.2. [Execução de playtest](https://github.com/Hebersonmiliano/portal-jogos/actions/runs/48657934900) · [Pacote editável](https://github.com/Hebersonmiliano/portal-jogos/actions/runs/48657934863).

### Gate de aceite

A M3.7 aguarda avaliação humana de equilíbrio, articulação, fluidez, continuidade de roupa, contato de pés e leitura das janelas de golpe. Ainda há variação de postura entre atlas e o apoio é alinhado por pose, sem trava contínua de pé. Validar teclado e controle físico, áudio, interação manual no navegador e sessão longa. O roteiro está em studio-projects/neon-streets/docs/PLAYTEST.md. O aceite precede a decisão sobre o próximo incremento.
