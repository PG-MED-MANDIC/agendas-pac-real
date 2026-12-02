# REGRA DE SLOTS — CAMPINAS (CPS)

Fonte: tabela `regra-campinas-capacidade/regras_agenda_cps_v3_4 final.html`. Implementação: `pipeline/regra_slots_cps.py` + `pipeline/regras_slots_cps.json` (`"a_partir_de": "2000-01-01"` = tudo). Em CPS a regra única de SP **não** vale (`unidades_com_regra` = SP e BSB).
**Em Campinas não existem Psiquiatria Infantil nem Tricologia** (sem turma na unidade).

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
| Endocrinologia | 18 |
| Neuropediatria | 13 |
| Nutrologia | 9 |
| Oftalmologia | 18 |
| Pediatria | 14 |
| Psiquiatria | 18 (**Turma 2 = 12**) |

## Dermatologia (turmas 3 a 10)
Pacientes/dia = (minutos úteis da turma ÷ duração do módulo) × **3 pacientes por horário**. Minutos úteis: turmas 3–7 = 390; turmas 8–10 = 360.
Duração por módulo: M2–M7 60 · M8 90 · M9 60 (exceção: turmas T06 e T08 = 30) · M10 90 · M11 60 · M12 45 · M13 60 · M14 60 · M15 90 · M16 90 · M17 60 · M18 90 · M19 90 min. **M1 e M20 sem regra.** Turma fora de 3–10: sem regra.
(A tabela de CPS ainda marca "pacientes/dia a definir" para Derm; este é o cálculo adotado.)

## Desligar / voltar
`"ativa": false` em `pipeline/regras_slots_cps.json`, commit, push, Actions.
