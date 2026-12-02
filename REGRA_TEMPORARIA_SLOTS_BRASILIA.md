# REGRA DE SLOTS — BRASÍLIA (BSB)

Fonte: documento "Regras de agenda, Brasília (BSB), PG Med" (02/12/2026). Implementação: `pipeline/regras_slots_unica.json` > `regras_por_unidade.BSB` (tabelas próprias de BSB; as de SP não valem aqui).

## Como funciona (valem as 3 filiais)
- Capacidade da prática = **só pacientes regulares/dia** da tabela. Buffer e extras do Raul **nunca** entram; overbooking das tabelas não entra.
- Vale para a **regra atual e para todo o histórico** da filial (RDS e planilha antiga `checklist-captacao.xlsx`).
- Linha **sem regra** na tabela: RDS = regulares do Raul (sem buffer/extra); planilha antiga = fica como está.
- Dermatologia **M1 e M20** (módulos teóricos, sem prática com paciente): sem regra, em todas as filiais.
- Só `agendas-pac-real` e `agendas_pgmed` usam estas regras (`coord_mandic_pgmed` não).
- Atualizado em 02/12/2026.

## Regulares por dia
| Especialidade | Pacientes/dia |
|---|---|
| Endocrinologia | 12 |
| Oftalmologia | 18 |
| Psiquiatria | 21 |

Sem regra em BSB (ficam com regulares do Raul / planilha): Neuropediatria, Nutrologia, Pediatria, Psiquiatria Infantil, Tricologia, Dermatologia Cirúrgica e One.
**A confirmar:** o texto da regra cita 18 pac/dia para Endocrinologia e Psiquiatria, mas a grade de horários soma 12 e 21; foi usada a grade.

## Dermatologia (regulares/dia por módulo)
M2 18 · M3 12 · M4 18 · M5 12 · M6 18 · M7 18 · M8 12 · M9 18 · M10 12 · M11 18 · M12 18 · M13 a M19 12 · **M1 e M20 sem regra**. A turma BSB T01 segue a grade antiga (v1) mas recebe os mesmos valores.

## Desligar / voltar
`"ativa": false` em `pipeline/regras_slots_unica.json` (volta ao comportamento antigo), commit, push, Actions.
