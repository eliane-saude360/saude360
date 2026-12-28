"""Painel do paciente do Saude360.

Reúne, em um só lugar e em linguagem simples, o que o paciente
precisa ver hoje: próximas consultas, medicamentos do dia e
exames recentes. Nada aqui compartilha dados: o painel só lê o
que já pertence ao paciente.
"""

from datetime import datetime

from .modelos import Paciente


def medicamentos_do_dia(paciente: Paciente) -> list[dict]:
    """Horários de hoje dos medicamentos ativos, em ordem de horário."""
    itens = []
    for medicamento in paciente.medicamentos:
        if not medicamento.ativo:
            continue
        for horario in medicamento.horarios:
            itens.append(
                {
                    "horario": horario,
                    "nome": medicamento.nome,
                    "dose": medicamento.dose,
                }
            )
    return sorted(itens, key=lambda item: item["horario"])


def exames_recentes(paciente: Paciente, limite: int = 3) -> list:
    """Exames mais recentes primeiro."""
    return sorted(
        paciente.exames,
        key=lambda exame: exame.data_realizacao,
        reverse=True,
    )[:limite]


def resumo_do_paciente(paciente: Paciente, agora: datetime | None = None) -> dict:
    """Resumo simples para a tela inicial do paciente."""
    agora = agora or datetime.now()
    proximas = sorted(
        (c for c in paciente.consultas if c.quando >= agora),
        key=lambda c: c.quando,
    )
    return {
        "nome": paciente.nome,
        "idade": paciente.idade,
        "proximas_consultas": proximas,
        "medicamentos_hoje": medicamentos_do_dia(paciente),
        "exames_recentes": exames_recentes(paciente),
        "compartilhamento_autorizado": paciente.consentimento_compartilhar,
    }
