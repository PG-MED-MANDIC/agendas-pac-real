# REGRA DE SLOTS — SÃO PAULO (SP)

Fonte: tabela "regras-agenda-sp_13 final" (`regra-sao-paulo-capacidade/`). Implementação: `pipeline/regra_slots_unica.py` + `pipeline/regras_slots_unica.json` (interruptor `"ativa"`; SP em `unidades_com_regra`).
**Substitui** as regras temporárias antigas de SP (24/11) e geral (30/11), que ficam intactas e só voltam se `"ativa": false`.

## Como funciona (valem as 3 filiais)
- Capacidade da prática = **só pacientes regulares/dia** da tabela. Buffer e extras do Raul **nunca** entram; overbooking das tabelas não entra.
- Vale para a **regra atual e para todo o histórico** da filial (RDS e planilha antiga `checklist-captacao.xlsx`).
- Linha **sem regra** na tabela: RDS = regulares do Raul (sem buffer/extra); planilha antiga = fica como está.
- Dermatologia **M1 e M20** (módulos teóricos, sem prática com paciente): sem regra, em todas as filiais.
- Só `agendas-pac-real` e `agendas_pgmed` usam estas regras (`coord_mandic_pgmed` não).
- Atualizado em 02/12/2026.

## Regulares por dia
| Curso | Pacientes/dia |
|---|---|
| Endocrinologia | 18 |
| Neuropediatria | 13 |
| Nutrologia | 9 |
| Oftalmologia | 28 |
| Pediatria | 18 |
| Psiquiatria | 18 (**Turma 3 = 35**, exceção só de SP) |
| Psiquiatria Infantil | 18 |
| Tricologia | 18 |
| Dermatologia Cirúrgica | 21 |
| Dermatologia One | sem regra |

## Dermatologia (regulares/dia por módulo)
M2 36 · M3 12 · M4 36 · M5 12 · M6 36 · M7 24 · M8 12 · M9 36 · M10 12 · M11 24 · M12 24 · M13 18 · M14 12 · M15 12 · M16 12 · M17 18 · M18 12 · M19 12 · **M1 e M20 sem regra**.

## Desligar / voltar
`"ativa": false` em `pipeline/regras_slots_unica.json`, commit, push e rodar o Actions (`agendas-pac-real,agendas_pgmed,coord_mandic_pgmed`). Tag de volta: `backup-antes-regra-unica-20261201`.
