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
  tests/
    test_modelos.py
  README.md
  PLANO.md
```

## Próximos passos

Ver `PLANO.md`.
