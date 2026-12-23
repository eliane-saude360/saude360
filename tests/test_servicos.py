from datetime import date, datetime, timedelta

import pytest

from saude360.modelos import (
    ClassificacaoRisco,
    Paciente,
    TipoUnidade,
    UnidadeSaude,
)
from saude360.servicos import AgendaUBS, FilaUPA


def paciente(nome="Maria Exemplo"):
    return Paciente(nome=nome, data_nascimento=date(1960, 5, 10))


def test_ubs_agenda_sem_conflito():
    ubs = UnidadeSaude(nome="UBS Central", tipo=TipoUnidade.POSTO_DE_SAUDE)
    agenda = AgendaUBS(ubs)
    quando = datetime(2027, 1, 10, 9, 0)

    consulta = agenda.agendar(paciente(), "Dra. Exemplo", "Clínica geral", quando)
    assert consulta.local == "UBS Central"
    assert agenda.consultas_do_dia(quando.date()) == [consulta]

    # Mesmo profissional, horário sobreposto: deve recusar.
    with pytest.raises(ValueError):
        agenda.agendar(
            paciente("João Exemplo"),
            "Dra. Exemplo",
            "Clínica geral",
            quando + timedelta(minutes=15),
        )

    # Depois do horário ocupado, agenda normalmente.
    outra = agenda.agendar(
        paciente("João Exemplo"),
        "Dra. Exemplo",
        "Clínica geral",
        quando + timedelta(minutes=30),
    )
    assert outra in agenda.consultas


def test_upa_fila_por_risco_e_chegada():
    upa = UnidadeSaude(nome="UPA Norte", tipo=TipoUnidade.UPA)
    fila = FilaUPA(upa)
    base = datetime(2027, 1, 10, 8, 0)

    verde = fila.registrar_chegada(paciente("Verde"), "dor leve", base)
    fila.classificar(verde, ClassificacaoRisco.VERDE)

    laranja = fila.registrar_chegada(
        paciente("Laranja"), "dor no peito", base + timedelta(minutes=10)
    )
    fila.classificar(laranja, ClassificacaoRisco.LARANJA)

    amarelo = fila.registrar_chegada(
        paciente("Amarelo"), "febre alta", base + timedelta(minutes=5)
    )
    fila.classificar(amarelo, ClassificacaoRisco.AMARELO)

    # Laranja passa na frente, mesmo chegando depois.
    assert [a.paciente.nome for a in fila.ordem_da_fila()] == [
        "Laranja",
        "Amarelo",
        "Verde",
    ]

    chamado = fila.chamar_proximo(profissional="Dr. Exemplo")
    assert chamado is laranja
    fila.finalizar(chamado, "observação")
    assert fila.finalizados == [laranja]
    assert fila.proximo() is amarelo
