#!/usr/bin/env python3
"""Valida cobertura da matriz x mapas gerados, órfãos, duplicados, [VERIFICAR], tamanho e status.
Uso: python3 scripts/validar.py matriz/<edital>.json mapas/<edital> [--atualizar-status] [--limite-chars 7200]
"""
import argparse
import json
import re
from pathlib import Path

FRONTMATTER_RE = re.compile(r"\A---\r?\n(.*?)\r?\n---(?:\r?\n|\Z)", re.S)


def separar_frontmatter(texto):
    m = FRONTMATTER_RE.match(texto)
    if not m:
        return "", texto
    return m.group(1), texto[m.end():]


def extrair_codigo(p):
    texto = p.read_text(encoding="utf-8", errors="ignore")
    fm, corpo = separar_frontmatter(texto)
    m = re.search(r"^codigo:\s*(\S+)", fm, re.M)
    cod = m.group(1).strip().strip("'\"").upper() if m else None
    return cod, corpo


def casa_com_arquivo(cod_matriz, cod_fm, stem_upper):
    if cod_fm is not None:
        return cod_fm == cod_matriz
    return (
        stem_upper == cod_matriz
        or stem_upper.startswith(f"{cod_matriz}-")
        or stem_upper.startswith(f"{cod_matriz}_")
    )


def main():
    parser = argparse.ArgumentParser(
        description="Valida cobertura da matriz x mapas gerados."
    )
    parser.add_argument("matriz", type=Path, help="Caminho para matriz/<edital>.json")
    parser.add_argument("pasta", type=Path, help="Pasta com os mapas Markdown")
    parser.add_argument(
        "--atualizar-status",
        action="store_true",
        help="Atualiza o campo status de cada item da matriz",
    )
    parser.add_argument(
        "--limite-chars",
        type=int,
        default=7200,
        help="Limite estimado de caracteres brutos do corpo para 1 página A4 no layout modular (padrão: 7200)",
    )
    args = parser.parse_args()

    matriz = json.loads(args.matriz.read_text(encoding="utf-8"))
    arquivos = sorted(args.pasta.glob("*.md")) if args.pasta.exists() else []

    registros = []
    por_codigo_fm = {}
    duplicados = []
    for p in arquivos:
        cod_fm, corpo = extrair_codigo(p)
        stem_upper = p.stem.upper()
        reg = (p, cod_fm, stem_upper, corpo)
        registros.append(reg)
        if cod_fm is not None:
            if cod_fm in por_codigo_fm:
                duplicados.append((cod_fm, por_codigo_fm[cod_fm][0].name, p.name))
            else:
                por_codigo_fm[cod_fm] = reg

    codigos_matriz = [i["codigo"].upper() for i in matriz["itens"]]
    usados = set()
    sem_mapa, verificar, grandes = [], [], []

    for item in matriz["itens"]:
        cod = item["codigo"].upper()
        achado = por_codigo_fm.get(cod) or next(
            (r for r in registros if r[1] is None and casa_com_arquivo(cod, None, r[2])),
            None,
        )
        if achado is None:
            sem_mapa.append(cod)
            if args.atualizar_status:
                item["status"] = "pendente"
            continue

        p, _, _, corpo = achado
        usados.add(p)
        pendente = "[VERIFICAR" in corpo
        if pendente:
            verificar.append((cod, p.name))
        # estimativa de 1 página A4 no layout modular (ajustável via --limite-chars)
        if len(corpo) > args.limite_chars:
            grandes.append((cod, p.name, len(corpo)))
        if args.atualizar_status:
            if pendente:
                item["status"] = "gerado"
            elif item.get("status") != "revisado":
                item["status"] = "gerado"

    orfaos = [
        p.name
        for p, cod_fm, stem_upper, _ in registros
        if p not in usados
        and not any(casa_com_arquivo(m, cod_fm, stem_upper) for m in codigos_matriz)
    ]

    if args.atualizar_status:
        args.matriz.write_text(
            json.dumps(matriz, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )

    print(f"Itens na matriz: {len(matriz['itens'])} | Mapas na pasta: {len(arquivos)}")
    print(f"Sem mapa: {len(sem_mapa)} {sem_mapa}")
    print(f"Mapas duplicados (mesmo codigo:): {len(duplicados)} {duplicados}")
    print(f"Mapas órfãos (sem item na matriz): {len(orfaos)} {orfaos}")
    print(f"Com [VERIFICAR] pendente: {len(verificar)} {verificar}")
    print(f"Acima de ~1 página (estimativa): {len(grandes)} {grandes}")
    if args.atualizar_status:
        print("Status da matriz atualizado.")


if __name__ == "__main__":
    main()
