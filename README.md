# Saude360

Software de saúde em Python, com o **paciente como ponto principal**,
voltado primeiro para **posto de saúde (UBS) e UPA**.

> Projeto novo, em fase inicial. A ideia é construir como open source,
> com cuidado especial com privacidade e com a LGPD desde o começo.

## Ideia central

Tudo gira em torno do paciente:

- **Paciente** — cadastro, contato e consentimento
- **Prontuário** — histórico de saúde em um só lugar
- **Consultas** — agendamento e lembretes
- **Exames** — resultados organizados por data
- **Medicamentos** — o que toma, dose e horários
- **Cuidadores e família** — quem pode acompanhar, com permissão do paciente

## Princípios

1. O paciente é dono dos próprios dados.
2. Nada é compartilhado sem consentimento claro.
3. Linguagem simples, tudo em português.
4. Acessível para pessoas idosas e com pouca familiaridade com tecnologia.

## Estrutura inicial

```
saude360/
  saude360/
    __init__.py
    modelos.py      # Paciente, Consulta, Exame, Medicamento
    servicos.py     # AgendaUBS (agenda do posto) e FilaUPA (fila por risco)
    painel.py       # resumo do paciente: consultas, remédios do dia, exames
  tests/
    test_modelos.py
    test_servicos.py
    test_painel.py
  README.md
  PLANO.md
```

## O que já funciona

- **UBS:** agenda de consultas que recusa choque de horário do profissional,
  com cancelamento e lista de consultas do dia.
- **UPA:** registro de chegada, classificação de risco por cores
  (vermelho, laranja, amarelo, verde, azul) e fila automática por
  gravidade e ordem de chegada, com chamada e registro de desfecho.
- **Painel do paciente:** próximas consultas, medicamentos do dia em
  ordem de horário e exames recentes, em um resumo só.

## Próximos passos

Ver `PLANO.md`.
