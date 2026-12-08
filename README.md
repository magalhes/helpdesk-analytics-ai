# Helpdesk Analytics & AI

Plataforma evolutiva de Engenharia de Dados, Business Intelligence (**Power BI `.pbip`**) e IA Aplicada para operações de suporte — construída de ponta a ponta por **Pull Requests incrementais** com testes automatizados (`pytest`) e CI no GitHub Actions.

> **Aviso de dados:** 100% dos dados gerados e analisados neste repositório são **sintéticos** (`Faker` + regras estatísticas e LLMs em dados fictícios). Nenhum dado real de cliente ou organização é utilizado.

## Arquitetura Evolutiva

```mermaid
flowchart LR
  P0["PR #01–03<br/>Gerador Sintético<br/>(Faker + LLM)"] --> KDD["PR #04<br/>Limpeza KDD<br/>(Bronze -> Silver)"]
  KDD --> GOLD["PR #05+<br/>Modelo Estrela<br/>(DuckDB / Parquet)"]
  GOLD --> BI["Power BI .pbip<br/>(TMDL + PBIR)"]
  GOLD --> ML["Fase 3<br/>Previsão de SLA<br/>(ML)"]
  P0 --> AI["Fases 4–6<br/>Classificação, RAG<br/>& Agente Auditor"]
  ML --> API["Fase 7<br/>FastAPI + Docker<br/>+ FinOps"]
  AI --> API
```

## Roadmap de Pull Requests

| PR | Módulo / Entrega | Status |
|---|---|---|
| [PR #01](https://github.com/magalhes/helpdesk-analytics-ai/pull/1) | `P0.1` — Gerador base de tickets sintéticos | Em andamento (Draft) · [Abrir Lab no Colab](https://colab.research.google.com/github/magalhes/helpdesk-analytics-ai/blob/pr/p0-1-gerador-base/labs/aula-P0.1-gerador-tickets-base.ipynb) |
| `PR #02` | `P0.2` — Sazonalidade, picos, SLA causal e CSAT | Planejada |
| `PR #03` | `L0.3` — Descrições em PT-BR via API Gemini + sujeira controlada | Planejada |
| `PR #04` | `P0.3` — Pipeline de limpeza KDD (`bronze -> silver`) | Planejada |
| `PR #05` | `BI.1` — Modelo Estrela + Power BI `.pbip` v1 (Visão Executiva) | Planejada |

O mapa completo das fases está em [docs/TRILHA-PRS.md](docs/TRILHA-PRS.md), as decisões de arquitetura em [docs/ARQUITETURA-E-DECISOES.md](docs/ARQUITETURA-E-DECISOES.md) e o contrato do BI em [bi/README.md](bi/README.md).

## Como rodar os testes localmente

```bash
pip install -r requirements.txt
pytest -v
```
