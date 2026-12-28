"""Gerador base de tickets sintéticos."""
from __future__ import annotations

import random
from datetime import datetime, timedelta

import pandas as pd
from faker import Faker

CANAIS = ["Portal", "Email", "Chat", "Telefone"]
PRIORIDADES = ["Baixa", "Media", "Alta", "Critica"]
PESOS_PRIORIDADE = [0.40, 0.40, 0.15, 0.05]
FILAS = ["Financeiro", "Acesso", "Integracao", "Relatorios", "Infraestrutura"]
STATUS_INICIAIS = ["Resolvido", "Fechado", "Em Atendimento", "Aberto"]

DATA_BASE = datetime(2026, 1, 1, 8, 0, 0)


def formatar_id(numero: int) -> str:
    """Formata o identificador sequencial do ticket com cinco dígitos."""
    return f"TCK-{numero:05d}"


def gerar_ticket_base(
    numero: int,
    rng: random.Random,
    fake: Faker,
    data_base: datetime,
) -> dict:
    """Gera um ticket sintético no formato do produto."""
    deslocamento = timedelta(days=rng.randint(0, 29), hours=rng.randint(0, 23))
    criado_em = (data_base + deslocamento).strftime("%Y-%m-%d %H:%M:%S")
    return {
        "ticket_id": formatar_id(numero),
        "criado_em": criado_em,
        "cliente_nome": fake.name(),
        "canal": rng.choice(CANAIS),
        "fila": rng.choice(FILAS),
        "prioridade": rng.choices(PRIORIDADES, weights=PESOS_PRIORIDADE, k=1)[0],
        "status": rng.choice(STATUS_INICIAIS),
    }


def gerar_lote_tickets(qtd: int = 100, semente: int = 42) -> pd.DataFrame:
    """Gera um DataFrame com `qtd` tickets sintéticos reprodutíveis pela `semente`."""
    rng = random.Random(semente)
    fake = Faker("pt_BR")
    fake.seed_instance(semente)
    tickets = [
        gerar_ticket_base(numero, rng, fake, DATA_BASE)
        for numero in range(1, qtd + 1)
    ]
    return pd.DataFrame(tickets)
