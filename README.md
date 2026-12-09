# Helpdesk Analytics & AI

Projeto de estudo em Engenharia de Dados, Power BI (`.pbip`), Machine Learning e IA aplicada a operações de suporte, construído em Pull Requests incrementais com testes em `pytest`.

Todos os dados gerados e analisados neste repositório são sintéticos (`Faker` e regras estatísticas). Nenhum dado real de cliente ou empresa é usado.

## Estrutura

- `src/helpdesk/`: módulos Python do gerador, limpeza e pipeline.
- `tests/`: suíte de testes automatizados (`pytest`).
- `bi/`: projeto Power BI em formato `.pbip` (TMDL e PBIR).
- `docs/`: arquitetura, decisões e mapa de Pull Requests.

## Como rodar

```bash
pip install -r requirements.txt
pytest -v
```

O mapa das entregas está em [docs/TRILHA-PRS.md](docs/TRILHA-PRS.md), as decisões em [docs/ARQUITETURA-E-DECISOES.md](docs/ARQUITETURA-E-DECISOES.md) e o modelo de BI em [bi/README.md](bi/README.md).
