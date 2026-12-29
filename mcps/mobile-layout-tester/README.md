# mobile-layout-tester MCP

Servidor MCP em Node.js (zero dependências externas, transporte stdio JSON-RPC 2.0) que usa o **Google Chrome headless via CDP** para validar responsividade mobile e escalas de fonte acessíveis antes do lançamento.

## Ferramentas disponíveis

- `list_device_presets`: lista aparelhos Android/iOS (`android-compact`, `iphone-se`, `iphone-15`, `pixel-8`, `iphone-16-pro-max`, `tablet-portrait`) e escalas de fonte recomendadas.
- `test_mobile_layout`: executa matriz de viewports × escalas de fonte (ex.: `1.0x` e `1.5x`) detectando overflow horizontal, textos cortados/estourados, alvos de toque `< 44x44px` (Lei de Fitts) e métricas de carregamento (Limiar de Doherty).
- `check_single_viewport`: inspeção detalhada de um viewport específico, com captura opcional em PNG.
