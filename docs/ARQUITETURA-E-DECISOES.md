# Arquitetura e Decisões (ADRs)

Este documento registra as decisões estruturais que orientam a evolução do **Helpdesk Analytics & AI**, garantindo consistência técnica entre engenharia de dados, Business Intelligence, ciência de dados e IA aplicada.

## Decisões de Arquitetura

### ADR-01 — Produto Único Modular
- **Decisão:** Manter um repositório evolutivo único organizado em camadas (`src/helpdesk/`, `bi/`, `tests/`, `labs/`, `docs/`), crescendo de forma incremental da geração sintética de dados até API de inferência e observabilidade.
- **Motivação:** Evitar repositórios fragmentados e assegurar que cada nova etapa reutilize e evolua contratos existentes.

### ADR-02 — Aprendizado e Engenharia orientados a Pull Requests + `pytest`
- **Decisão:** Toda nova missão nasce em uma branch dedicada (`pr/<id>-<slug>`), acompanhada de notebook prático em `labs/`, implementação modular sob contrato em `src/helpdesk/` e suíte de testes automatizados em `tests/`.
- **Motivação:** Unir prática aplicada e disciplina de engenharia de software com validação contínua via CI.

### ADR-03 — Power BI `.pbip` (TMDL + PBIR) versionado em Git
- **Decisão:** Adotar o formato de projeto Power BI `.pbip` com definição semântica em TMDL e layout de relatório em PBIR em texto puro a partir da `PR #05`.
- **Motivação:** Viabilizar histórico granular, revisão em Pull Requests e diff real de modelo estrela e medidas DAX no Git.

### ADR-04 — Dados 100% Sintéticos e Higiene Zero-PII
- **Decisão:** Utilizar geração determinística com `Faker`, distribuições estatísticas controladas e conteúdo fictício, com auditoria obrigatória antes de todo `push` para garantir ausência de PII, credenciais ou referências reais.
- **Motivação:** Permitir reprodutibilidade total em ambiente público sem exposição de dados sensíveis.

## Histórico de Entregas

- **2026-12-08:** Fundação da branch `main`, definição do contrato de BI em [bi/README.md](../bi/README.md), mapeamento completo em [docs/TRILHA-PRS.md](TRILHA-PRS.md) e abertura da [PR #01](https://github.com/magalhes/helpdesk-analytics-ai/pull/1) (`P0.1` — Gerador base de tickets sintéticos, validado e pronto para execução no Google Colab).
