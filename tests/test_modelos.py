from datetime import date, datetime, timedelta

from saude360.modelos import Consulta, Paciente


def test_paciente_e_o_centro():
    paciente = Paciente(nome="Maria Exemplo", data_nascimento=date(1960, 5, 10))
    consulta = Consulta(
        paciente=paciente,
        profissional="Dra. Exemplo",
        especialidade="Clínica geral",
        quando=datetime.now() + timedelta(days=7),
    )
    paciente.consultas.append(consulta)

    assert paciente.idade >= 60
    assert paciente.proximas_consultas() == [consulta]
    assert paciente.consentimento_compartilhar is False
