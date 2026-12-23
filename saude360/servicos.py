"""Serviços do Saude360: agenda da UBS e fila da UPA.

Os dois fluxos trabalham juntos sobre o mesmo paciente:
- UBS (posto de saúde): agendamento de consultas sem choque de horário.
- UPA (urgência): fila por classificação de risco (cor) e ordem de chegada.
"""

from datetime import datetime, timedelta

from .modelos import (
    Atendimento,
    ClassificacaoRisco,
    Consulta,
    Paciente,
    TipoUnidade,
    UnidadeSaude,
)


class AgendaUBS:
    """Agenda de consultas de um posto de saúde (UBS)."""

    def __init__(self, unidade: UnidadeSaude, duracao_padrao_min: int = 30):
        if unidade.tipo is not TipoUnidade.POSTO_DE_SAUDE:
            raise ValueError("A agenda da UBS exige uma unidade do tipo posto de saúde.")
        self.unidade = unidade
        self.duracao_padrao = timedelta(minutes=duracao_padrao_min)
        self.consultas: list[Consulta] = []

    def _tem_conflito(self, profissional: str, quando: datetime) -> bool:
        fim = quando + self.duracao_padrao
        for consulta in self.consultas:
            if consulta.profissional != profissional:
                continue
            inicio_existente = consulta.quando
            fim_existente = inicio_existente + self.duracao_padrao
            if quando < fim_existente and inicio_existente < fim:
                return True
        return False

    def agendar(
        self,
        paciente: Paciente,
        profissional: str,
        especialidade: str,
        quando: datetime,
        observacoes: str = "",
    ) -> Consulta:
        """Agenda uma consulta; recusa choque de horário do profissional."""
        if self._tem_conflito(profissional, quando):
            raise ValueError(
                f"{profissional} já tem consulta nesse horário na {self.unidade.nome}."
            )
        consulta = Consulta(
            paciente=paciente,
            profissional=profissional,
            especialidade=especialidade,
            quando=quando,
            local=self.unidade.nome,
            observacoes=observacoes,
        )
        self.consultas.append(consulta)
        paciente.consultas.append(consulta)
        return consulta

    def cancelar(self, consulta: Consulta) -> None:
        if consulta in self.consultas:
            self.consultas.remove(consulta)
        if consulta in consulta.paciente.consultas:
            consulta.paciente.consultas.remove(consulta)

    def consultas_do_dia(self, dia) -> list[Consulta]:
        return sorted(
            (c for c in self.consultas if c.quando.date() == dia),
            key=lambda c: c.quando,
        )


class FilaUPA:
    """Fila de atendimento de uma UPA, por risco e ordem de chegada."""

    def __init__(self, unidade: UnidadeSaude):
        if unidade.tipo is not TipoUnidade.UPA:
            raise ValueError("A fila da UPA exige uma unidade do tipo UPA.")
        self.unidade = unidade
        self.aguardando: list[Atendimento] = []
        self.finalizados: list[Atendimento] = []

    def registrar_chegada(
        self,
        paciente: Paciente,
        motivo: str = "",
        chegada: datetime | None = None,
    ) -> Atendimento:
        atendimento = Atendimento(
            paciente=paciente,
            unidade=self.unidade,
            chegada=chegada or datetime.now(),
            motivo=motivo,
        )
        self.aguardando.append(atendimento)
        return atendimento

    def classificar(
        self, atendimento: Atendimento, classificacao: ClassificacaoRisco
    ) -> Atendimento:
        """Define a cor da classificação de risco do paciente."""
        atendimento.classificacao = classificacao
        return atendimento

    def ordem_da_fila(self) -> list[Atendimento]:
        """Quem deve ser atendido primeiro: cor mais grave, depois chegada."""
        return sorted(
            self.aguardando,
            key=lambda a: (a.prioridade, a.chegada),
        )

    def proximo(self) -> Atendimento | None:
        fila = self.ordem_da_fila()
        return fila[0] if fila else None

    def chamar_proximo(self, profissional: str = "") -> Atendimento | None:
        atendimento = self.proximo()
        if atendimento is None:
            return None
        self.aguardando.remove(atendimento)
        atendimento.profissional = profissional
        return atendimento

    def finalizar(self, atendimento: Atendimento, desfecho: str) -> Atendimento:
        """Registra o desfecho: alta, observação, encaminhamento etc."""
        atendimento.desfecho = desfecho
        if atendimento in self.aguardando:
            self.aguardando.remove(atendimento)
        self.finalizados.append(atendimento)
        return atendimento
