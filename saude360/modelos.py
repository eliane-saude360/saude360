"""Modelos iniciais do Saude360.

O paciente é o ponto principal: consultas, exames e medicamentos
sempre pertencem a um paciente.
"""

from dataclasses import dataclass, field
from datetime import date, datetime
from enum import Enum


@dataclass
class Paciente:
    nome: str
    data_nascimento: date
    telefone: str = ""
    email: str = ""
    consentimento_compartilhar: bool = False
    consultas: list = field(default_factory=list)
    exames: list = field(default_factory=list)
    medicamentos: list = field(default_factory=list)

    @property
    def idade(self) -> int:
        hoje = date.today()
        anos = hoje.year - self.data_nascimento.year
        if (hoje.month, hoje.day) < (
            self.data_nascimento.month,
            self.data_nascimento.day,
        ):
            anos -= 1
        return anos

    def proximas_consultas(self) -> list:
        agora = datetime.now()
        return sorted(
            (c for c in self.consultas if c.quando >= agora),
            key=lambda c: c.quando,
        )


@dataclass
class Consulta:
    paciente: Paciente
    profissional: str
    especialidade: str
    quando: datetime
    local: str = ""
    observacoes: str = ""


@dataclass
class Exame:
    paciente: Paciente
    tipo: str
    data_realizacao: date
    resultado: str = ""
    arquivo: str = ""


@dataclass
class Medicamento:
    paciente: Paciente
    nome: str
    dose: str
    horarios: list = field(default_factory=list)  # ex.: ["08:00", "20:00"]
    ativo: bool = True


class TipoUnidade(Enum):
    POSTO_DE_SAUDE = "posto_de_saude"  # UBS
    UPA = "upa"


class ClassificacaoRisco(Enum):
    """Cores usuais da classificação de risco na urgência."""

    VERMELHO = 1  # emergência, atendimento imediato
    LARANJA = 2  # muito urgente
    AMARELO = 3  # urgente
    VERDE = 4  # pouco urgente
    AZUL = 5  # não urgente


@dataclass
class UnidadeSaude:
    nome: str
    tipo: TipoUnidade
    endereco: str = ""


@dataclass
class Atendimento:
    paciente: Paciente
    unidade: UnidadeSaude
    chegada: datetime
    motivo: str = ""
    classificacao: ClassificacaoRisco | None = None
    profissional: str = ""
    desfecho: str = ""  # ex.: alta, encaminhamento, observação

    @property
    def prioridade(self) -> int:
        """Menor número = atendido antes. Sem classificação vai para o fim."""
        if self.classificacao is None:
            return 99
        return self.classificacao.value
