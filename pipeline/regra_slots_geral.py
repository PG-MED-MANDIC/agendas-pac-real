"""REGRA GERAL de slots -- ver REGRA_TEMPORARIA_SLOTS_GERAL.md. Roda DEPOIS das regras por filial (CPS/BSB/SP).

1) Sem buffer e sem extra do Raul em nenhuma filial/curso (as filiais CPS/BSB/SP ja saem so com regulares
   das proprias regras; aqui entram as demais, ex.: ONL, usando reg_reais).
2) Dermatologia em modulo de PROCEDIMENTO (lista no JSON): 12 regulares por dia = 12 slots, em qualquer filial.
Desligar: "ativa": false em regras_slots_geral.json (a regra por filial continua valendo sozinha).
"""
from __future__ import annotations

import json
import re
import unicodedata
from pathlib import Path

CONFIG_PATH = Path(__file__).with_name("regras_slots_geral.json")
_RE_MOD = re.compile(r"^\s*M\s*0*(\d+)\b", re.I)


def _n(s) -> str:
    s = unicodedata.normalize("NFKD", str(s or "")).encode("ascii", "ignore").decode()
    return re.sub(r"\s+", " ", s).strip().lower()


def _carregar() -> dict | None:
    try:
        cfg = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return cfg if cfg.get("ativa") else None


def _derm_procedimento(r: dict, cfg: dict) -> bool:
    d = cfg["dermatologia_procedimento"]
    if str(r.get("especialidade") or "").strip() != "Dermatologia":
        return False
    turma = _n(r.get("turma"))
    if any(_n(x) in turma for x in d["turma_exclui"]):
        return False
    mm = _RE_MOD.match(str(r.get("modulo") or ""))
    return bool(mm) and int(mm.group(1)) in d["modulos_procedimento"]


def aplicar(linhas: list[dict], warnings: list[str]) -> list[dict]:
    cfg = _carregar()
    if cfg is None:
        return linhas
    ini = cfg.get("a_partir_de") or ""
    tratadas = set(cfg.get("unidades_ja_tratadas_pelas_regras_por_filial", []))
    saida, n_proc, n_sem, antes, depois = [], 0, 0, 0, 0
    for r in linhas:
        if str(r.get("data_pratica") or "")[:10] < ini:
            saida.append(r)
            continue
        novo = None
        if _derm_procedimento(r, cfg):
            novo = dict(r)
            novo["total_real"] = int(cfg["dermatologia_procedimento"]["regulares_por_dia"])
            n_proc += 1
        elif cfg.get("sem_buffer_extra") and r.get("unidade") not in tratadas:
            novo = dict(r)
            novo["total_real"] = int(r.get("reg_reais") or 0)
            n_sem += 1
        if novo is None:
            saida.append(r)
            continue
        antes += int(r.get("total_real") or 0)
        depois += novo["total_real"]
        saida.append(novo)
    warnings.append(
        f"ATENCAO -- REGRA GERAL DE SLOTS ATIVA (regras_slots_geral.json): {n_proc} praticas de Dermatologia/procedimento = 12 slots; "
        f"{n_sem} praticas de outras filiais sem buffer/extra; {antes} -> {depois} slots."
    )
    return saida
