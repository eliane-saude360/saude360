from datetime import date, datetime, timedelta

from saude360.modelos import Consulta, Exame, Medicamento, Paciente
from saude360.painel import resumo_do_paciente


def test_resumo_do_paciente():
    paciente = Paciente(nome="Maria Exemplo", data_nascimento=date(1960, 5, 10))
    agora = datetime(2027, 1, 10, 8, 0)

    consulta_futura = Consulta(
        paciente=paciente,
        profissional="Dra. Exemplo",
        especialidade="Clínica geral",
        quando=agora + timedelta(days=2),
        local="UBS Central",
    )
    consulta_passada = Consulta(
        paciente=paciente,
        profissional="Dra. Exemplo",
        especialidade="Retorno",
        quando=agora - timedelta(days=30),
        local="UBS Central",
    )
    paciente.consultas.extend([consulta_passada, consulta_futura])

    paciente.medicamentos.extend(
        [
            Medicamento(paciente, "Remédio B", "1 comprimido", ["20:00", "08:00"]),
            Medicamento(paciente, "Remédio antigo", "1 comprimido", ["09:00"], ativo=False),
        ]
    )
    paciente.exames.extend(
        [
            Exame(paciente, "Hemograma", date(2026, 11, 1)),
            Exame(paciente, "Glicemia", date(2027, 1, 5)),
        ]
    )

    resumo = resumo_do_paciente(paciente, agora=agora)

    assert resumo["proximas_consultas"] == [consulta_futura]
    assert [m["horario"] for m in resumo["medicamentos_hoje"]] == ["08:00", "20:00"]
    assert [e.tipo for e in resumo["exames_recentes"]] == ["Glicemia", "Hemograma"]
    # Sem consentimento, nada é compartilhado.
    assert resumo["compartilhamento_autorizado"] is False
