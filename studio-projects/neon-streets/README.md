# Portal Pixel Studio — M1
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
