# Helpdesk Analytics & AI

Pipeline de análise de uma central de suporte, feito com tickets sintéticos: gerar os dados, limpar, medir SLA e avaliar recursos de LLM contra um conjunto fixo de casos de teste.

Todos os dados deste repositório são sintéticos (`Faker` e regras estatísticas). Nenhum dado real de cliente ou empresa é usado.

## Estado

Projeto no início. A tabela diz o que roda hoje e o que está planejado. Ela é atualizada no mesmo pull request que muda o código.

| Área | Estado | Como conferir |
|---|---|---|
| Estrutura do projeto e execução dos testes | Feito | `pytest -v` |
| Gerador de tickets sintéticos (`src/helpdesk/generator.py`) | Feito | `pytest -v` e `notebooks/01_gerador_de_tickets.ipynb` |
| CI nos pull requests (GitHub Actions) | Feito | aba Actions |
| Sazonalidade, regras de SLA e CSAT | Planejado | |
| Limpeza dos dados (bronze para silver) | Planejado | |
| Recursos de LLM com avaliação (saída em JSON, checagens determinísticas) | Planejado | |
| Modelo estrela e projeto Power BI (`.pbip`) | Planejado | |

## Como rodar

```bash
pip install -r requirements.txt
pip install -e .
pytest -v
```

Requer Python 3.11 ou mais novo.

## Exemplo

```python
from helpdesk.generator import gerar_lote_tickets

df = gerar_lote_tickets(qtd=3, semente=42)
print(df.to_string(index=False))
```

| ticket_id | criado_em | cliente_nome | canal | fila | prioridade | status |
|---|---|---|---|---|---|---|
| TCK-00001 | 2026-01-21 11:00:00 | Brenda Alves | Portal | Integracao | Baixa | Fechado |
| TCK-00002 | 2026-01-24 11:00:00 | Sra. Isabelly Câmara | Portal | Infraestrutura | Media | Resolvido |
| TCK-00003 | 2026-01-03 14:00:00 | Cauã Rocha | Email | Infraestrutura | Media | Fechado |

Os nomes podem mudar conforme a versão do Faker; o resto depende só da semente.

## Estrutura

- `src/helpdesk/`: pacote Python.
- `tests/`: testes com `pytest`.
- `notebooks/`: análises exploratórias em Jupyter (`01_gerador_de_tickets.ipynb`).
- `bi/`: notas do projeto Power BI (o `.pbip` ainda não está no repositório).
- `docs/`: arquitetura e decisões.

## Como é construído

Cada mudança entra por uma branch e um pull request, com testes. As decisões ficam em [docs/ARQUITETURA-E-DECISOES.md](docs/ARQUITETURA-E-DECISOES.md).

## Resultados

Ainda não há. Esta seção vai trazer a tabela de avaliação (casos de teste, taxa de acerto, custo por execução) quando o primeiro recurso de LLM for mergeado, com o comando que reproduz cada número.
