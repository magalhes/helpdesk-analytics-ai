# Helpdesk Analytics & AI

Pipeline de análise de uma central de suporte, feito com tickets sintéticos: gerar os dados, limpar, medir SLA e avaliar recursos de LLM contra um conjunto fixo de casos de teste.

Todos os dados deste repositório são sintéticos (`Faker` e regras estatísticas). Nenhum dado real de cliente ou empresa é usado.

## Estado

Projeto no início. A tabela diz o que roda hoje e o que está planejado. Ela é atualizada no mesmo pull request que muda o código.

| Área | Estado | Como conferir |
|---|---|---|
| Estrutura do projeto e execução dos testes | Feito | `pytest -v` |
| Gerador de tickets sintéticos (`src/helpdesk/generator.py`) | Em andamento, pull request #2 | ainda não está na `main` |
| CI nos pull requests (GitHub Actions) | Em andamento, pull request #2 | ainda não está na `main` |
| Sazonalidade, regras de SLA e CSAT | Planejado | |
| Limpeza dos dados (bronze para silver) | Planejado | |
| Recursos de LLM com avaliação (saída em JSON, checagens determinísticas) | Planejado | |
| Modelo estrela e projeto Power BI (`.pbip`) | Planejado | |

## Como rodar

```bash
pip install -r requirements.txt
pytest -v
```

Requer Python 3.11 ou mais novo.

## Estrutura

- `src/helpdesk/`: pacote Python.
- `tests/`: testes com `pytest`.
- `bi/`: notas do projeto Power BI (o `.pbip` ainda não está no repositório).
- `docs/`: arquitetura e decisões.

## Como é construído

Cada mudança entra por uma branch e um pull request, com testes. As decisões ficam em [docs/ARQUITETURA-E-DECISOES.md](docs/ARQUITETURA-E-DECISOES.md).

## Resultados

Ainda não há. Esta seção vai trazer a tabela de avaliação (casos de teste, taxa de acerto, custo por execução) quando o primeiro recurso de LLM for mergeado, com o comando que reproduz cada número.
