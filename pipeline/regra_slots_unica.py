"""REGRA UNICA de slots -- ver REGRA_TEMPORARIA_SLOTS_UNICA.md (tabela "regras-agenda-sp_13 final").

Uma regra so, igual para todas as filiais e para todo o historico. So slots REGULARES (buffer/extra nunca entram).
Capacidade da pratica = pacientes regulares/dia da tabela (curso; Dermatologia por modulo).

Quando "ativa": true, transform_slots usa APENAS este modulo e ignora regra_slots_cps/bsb/sp/geral
(esses 4 arquivos ficam intactos). Para voltar a como era: "ativa": false em regras_slots_unica.json.
Dois pontos de uso:
  - aplicar(): linhas do RDS (checklist_real.json), de `a_partir_de` em diante;
  - slots_xlsx(): linhas da planilha antiga (antes da janela do RDS), mesma regra.
Linha sem regra na tabela: RDS = regulares do Raul (sem buffer/extra); planilha = fica como esta.
"""
from __future__ import annotations

import json
import re
import unicodedata
from pathlib import Path

CONFIG_PATH = Path(__file__).with_name("regras_slots_unica.json")
_RE_MOD = re.compile(r"^\s*M\s*0*(\d+)\b", re.I)
_RE_TURMA = re.compile(r"^(.+)\s(BSB|CPS|SP|ONL)\sT0*(\d+)$")


def _n(s) -> str:
    s = unicodedata.normalize("NFKD", str(s or "")).encode("ascii", "ignore").decode()
    return re.sub(r"\s+", " ", s).strip().lower()


def carregar() -> dict | None:
    """Config se a regra unica estiver ativa; None se desligada (ou arquivo ilegivel)."""
    try:
        cfg = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return cfg if cfg.get("ativa") else None


def regulares(cfg: dict, unidade: str, curso: str, turma_num: int | str, modulo: str) -> int | None:
    """Regulares/dia pela regra, ou None se a linha nao tem regra (fica fora)."""
    if unidade not in cfg.get("unidades_com_regra", []):
        return None
    c = _n(curso)
    # regra propria da unidade (ex.: BSB) substitui as tabelas gerais (SP)
    prop = cfg.get("regras_por_unidade", {}).get(unidade, {})
    if c in cfg.get("sem_regra_cursos", []):
        return None
    if c == "dermatologia":
        mm = _RE_MOD.match(str(modulo or ""))
        if not mm:
            return None
        d = prop.get("dermatologia", cfg["dermatologia"])
        if int(mm.group(1)) in d["sem_regra_modulos"]:
            return None
        v = d["regulares_por_modulo"].get(str(int(mm.group(1))))
        return int(v) if v is not None else None
    tabela = prop.get("clinicas", cfg["clinicas"])
    chave = c if c in tabela else next((k for k in tabela if c.startswith(k + " ")), None)
    if chave is None:
        return None
    esp = cfg.get("clinicas_por_unidade_e_turma", {}).get(unidade, {}).get(chave, {})
    if str(int(turma_num)) in esp:
        return int(esp[str(int(turma_num))])
    return int(tabela[chave])


def aplicar(linhas: list[dict], warnings: list[str]) -> list[dict]:
    """Linhas do RDS com total_real = so regulares pela regra unica (copia; nao altera o json original)."""
    cfg = carregar()
    if cfg is None:
        return linhas
    ini = cfg.get("a_partir_de") or ""
    saida, n_regra, n_raul, antes, depois = [], 0, 0, 0, 0
    for r in linhas:
        if str(r.get("data_pratica") or "")[:10] < ini:
            saida.append(r)
            continue
        m = _RE_TURMA.match(str(r.get("turma") or "").strip())
        reg = None
        if m:
            reg = regulares(cfg, m.group(2), m.group(1), m.group(3), r.get("modulo"))
        if reg is None:
            reg = int(r.get("reg_reais") or 0)
            n_raul += 1
        else:
            n_regra += 1
        novo = dict(r)
        novo["total_real"] = reg
        antes += int(r.get("total_real") or 0)
        depois += reg
        saida.append(novo)
    warnings.append(
        f"ATENCAO -- REGRA UNICA DE SLOTS ATIVA (regras_slots_unica.json): RDS {n_regra} praticas pela tabela + "
        f"{n_raul} sem regra (regulares do Raul); {antes} -> {depois} slots. Desligar: \"ativa\": false."
    )
    return saida


def slots_xlsx(cfg: dict, unidade_code: str, curso: str, turma_num: int, modulo: str, data_iso: str, slots: int) -> int:
    """Slots de uma linha da planilha antiga pela regra unica (sem regra -> mantem os slots da planilha)."""
    if data_iso < (cfg.get("a_partir_de") or ""):
        return slots
    v = regulares(cfg, unidade_code, curso, turma_num, modulo)
    return slots if v is None else v
