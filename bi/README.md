# Camada BI — Power BI Projeto (`.pbip`)

Este diretório armazena o painel oficial do produto em formato **`.pbip` (TMDL + PBIR)** — arquivos de texto puro que permitem controle de versão granular, diff de medidas DAX e revisão de modelo estrela diretamente nas Pull Requests.

## Modelo Estrela Alvo (PR #05 — BI v1)

- **Fato:** `FatoTickets` (grão: 1 linha por ticket sintético).
- **Dimensões:** `DimCalendario`, `DimFila`, `DimCanal`, `DimPrioridade`.

## Evolução das Abas por Fase

1. **Aba 1 (Fase 0 / PR #05):** Visão Executiva — volume, backlog, SLA, tempo médio de resolução e CSAT.
2. **Aba 2 (Fase 1):** Tendências e Anomalias — decomposição semanal, z-score robusto/MAD e alertas.
3. **Aba 3 (Fase 3):** Risco Preditivo de SLA — probabilidade de estouro, importância de variáveis e recall.
4. **Aba 4 (Fases 4–5):** Classificação de Texto e Qualidade de RAG — F1-macro, Hit Rate e MRR.
5. **Aba 5 (Fases 6–7):** Observabilidade e FinOps de IA — tokens, latência e custo por chamada.
