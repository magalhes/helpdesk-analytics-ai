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


def gerar_ticket_base(
    numero: int,
    rng: random.Random,
    fake: Faker,
    data_base: datetime,
) -> dict:
    """Gera um ticket sintético no formato do produto."""
    raise NotImplementedError


def gerar_lote_tickets(qtd: int = 100, semente: int = 42) -> pd.DataFrame:
    """Gera um DataFrame com `qtd` tickets sintéticos reprodutíveis pela `semente`."""
    raise NotImplementedError
