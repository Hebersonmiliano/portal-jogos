# Portal Pixel Studio — Playtest 0.3.6-alpha
Versão experimental da arena de combate M3.6, não demo final da primeira fase. Cenário urbano noturno e HUD em primeira integração artística procedural; sprites originais animados de primeira revisão; áudio e aprovação artística ainda pendentes.

## Windows
Extraia o ZIP por completo. Execute NeonStreets.exe mantendo NeonStreets.pck na mesma pasta. Windows x64; executável não assinado. Não precisa instalar o editor Godot.

## Web (computador)
Extraia o ZIP, abra um terminal na pasta que contém index.html e execute:
```
py -m http.server 8000 --bind 127.0.0.1
```
Se necessário substitua py por python ou python3. Abra http://127.0.0.1:8000 no Chrome/Edge com WebGL 2.0. Clique no canvas. Ctrl+C encerra o servidor. Não abra o HTML por file://. Exportação sem threads para reduzir exigências de hospedagem.

## Controles
WASD/setas: mover; J: socos; K/espaço: salto; U: chute; L: especial (50 energia); J/U no ar: voadora; E: agarrar e E/J: arremessar; F: reduzir efeitos; M: silenciar; R: reiniciar. Controle: direcional/analógico, X, A, B, Y, RB, LB e Start. M requer teclado.

## Checklist de playtest (não homologado)
- [ ] Abre direto no laboratório de combate.
- [ ] Move em oito direções e pula sem sair da faixa.
- [ ] Socos, chutes, voadora, agarramentos e arremessos respondem.
- [ ] Derrota três adversários, soma 300 pontos e reinicia.
- [ ] Especial L/Y consome energia, atinge ambos os lados e derruba inimigos; golpes normais restauram energia.
- [ ] Inimigos levantam e ficam brevemente protegidos.
- [ ] Efeitos e áudio respeitam F/M.
- [ ] Registra FPS, hardware, versão e problemas, incluindo captura e passos para reproduzir.
- [ ] Testa derrota, teclado e controle físico.
Registre os resultados em uma issue ou devolva o checklist ao responsável. Os testes headless não comprovam funcionamento visual no navegador ou Windows.

- [ ] Confira parallax ao andar até os extremos, reflexos do asfalto e legibilidade das barras de vida/energia.

- [ ] Confira silhueta, fluidez, alinhamento dos pés, golpes, queda, levantamento e reflexos dos personagens. Os atlas compartilham a estrutura de poses e não são a arte final aprovada.

- [ ] Compare a silhueta do herói e brigão, os seis ataques com poses intermediárias e a leitura do indicador de vida do inimigo.

- [ ] Observe a revisão raster em guarda, caminhada de duas poses, soco, chute e reação do brigão. Ações sem arte raster correspondente ainda usam atlas vetorial anterior; não é uma animação final homogênea.

### M3.4
Cenário raster único, sem parallax independente visível; 16 poses raster abrangem todos os estados, com poses compartilhadas. Verifique caminhada, saltos, queda e retorno, leitura do personagem e contraste no asfalto. Não é fase completa.

### M3.5
Revisão visual: gradação de cor com contraste do chão, contorno de sprites e iluminação local, variação visual de respiração/caminhada, abertura de skyline com deslocamento limitado. F/LB alterna também a gradação reduzida. Confira as duas extremidades da câmera, a continuidade da faixa jogável, a ausência de halos e a legibilidade dos golpes. Não há atlas de novos desenhos; as 16 poses seguem compartilhadas. O parallax é parcial (abertura da imagem), não três planos artísticos completos.

### M3.6
M3.6 — caminhada raster e skyline independente. Atlas PNG RGBA 384×384, 16 novos quadros originais gerados por IA e tratados (8 herói + 8 brigão), células 96×96, pivô (48,84), escala 2×. Passos distintos: contato, transferência de peso, passagem e elevação, com alternância visual dos membros. Fase de caminhada avança pela distância efetiva no plano, normalizada para profundidade (0,6); ciclo proposto de 96 unidades para herói e 72 para brigão. Removido deslocamento vertical artificial da caminhada, preservados pivô e hitboxes. Nenhum rig IK; não comprova biomecânica humana ou ausência de deslizamento. O restante das ações conserva atlas de 16 poses M3.4. Cenário: textura independente de skyline 1200×90 derivada de recorte e repetição do skyline raster anterior e máscara de abertura 1200×270, chão/postes/fachadas fixos; dois planos de composição reais, não três panoramas completos. Arte e áudio finais, avaliação visual em movimento, desempenho e playtest pendentes. 16 verificações adicionais previstas; total esperado 235.
Teste caminhada contínua, inversões de direção, movimento diagonal, partida e parada, e compare o ritmo dos pés com a distância no solo.
