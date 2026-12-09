# Camada BI (Power BI .pbip)

Este diretório guarda o painel do projeto em formato `.pbip` (TMDL e PBIR), em arquivos de texto que permitem diff de medidas DAX e revisão do modelo no Git.

Modelo estrela alvo (etapa 5): fato `FatoTickets` (1 linha por ticket sintético) e dimensões `DimCalendario`, `DimFila`, `DimCanal` e `DimPrioridade`.

## Abas por fase

1. Aba 1 (Fase 0, etapa 5): Visão Executiva, com volume, backlog, SLA, tempo médio de resolução e CSAT.
2. Aba 2 (Fase 1): Tendências e Anomalias, com decomposição semanal, z-score robusto/MAD e alertas.
3. Aba 3 (Fase 3): Risco Preditivo de SLA, com probabilidade de estouro, importância de variáveis e recall.
4. Aba 4 (Fases 4 e 5): Classificação de Texto e Qualidade de RAG, com F1-macro, Hit Rate e MRR.
5. Aba 5 (Fases 6 e 7): Observabilidade e FinOps de IA, com tokens, latência e custo por chamada.
