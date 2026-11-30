# Regra geral de slots (30/11/2026)

Vale para TODAS as filiais e cursos, por cima das regras por filial (Campinas, Brasília, São Paulo). Código: `pipeline/regra_slots_geral.py` + `pipeline/regras_slots_geral.json` (interruptor `"ativa"`), chamada em `transform_slots._slots_do_rds` depois das três regras por filial. Vale de 23/11/2026 em diante (`a_partir_de`).

1. **Sem buffer e sem extra do Raul** em nenhuma filial/curso. CPS, BSB e SP já saem só com regulares (`considerar_buffer_extra: false` em cada JSON). As demais (ex.: ONL) passam a usar os regulares do Raul (`reg_reais`).
2. **Dermatologia, módulo de PROCEDIMENTO = 12 pacientes regulares/dia = 12 slots.** Agenda 100% = 12 pacientes; vaga acima disso é overbooking. Qualquer filial.

## Módulos de Dermatologia (tabela enviada pelo usuário)
- Procedimento (12 slots): M3, M4, M7, M8, M9, M12, M13, M14, M15, M16, M17, M18, M19, M20.
- Aula (seguem a regra da filial): M1, M2, M5, M6, M10, M11.
- **Fora desta regra:** Dermatologia Cirúrgica e Dermatologia One (cursos próprios; a tabela do usuário é só de Dermatologia). Confirmar se também valem.
- Procedimento tem prioridade sobre as regras de duração por módulo de CPS/BSB/SP (essas continuam só para os módulos de aula).

## Efeito medido (RDS 27/11, práticas de 23/11 em diante, slots)
BSB 1.339 -> 1.395 · CPS 2.985 -> 2.837 · SP 8.830 -> 8.036 · ONL 642 -> 568.
Exemplo: Dermatologia SP T10, M14 (26/11): 24 -> 12.

## Desligar / voltar
`"ativa": false` em `regras_slots_geral.json` (a regra de cada filial continua valendo, já sem buffer/extra); para voltar ao buffer/extra, `considerar_buffer_extra: true` nos 3 JSON por filial. Rodar o Actions depois. Backup: tag `backup-antes-so-regulares-20261130`. Desligar tudo quando o Raul atualizar a view.
