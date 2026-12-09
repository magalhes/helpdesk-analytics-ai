# Trilha de Pull Requests

Cada etapa do projeto entra por branch e Pull Request validado pelo `pytest` no GitHub Actions.

## Bloco Inicial (Fase 0 + BI v1)

| PR | Escopo |
|---|---|
| [PR #01](https://github.com/magalhes/helpdesk-analytics-ai/pull/1) | Gerador base de tickets sintéticos (`Faker` e `random.Random`, semente fixa, colunas base e pesos) e CI com `pytest`. |
| `PR #02` | Sazonalidade semanal, picos plantados, tempos de resposta/resolução, regra causal de SLA e CSAT (`numpy`). |
| `PR #03` | Assuntos e descrições sintéticas em PT-BR via API de LLM (JSON validado, log de tokens e custo) e sujeira controlada na camada `bronze`. |
| `PR #04` | Pipeline `bronze -> silver` (`cleaning.py`) com limpeza de nulos, duplicatas, textos e datas e testes no `pytest`. |
| `PR #05` | Modelagem estrela (`gold`) e Power BI `.pbip` v1 (Visão Executiva) em TMDL/PBIR. |

## Fases 1 a 7

- Fase 1 (Estatística e Visualização): métricas em NumPy, decomposição STL e detecção de anomalias por z-score robusto/MAD (Aba 2 do `.pbip`).
- Fase 2 (Pipeline, SQL e LGPD): anonimização, carga idempotente em DuckDB/Parquet, KPIs SQL com window functions e Texto para SQL (camada Gold).
- Fase 3 (Machine Learning): validação temporal, regressão logística, gradient boosting para previsão de estouro de SLA (`PR-AUC`) e explicabilidade (Aba 3 do `.pbip`).
- Fase 4 (NLP e Embeddings): classificação de texto com TF-IDF, Embeddings e LLM (Aba 4 do `.pbip`).
- Fase 5 (RAG): RAG com golden dataset, `Hit Rate` e `MRR` (Aba 4 do `.pbip`).
- Fase 6 (Agentes e Fine-tuning): agente auditor read-only e fine-tuning (Aba 5 do `.pbip`).
- Fase 7 (API, Docker e FinOps): `FastAPI`, `Docker` e telemetria de custo e latência (Aba 5 do `.pbip`).

## Verificações de cada PR

- Código modular e tipado em `src/helpdesk/`.
- Suíte `pytest -v` passando localmente e no GitHub Actions.
- Revisão final para manter apenas dados sintéticos, sem dados pessoais ou credenciais.
