# Arquitetura e Decisões (ADRs)

Registro das decisões técnicas que orientam o projeto Helpdesk Analytics & AI.

### ADR-01: Repositório único modular

- Contexto: o projeto de estudo cresce em etapas, da geração de dados até a API e o painel.
- Decisão: manter um único repositório com camadas separadas (`src/helpdesk/`, `bi/`, `tests/`, `docs/`).
- Consequência: cada PR reutiliza os contratos existentes sem espalhar código em vários repositórios.

### ADR-02: Entregas por Pull Request e pytest

- Contexto: cada etapa precisa de código organizado e validação automática antes de entrar na `main`.
- Decisão: cada entrega nasce em branch própria (`pr/<id>-<slug>`), com módulo em `src/helpdesk/` e testes em `tests/`.
- Consequência: o GitHub Actions valida os contratos a cada push com `pytest`.

### ADR-03: Power BI em formato .pbip no Git

- Contexto: arquivos `.pbix` binários não mostram diferenças de modelo nem de medidas DAX no Git.
- Decisão: usar o formato `.pbip` com modelo semântico em TMDL e layout em PBIR a partir da etapa 5.
- Consequência: alterações de modelo estrela e medidas DAX ficam legíveis e revisáveis nos Pull Requests.

### ADR-04: Dados sintéticos e sem dados pessoais

- Contexto: o repositório é público e precisa ser reproduzível sem expor informações reais.
- Decisão: gerar dados com `Faker` e regras estatísticas, com revisão antes de cada `push` para evitar dados pessoais ou credenciais.
- Consequência: qualquer pessoa pode clonar e rodar o projeto sem risco de vazamento.
