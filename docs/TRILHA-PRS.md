# Trilha Convergente por Pull Requests

Todo estudo de Engenharia de Dados, Estatística, Machine Learning, IA Aplicada e Power BI neste projeto nasce como uma **branch + Pull Request** testada pelo `pytest` no GitHub Actions.

## Bloco Inicial (Fase 0 + BI v1)

| PR | Missão | Escopo |
|---|---|---|
| `PR #01` | `P0.1` | Gerador base de tickets sintéticos (`Faker` + `random.Random`, semente fixa, colunas base e pesos) + CI `pytest`. |
| `PR #02` | `P0.2` | Sazonalidade semanal, picos plantados, tempos de resposta/resolução, regra causal de SLA e CSAT (`numpy`). |
| `PR #03` | `L0.3` | Geração de assuntos e descrições sintéticas em PT-BR via API Gemini (`google-genai`, JSON validado + log de tokens/custo) + sujeira controlada na camada `bronze`. |
| `PR #04` | `P0.3 / KDD` | Pipeline `bronze -> silver` (`cleaning.py`) com limpeza de nulos, duplicatas, textos e datas + testes de qualidade no `pytest`. |
| `PR #05` | `BI.1` | Modelagem Estrela (`gold`) + Power BI `.pbip` v1 (Visão Executiva) em TMDL/PBIR + captura de tela no `README.md`. |

## Evolução Contínua (Fases 1 a 7)

- **Fase 1 (Estatística e Visualização):** métricas em NumPy, decomposição STL e detecção de anomalias por z-score robusto/MAD → **Aba 2 no `.pbip`**.
- **Fase 2 (Pipeline, SQL e LGPD):** anonimização, carga idempotente em DuckDB/Parquet, KPIs SQL com window functions e Texto→SQL → **Camada Gold SQL/Parquet**.
- **Fase 3 (Machine Learning):** validação temporal, regressão logística do zero, gradient boosting para previsão de estouro de SLA (`PR-AUC`) e explicabilidade → **Aba 3 no `.pbip`**.
- **Fases 4 e 5 (NLP, Embeddings e RAG):** classificação por texto (TF-IDF × Embeddings × LLM) e RAG com golden dataset (`Hit Rate`, `MRR`) → **Aba 4 no `.pbip`**.
- **Fases 6 e 7 (Agentes, API, Docker e FinOps):** agente auditor read-only, fine-tuning, `FastAPI` + `Docker` e telemetria de custo/latência → **Aba 5 no `.pbip`**.
