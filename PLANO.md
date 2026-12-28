# Saude360 — plano inicial

## Fase 1 — Fundação (agora)
- [x] Estrutura do projeto em Python
- [x] Modelos iniciais: Paciente, Consulta, Exame, Medicamento
- [x] Primeiro uso definido: posto de saúde (UBS) e UPA, com o paciente no centro
- [x] Fluxo da UBS: agendamento sem choque de horário e consultas do dia (cadastro e retorno seguem na fase 2)
- [x] Fluxo da UPA: chegada, classificação de risco por cores, fila por prioridade, chamada e desfecho
- [x] Criar conta no GitHub e publicar como open source (licença MIT) — https://github.com/eliane-saude360/saude360

## Fase 2 — Primeira versão utilizável
- [ ] Cadastro e login do paciente
- [x] Resumo do paciente (base da tela inicial): próximas consultas, medicamentos de hoje, exames recentes
- [ ] Tela inicial simples para o paciente usar no celular ou computador
- [ ] Lembretes de medicamento e consulta
- [ ] Banco de dados (começar com SQLite, evoluir para PostgreSQL)

## Fase 3 — Cuidado e privacidade
- [ ] Consentimento do paciente para compartilhar dados (LGPD)
- [ ] Registro de quem acessou o prontuário
- [ ] Backup e criptografia dos dados sensíveis

## Fase 4 — Comunidade open source
- [ ] Documentação em português para colaboradores
- [ ] Primeiras contribuições externas
- [ ] No futuro, avaliar programas de apoio a projetos open source

## Perguntas para decidir com a Eliane
1. ~~Quem é o primeiro usuário do Saude360?~~ Posto de saúde (UBS) e UPA, com o paciente no centro.
2. O foco inicial é lembrete de remédio, consultas, exames ou prontuário completo?
3. Vai funcionar no celular, no computador ou nos dois?
