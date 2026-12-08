# Regra ÚNICA de slots (01/12/2026)

Fonte: `regra-sao-paulo-capacidade/regras-agenda-sp_13 final.html`. Vale para **todas as filiais** (SP, CPS, BSB) e para **todo o histórico** (planilha antiga + RDS). **Só regulares**: buffer e extra nunca entram.
Código: `pipeline/regra_slots_unica.py` + `pipeline/regras_slots_unica.json`, chamada em `transform_slots.py` (usado por agendas-pac-real e coord_mandic_pgmed).

## Tabela (regulares por dia)
- Dermatologia Cirúrgica 21 · Endocrinologia 18 · Neuropediatria 13 · Nutrologia 9 · Oftalmologia 28 · Pediatria 18 · Psiquiatria 18 (T3 de SP = 35) · Psiquiatria Infantil 18 · Tricologia 18.
- Dermatologia por módulo: M2, M4, M6, M9 = 36 · M7, M11, M12 = 24 · M13, M17 = 18 · M3, M5, M8, M10, M14, M15, M16, M18, M19 = 12 · M1 e M20 sem regra.
- Sem regra (RDS: regulares do Raul, sem buffer/extra; planilha: como estava): Derm One, Derm M1/M20, Online (ONL) e curso fora da tabela.

## Como desligar (um interruptor só)
`"ativa": false` em `pipeline/regras_slots_unica.json`, commit/push e rodar o Actions (n8n `RDDWtJw1m7cuhuTn`, gatilho 11:00). As 4 regras antigas (CPS, BSB, SP, geral) estão **intactas** e voltam a valer sozinhas.
Voltar ao código de antes: tag `backup-antes-regra-unica-20261201` (agendas-pac-real e coord_mandic_pgmed).

## Pontos a conferir
- **Online (ONL)**: fora por padrão. Para incluir, acrescentar `"ONL"` em `unidades_com_regra`.
- **Psiquiatria T3 = 35** só em SP (o HTML é de SP). Em CPS/BSB a T3 usa 18.
- Histórico mudou: agendado/realizado seguem reais; algumas práticas passadas podem passar de 100% de ocupação.
- Efeito medido (slots): ver comparativo na conversa de 01/12/2026. Antes de 01/10: BSB +264, CPS -670, SP -50. De 01/10 em diante: BSB +508, CPS +517, SP +706, ONL -75 (sem buffer/extra).

## Escopo (decisão do usuário, 01/12/2026)
Vale **somente** em **agendas-pac-real** e **agendas_pgmed**. O **coord_mandic_pgmed** usa o mesmo `transform_slots.py`, mas NÃO pede a regra única (parâmetro `regra_unica=False`, padrão): continua com as regras antigas por filial + geral. Capacidade de alunos (OTU) não é tocada: só slots.
- agendas-pac-real: `atualizar_tudo.py` chama `build_slots_hibrido(..., regra_unica=True)`.
- agendas_pgmed: `pipeline/fonte_rds.py` aplica a regra única no RDS e nas linhas da planilha antes do RDS (previstos = total, overbooking = 0); início do RDS vem da janela do json (anda 1 mês por mês), não mais 01/09 fixo. "Turmas Pagas" de mai–set ficam como a planilha. Interruptor: o mesmo `"ativa"` (em agendas-pac-real/pipeline/regras_slots_unica.json); desligado, o agendas_pgmed volta a CPS/BSB como antes.
- Ordem de publicação: agendas-pac-real primeiro (leva o regra_slots_unica.py), depois agendas_pgmed.
- Turmas Pagas (agendas_pgmed): o mes que sai da janela do RDS (anda 1 mes por mes) fica CONGELADO com o valor ja publicado (`congelar_pagas`). Resolvido em 01/12/2026.

## Atualizacao 02/12/2026 -- separacao por unidade
- **Sao Paulo**: continua com a regra unica (tabela sp_13 final), regra atual e todo o historico.
- **Campinas**: regra propria, tabela `regras_agenda_cps_v3_4 final` (`regras_slots_cps.json`, `a_partir_de` 2000-01-01):
  vale para a regra atual e para TODO o historico de CPS (RDS e planilha antiga). A regra unica deixou de valer em CPS
  (`unidades_com_regra` = ["SP","BSB"]).
- **Brasilia**: provisoriamente ainda na regra unica, ate o usuario enviar a regra propria.
- Teste (so contagens): so Campinas mudou (mai/26 a abr/27); SP e Brasilia identicos ao anterior; sem negativos.

## Atualizacao 02/12/2026 (2) -- Brasilia com regra propria
`regras_slots_unica.json` > `regras_por_unidade.BSB` (substitui as tabelas de SP em Brasilia, regra atual e todo o historico):
Endocrinologia 12, Oftalmologia 18, Psiquiatria 21 (valores da GRADE; o texto da regra cita 18/18/18 para Endo/Psiq: inconsistencia a confirmar),
Dermatologia por modulo (M2 18, M3 12, M4 18, M5 12, M6 18, M7 18, M8 12, M9 18, M10 12, M11 18, M12 18, M13-M19 12; M1 e M20 sem regra).
Sem regra em BSB: Neuropediatria, Nutrologia, Pediatria, Psiq. Infantil, Tricologia, Derm. Cirurgica/One (ficam com regulares do Raul / planilha).
Teste: so Brasilia e Campinas mudam; SP identico; sem negativos.


## Ajuste 08/12/2026 (Sao Paulo)

Fonte: `regra-sao-paulo-capacidade/regras-agenda-sp 08.12.html`. Psiquiatria SP T4, T5 e T6 (turmas de um dia) passam de 18 para **24 regulares/dia**, em todo o historico. Alteracao em `pipeline/regras_slots_unica.json` > `clinicas_por_unidade_e_turma.SP.psiquiatria`. Nada mais mudou (Campinas, Brasilia e demais cursos iguais). Backup: `pipeline/regras_slots_unica_ANTES_psiq_t4_t5_t6.json.bak`. LOCAL, nao publicado.
