from datetime import datetime
import random

from faker import Faker

from helpdesk.generator import (
    CANAIS,
    DATA_BASE,
    FILAS,
    PESOS_PRIORIDADE,
    PRIORIDADES,
    STATUS_INICIAIS,
    formatar_id,
    gerar_lote_tickets,
    gerar_ticket_base,
)


def test_formatar_id():
    assert formatar_id(7) == "TCK-00007"
    assert formatar_id(123) == "TCK-00123"


def test_gerar_ticket_base_chaves_e_valores():
    rng = random.Random(42)
    fake = Faker("pt_BR")
    fake.seed_instance(42)
    ticket = gerar_ticket_base(1, rng, fake, DATA_BASE)

    chaves_esperadas = [
        "ticket_id",
        "criado_em",
        "cliente_nome",
        "canal",
        "fila",
        "prioridade",
        "status",
    ]
    assert list(ticket.keys()) == chaves_esperadas
    assert ticket["ticket_id"] == "TCK-00001"
    assert isinstance(ticket["cliente_nome"], str) and len(ticket["cliente_nome"]) > 0
    assert ticket["canal"] in CANAIS
    assert ticket["fila"] in FILAS
    assert ticket["prioridade"] in PRIORIDADES
    assert ticket["status"] in STATUS_INICIAIS


def test_reprodutibilidade_por_semente():
    lote_a = gerar_lote_tickets(qtd=30, semente=42)
    lote_b = gerar_lote_tickets(qtd=30, semente=42)
    lote_c = gerar_lote_tickets(qtd=30, semente=99)

    assert lote_a.equals(lote_b)
    assert not lote_a.equals(lote_c)


def test_tamanho_e_ids_unicos():
    lote = gerar_lote_tickets(qtd=50, semente=42)

    assert len(lote) == 50
    assert lote["ticket_id"].nunique() == 50
    assert lote["ticket_id"].iloc[0] == "TCK-00001"
    assert lote["ticket_id"].iloc[-1] == "TCK-00050"


def test_datas_dentro_de_janeiro_2026():
    lote = gerar_lote_tickets(qtd=200, semente=42)
    datas = [datetime.strptime(valor, "%Y-%m-%d %H:%M:%S") for valor in lote["criado_em"]]
    limite_superior = datetime(2026, 1, 31, 7, 0, 0)

    assert all(DATA_BASE <= data <= limite_superior for data in datas)


def test_proporcao_prioridades_em_mil_tickets():
    lote = gerar_lote_tickets(qtd=1000, semente=42)
    proporcoes = lote["prioridade"].value_counts(normalize=True)

    # Folga de 5 pontos percentuais para cobrir a variação natural de 1000 sorteios.
    for prioridade, peso in zip(PRIORIDADES, PESOS_PRIORIDADE):
        assert abs(proporcoes[prioridade] - peso) <= 0.05
