# M3.3 — Proveniência e revisão artística

Arte-base criada para o projeto por geração de imagem assistida por IA (06/12/2026). O PNG de produção foi recortado e processado; não foi extraído de ROM ou jogo comercial. Arte gerada não implica direitos exclusivos nem homologação comercial.

## Pipeline
1. Grade original de 4×2 poses, 1774×887 RGBA.
2. Recorte de cada célula, margem de 3 px; máscara por componente conexo principal, remoção de fundo neutro, preenchimento de regiões internas.
3. Recorte ao conteúdo e reamostragem para escala de 64/350, máscara alfa binária, paleta compartilhada de 32 cores e índice transparente.
4. Composição 384×192, células 96×96, apoio em y=84, âncora horizontal revisada por pose. Verificação local confirmou caixas alfa: (28,21,67,84), (30,20,69,84), (26,23,85,84), (30,21,91,84), (28,20,69,84), (27,19,71,84), (24,22,85,84), (25,22,71,84), coordenadas locais sem incluir o limite superior direito.
5. PNG indexado versionado em assets/characters/raster-preview.png, 8958 bytes, SHA256 b79deb35f8f9b3d334006a8862e1740da29f784c972d306dcaa5336fad0691b5. Conteúdo base64 recuperado do GitHub conferido byte a byte com o PNG de produção.

## Limite da entrega
A prancha original de alta resolução não integra o repositório; a fonte de produção versionada é o PNG tratado. A arte de oito poses não constitui sequência de animação completa. A caminhada usa duas poses; os golpes compartilham imagens; estados sem correspondência permanecem no atlas SVG. Não usar a captura estática como aprovação da fluidez. Próximo gate: produzir frames raster consistentes para idle/walk e ações restantes, revisar pés, proporções, silhueta, iluminação e timings em playtest.
