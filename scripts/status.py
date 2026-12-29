#!/usr/bin/env python3
"""Controle genérico de tudo que for adicionado ao caderno de concursos.
Lê `editais/registro.json` e faz varredura automática de `editais/`, `matriz/`,
`fontes/`, `mapas/` e `saida/` sem nenhum edital ou banca embutidos no código.

Uso:
  python3 scripts/status.py
  python3 scripts/status.py --registrar matriz/<slug>.json [--pdf editais/<slug>.pdf] [--formato multipla_escolha|certo_errado|outro] [--obs "..."]
  python3 scripts/status.py --remover <slug>
  python3 scripts/status.py --exportar saida/STATUS.md
"""
import argparse
import datetime as dt
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REGISTRO_PATH = ROOT / "editais" / "registro.json"
EDITAIS_DIR = ROOT / "editais"
MATRIZ_DIR = ROOT / "matriz"
FONTES_DIR = ROOT / "fontes"
MAPAS_DIR = ROOT / "mapas"
SAIDA_DIR = ROOT / "saida"

FRONTMATTER_RE = re.compile(r"\A---\r?\n(.*?)\r?\n---(?:\r?\n|\Z)", re.S)


def carregar_registro():
    if not REGISTRO_PATH.is_file():
        return {"versao": 1, "editais": []}
    return json.loads(REGISTRO_PATH.read_text(encoding="utf-8"))


def salvar_registro(reg):
    REGISTRO_PATH.parent.mkdir(parents=True, exist_ok=True)
    REGISTRO_PATH.write_text(
        json.dumps(reg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


def extrair_meta_mapa(path_md):
    texto = path_md.read_text(encoding="utf-8", errors="ignore")
    m = FRONTMATTER_RE.match(texto)
    fm, corpo = (m.group(1), texto[m.end():]) if m else ("", texto)
    mc = re.search(r"^codigo:\s*(\S+)", fm, re.M)
    cod = mc.group(1).strip().strip("'\"").upper() if mc else None
    return cod, "[VERIFICAR" in corpo


def contar_arquivos(pasta):
    if not pasta.is_dir():
        return 0
    return sum(1 for p in pasta.rglob("*") if p.is_file() and not p.name.startswith("."))


def indexar_mapas_por_codigo():
    indice = {}
    if not MAPAS_DIR.is_dir():
        return indice
    for p in sorted(MAPAS_DIR.rglob("*.md")):
        cod, pend = extrair_meta_mapa(p)
        if cod:
            indice.setdefault(cod, []).append((p, pend))
    return indice


def inspecionar_edital(slug, entrada_reg=None, indice_mapas=None):
    matriz_path = ROOT / entrada_reg["matriz"] if (entrada_reg and entrada_reg.get("matriz")) else MATRIZ_DIR / f"{slug}.json"
    pdf_path = ROOT / entrada_reg["pdf"] if (entrada_reg and entrada_reg.get("pdf")) else EDITAIS_DIR / f"{slug}.pdf"
    fontes_path = ROOT / entrada_reg["fontes_dir"] if (entrada_reg and entrada_reg.get("fontes_dir")) else FONTES_DIR / slug
    mapas_path = ROOT / entrada_reg["mapas_dir"] if (entrada_reg and entrada_reg.get("mapas_dir")) else MAPAS_DIR / slug

    info = {
        "slug": slug,
        "registrado": entrada_reg is not None,
        "orgao": (entrada_reg or {}).get("orgao", "—"),
        "banca": (entrada_reg or {}).get("banca", "—"),
        "formato_prova": (entrada_reg or {}).get("formato_prova", "—"),
        "cargo": (entrada_reg or {}).get("cargo", "—"),
        "prova": (entrada_reg or {}).get("prova", "—"),
        "pdf_ok": pdf_path.is_file(),
        "matriz_ok": matriz_path.is_file(),
        "itens_total": 0,
        "pendente": 0,
        "gerado": 0,
        "revisado": 0,
        "fontes_qtd": 0,
        "mapas_md": 0,
        "mapas_verificar": 0,
        "pdfs_saida": 0,
    }

    fontes_vistas = set()
    if fontes_path.is_dir():
        for p in fontes_path.rglob("*"):
            if p.is_file() and not p.name.startswith("."):
                fontes_vistas.add(p.resolve())

    mapas_vistos = {}
    if mapas_path.is_dir():
        for p in sorted(mapas_path.glob("*.md")):
            _, pend = extrair_meta_mapa(p)
            mapas_vistos[p.resolve()] = pend

    if matriz_path.is_file():
        mat = json.loads(matriz_path.read_text(encoding="utf-8"))
        info["orgao"] = mat.get("orgao", info["orgao"])
        info["banca"] = mat.get("banca", info["banca"])
        info["cargo"] = mat.get("cargo", info["cargo"])
        info["prova"] = mat.get("prova", info["prova"])
        itens = mat.get("itens", [])
        info["itens_total"] = len(itens)
        for it in itens:
            st = (it.get("status") or "pendente").lower()
            if st == "revisado":
                info["revisado"] += 1
            elif st == "gerado":
                info["gerado"] += 1
            else:
                info["pendente"] += 1

            for f_ref in it.get("fontes") or []:
                f_path = Path(f_ref)
                if not f_path.is_absolute():
                    f_path = ROOT / f_path
                if f_path.is_file():
                    fontes_vistas.add(f_path.resolve())

            cod = (it.get("codigo") or "").strip().upper()
            if indice_mapas and cod in indice_mapas:
                for p, pend in indice_mapas[cod]:
                    mapas_vistos[p.resolve()] = pend

    info["fontes_qtd"] = len(fontes_vistas)
    info["mapas_md"] = len(mapas_vistos)
    info["mapas_verificar"] = sum(1 for pend in mapas_vistos.values() if pend)

    if SAIDA_DIR.is_dir():
        info["pdfs_saida"] = len(list(SAIDA_DIR.glob(f"{slug}*.pdf")))

    return info


def registrar_edital(matriz_arg, pdf_arg=None, formato=None, obs=None):
    matriz_path = Path(matriz_arg)
    if not matriz_path.is_absolute():
        matriz_path = (ROOT / matriz_path) if (ROOT / matriz_path).exists() else matriz_path.resolve()
    if not matriz_path.is_file():
        raise SystemExit(f"Matriz não encontrada: {matriz_arg}")

    mat = json.loads(matriz_path.read_text(encoding="utf-8"))
    slug = mat.get("edital") or matriz_path.stem
    try:
        matriz_rel = matriz_path.resolve().relative_to(ROOT).as_posix()
    except ValueError:
        matriz_rel = str(matriz_path)

    pdf_rel = ""
    if pdf_arg:
        p = Path(pdf_arg)
        if not p.is_absolute():
            p = (ROOT / p) if (ROOT / p).exists() else p.resolve()
        try:
            pdf_rel = p.resolve().relative_to(ROOT).as_posix()
        except ValueError:
            pdf_rel = str(p)
    elif (EDITAIS_DIR / f"{slug}.pdf").is_file():
        pdf_rel = f"editais/{slug}.pdf"

    reg = carregar_registro()
    hoje = dt.date.today().isoformat()
    existente = next((e for e in reg["editais"] if e.get("slug") == slug), None)

    entrada = {
        "slug": slug,
        "orgao": mat.get("orgao", ""),
        "banca": mat.get("banca", ""),
        "formato_prova": formato or mat.get("formato_prova") or (existente or {}).get("formato_prova", "a_definir"),
        "cargo": mat.get("cargo", ""),
        "formacao": mat.get("formacao", ""),
        "prova": mat.get("prova", ""),
        "pdf": pdf_rel or (existente or {}).get("pdf", ""),
        "matriz": matriz_rel,
        "fontes_dir": f"fontes/{slug}",
        "mapas_dir": f"mapas/{slug}",
        "adicionado_em": (existente or {}).get("adicionado_em", hoje),
        "atualizado_em": hoje,
        "ativo": (existente or {}).get("ativo", True),
        "observacoes": obs if obs is not None else (existente or {}).get("observacoes", ""),
    }

    if existente is not None:
        idx = reg["editais"].index(existente)
        reg["editais"][idx] = entrada
        acao = "atualizado"
    else:
        reg["editais"].append(entrada)
        acao = "registrado"

    salvar_registro(reg)
    print(f"Edital {acao} em {REGISTRO_PATH.relative_to(ROOT)}: {slug} ({len(mat.get('itens', []))} itens)")


def remover_edital(slug):
    reg = carregar_registro()
    antes = len(reg["editais"])
    reg["editais"] = [e for e in reg["editais"] if e.get("slug") != slug]
    if len(reg["editais"]) == antes:
        raise SystemExit(f"Slug não encontrado no registro: {slug}")
    salvar_registro(reg)
    print(f"Edital removido do registro (arquivos mantidos em disco): {slug}")


def coletar_visao_geral():
    reg = carregar_registro()
    por_slug = {e["slug"]: e for e in reg.get("editais", []) if e.get("slug")}

    # Descobre automaticamente matrizes e PDFs não registrados
    slugs = set(por_slug.keys())
    matrizes_disco = sorted(MATRIZ_DIR.glob("*.json")) if MATRIZ_DIR.is_dir() else []
    for p in matrizes_disco:
        try:
            mat = json.loads(p.read_text(encoding="utf-8"))
            slugs.add(mat.get("edital") or p.stem)
        except Exception:
            slugs.add(p.stem)

    pdfs_soltos = []
    if EDITAIS_DIR.is_dir():
        pdfs_registrados = {
            (ROOT / e["pdf"]).resolve()
            for e in por_slug.values()
            if e.get("pdf")
        }
        for pdf in sorted(EDITAIS_DIR.glob("*.pdf")):
            if pdf.resolve() not in pdfs_registrados and pdf.stem not in slugs:
                pdfs_soltos.append(pdf.name)

    indice_mapas = indexar_mapas_por_codigo()
    linhas = [inspecionar_edital(slug, por_slug.get(slug), indice_mapas) for slug in sorted(slugs)]
    return linhas, pdfs_soltos, contar_arquivos(FONTES_DIR), contar_arquivos(MAPAS_DIR), contar_arquivos(SAIDA_DIR)


def formatar_markdown(linhas, pdfs_soltos):
    out = [
        "# Controle de Editais — Caderno de Mapas",
        "",
        f"_Atualizado em {dt.date.today().isoformat()}_",
        "",
    ]
    if not linhas:
        out.append("Nenhum edital registrado ou com matriz em `matriz/` ainda.")
    else:
        out.append("| Slug | Reg. | Órgão | Banca | Prova | PDF | Itens (pend/ger/rev) | Fontes | Mapas `.md` (`[VERIFICAR]`) | PDFs saída |")
        out.append("|---|:---:|---|---|---|:---:|---:|---:|---:|---:|")
        for i in linhas:
            reg_ok = "✓" if i["registrado"] else "—"
            pdf_ok = "✓" if i["pdf_ok"] else "—"
            itens = f"{i['itens_total']} ({i['pendente']}/{i['gerado']}/{i['revisado']})" if i["matriz_ok"] else "—"
            mapas = f"{i['mapas_md']} ({i['mapas_verificar']})"
            out.append(
                f"| `{i['slug']}` | {reg_ok} | {i['orgao']} | {i['banca']} | {i['prova']} | {pdf_ok} | {itens} | {i['fontes_qtd']} | {mapas} | {i['pdfs_saida']} |"
            )
    if pdfs_soltos:
        out.extend(["", "**PDFs em `editais/` sem matriz nem registro:** " + ", ".join(f"`{p}`" for p in pdfs_soltos)])
    out.append("")
    return "\n".join(out)


def main():
    parser = argparse.ArgumentParser(description="Controle genérico de editais adicionados ao caderno.")
    parser.add_argument("--registrar", metavar="MATRIZ_JSON", help="Cadastra/atualiza um edital em editais/registro.json")
    parser.add_argument("--pdf", metavar="ARQUIVO_PDF", help="Caminho do PDF (usado com --registrar)")
    parser.add_argument("--formato", choices=["certo_errado", "multipla_escolha", "outro"], help="Formato da prova (usado com --registrar)")
    parser.add_argument("--obs", help="Observação livre (usado com --registrar)")
    parser.add_argument("--remover", metavar="SLUG", help="Remove um slug do registro (não apaga arquivos)")
    parser.add_argument("--exportar", metavar="ARQUIVO_MD", help="Salva o relatório em Markdown")
    args = parser.parse_args()

    if args.registrar:
        registrar_edital(args.registrar, args.pdf, args.formato, args.obs)
        return
    if args.remover:
        remover_edital(args.remover)
        return

    linhas, pdfs_soltos, f_tot, m_tot, s_tot = coletar_visao_geral()
    rel = formatar_markdown(linhas, pdfs_soltos)
    if args.exportar:
        dest = Path(args.exportar)
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(rel, encoding="utf-8")
        print(f"Relatório salvo em: {dest}")
    print(rel)
    print(f"Totais no workspace: fontes={f_tot} | mapas={m_tot} | saida={s_tot}")


if __name__ == "__main__":
    main()
