# app-security-check MCP

Servidor MCP em Python (apenas stdlib, transporte stdio JSON-RPC 2.0) que reúne os **54 requisitos** de segurança, LGPD, consumidor, IA, OWASP Top 10 e pré-lançamento, agora com **varredura estática automática** no repositório.

## Ferramentas disponíveis

- `list_requirements`: lista os 54 requisitos (com filtro opcional por `category` ou `severity`).
- `get_requirement`: retorna detalhes e evidência esperada de um item (`1` a `54`).
- `scan_project`: analisa arquivos do projeto (`.env`/chaves expostas, segredos hardcoded, histórico Git, padrões SQLi/XSS, TLS inseguro, CORS `*`, cookies inseguros, stack traces expostos, dicas de preço no cliente, lockfiles e documentos legais/IA).
- `verify_app`: consolida avaliação manual + `scan_project` em um relatório pontuado, destacando falhas críticas primeiro.
- `import_security_report`: importa relatório de teste de segurança autorizado (ex.: ZAP/Nuclei/sandbox) como evidência para o item `#36`.
- `export_checklist`: exporta o checklist completo em Markdown ou JSON.
