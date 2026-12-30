#!/usr/bin/env python3
"""Gera PDF (via WeasyPrint) ou HTML de prévia a partir dos mapas Markdown.
Suporta o layout modular por caixas (template/mapa.css) e mapas legados simples.

Uso:
  python3 scripts/gerar_pdf.py mapas/<edital> saida/<edital>-vol.pdf "Título" [--pular-pendentes]
  python3 scripts/gerar_pdf.py template/mapa-exemplo.md previa.html --html
"""
import argparse
import html
import re
import sys
from pathlib import Path

FRONTMATTER_RE = re.compile(r"\A---\r?\n(.*?)\r?\n---(?:\r?\n|\Z)", re.S)
CSS_PATH = Path(__file__).resolve().parent.parent / "template" / "mapa.css"

# Ícones SVG minimalistas (monocromáticos, traço fino, sem ilustrações pesadas)
ICONS = {
    "conceito": '<svg viewBox="0 0 24 24"><path d="M12 3l1.9 5.8H20l-4.9 3.6 1.9 5.8L12 14.6 7 18.2l1.9-5.8L4 8.8h6.1z"/></svg>',
    "ideia": '<svg viewBox="0 0 24 24"><path d="M9 18h6M10 22h4M12 2a7 7 0 0 0-4 12.7c.7.5 1 1.3 1 2.3h6c0-1 .3-1.8 1-2.3A7 7 0 0 0 12 2z"/></svg>',
    "dev": '<svg viewBox="0 0 24 24"><rect x="4" y="4" width="16" height="16" rx="2"/><path d="M8 9h8M8 13h8M8 17h5"/></svg>',
    "exemplo": '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M9 12l2 2 4-4"/></svg>',
    "pegadinha": '<svg viewBox="0 0 24 24"><path d="M12 3L2 20h20L12 3z"/><path d="M12 9v5M12 17h.01"/></svg>',
    "confunda": '<svg viewBox="0 0 24 24"><path d="M16 3h5v5M4 20L21 3M21 16v5h-5M15 15l6 6M4 4l5 5"/></svg>',
    "memorize": '<svg viewBox="0 0 24 24"><path d="M4 6h16M4 12h16M4 18h10"/><circle cx="19" cy="18" r="2"/></svg>',
    "checklist": '<svg viewBox="0 0 24 24"><path d="M9 11l3 3L22 4"/><path d="M21 12v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11"/></svg>',
}


def parse_frontmatter(texto):
    m = FRONTMATTER_RE.match(texto)
    if not m:
        return {}, texto
    meta = {}
    for ln in m.group(1).splitlines():
        if ":" not in ln:
            continue
        k, v = ln.split(":", 1)
        meta[k.strip().lower()] = v.strip().strip("'\"")
    return meta, texto[m.end():]


def inline_md(s):
    """Formatação inline segura (HTML escapado + ***negrito+itálico***, **negrito**, *itálico*, `código`)."""
    t = html.escape(s)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*\*((?:(?!\*\*\*).)+?)\*\*\*", r"<strong><em>\1</em></strong>", t)
    t = re.sub(r"\*\*((?:(?!\*\*).)+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<!\*)\*([^*]+?)\*(?!\*)", r"<em>\1</em>", t)
    return t


def md_simples_para_html(bloco):
    """Converte parágrafos, listas, tabelas e citações simples sem dependências externas."""
    try:
        import markdown

        return markdown.markdown(bloco, extensions=["extra"])
    except ImportError:
        pass

    linhas = bloco.strip().splitlines()
    out, i = [], 0
    while i < len(linhas):
        ln = linhas[i].strip()
        if not ln:
            i += 1
            continue
        # Tabela Markdown
        if ln.startswith("|") and i + 1 < len(linhas) and re.match(r"^\|[\s:|-]+\|?$", linhas[i + 1].strip()):
            ths = [c.strip() for c in ln.strip("|").split("|")]
            out.append("<table><thead><tr>" + "".join(f"<th>{inline_md(h)}</th>" for h in ths) + "</tr></thead><tbody>")
            i += 2
            while i < len(linhas) and linhas[i].strip().startswith("|"):
                tds = [c.strip() for c in linhas[i].strip().strip("|").split("|")]
                out.append("<tr>" + "".join(f"<td>{inline_md(c)}</td>" for c in tds) + "</tr>")
                i += 1
            out.append("</tbody></table>")
            continue
        # Lista com marcadores
        if ln.startswith("- "):
            items = []
            while i < len(linhas) and linhas[i].strip().startswith("- "):
                items.append(f"<li>{inline_md(linhas[i].strip()[2:])}</li>")
                i += 1
            out.append("<ul>" + "".join(items) + "</ul>")
            continue
        # Blockquote simples
        if ln.startswith("> "):
            q = []
            while i < len(linhas) and linhas[i].strip().startswith("> "):
                q.append(inline_md(linhas[i].strip()[2:]))
                i += 1
            out.append(f'<blockquote>{" ".join(q)}</blockquote>')
            continue
        # Parágrafo
        p = []
        while i < len(linhas) and linhas[i].strip() and not linhas[i].strip().startswith(("- ", "> ", "|")):
            p.append(inline_md(linhas[i].strip()))
            i += 1
        out.append(f'<p>{" ".join(p)}</p>')
    return "\n".join(out)


def parse_secoes(corpo):
    """Extrai o título H1 e as seções H2 em ordem."""
    m_h1 = re.search(r"^#\s+(.+)$", corpo, re.M)
    titulo = m_h1.group(1).strip() if m_h1 else None
    partes = re.split(r"^##\s+(.+)$", corpo, flags=re.M)
    secoes = []
    for idx in range(1, len(partes), 2):
        secoes.append((partes[idx].strip(), partes[idx + 1].strip()))
    return titulo, secoes


def render_titulo_bloco(label, icone_key):
    svg = ICONS.get(icone_key, "")
    return f'<div class="bloco-titulo">{svg}<span>{html.escape(label)}</span></div>'


def render_esquema(conteudo):
    raiz = "Esquema"
    ramos = []
    for ln in conteudo.splitlines():
        s = ln.strip()
        if s.lower().startswith("- raiz:"):
            raiz = s.split(":", 1)[1].strip()
        elif re.match(r"^-\s*ramo\s*\d*:", s, re.I):
            resto = s.split(":", 1)[1].strip()
            if "|" in resto:
                t, d = resto.split("|", 1)
                ramos.append((t.strip(), d.strip()))
            else:
                ramos.append((resto, ""))
    ramos_html = "".join(
        f'<div class="fluxo-no">{inline_md(t)}<span>{inline_md(d)}</span></div>'
        for t, d in ramos
    )
    return (
        '<div class="bloco fluxo">'
        f'<div class="fluxo-raiz">{inline_md(raiz)}</div>'
        '<div class="fluxo-conector">▼</div>'
        f'<div class="fluxo-ramos" style="grid-template-columns: repeat({max(1, len(ramos))}, 1fr);">{ramos_html}</div>'
        "</div>"
    )


def render_dev(titulo, conteudo):
    faixa = ""
    linhas_corpo = []
    for ln in conteudo.splitlines():
        if ln.strip().startswith(">"):
            faixa = ln.strip().lstrip(">").strip()
        else:
            linhas_corpo.append(ln)
    corpo_html = md_simples_para_html("\n".join(linhas_corpo).strip())
    faixa_html = f'<div class="faixa-destaque">{inline_md(faixa)}</div>' if faixa else ""
    return (
        '<div class="bloco desenvolvimento">'
        f"{render_titulo_bloco(titulo, 'dev')}"
        f"{corpo_html}{faixa_html}"
        "</div>"
    )


def render_pegadinha(titulo, conteudo):
    itens = []
    resto = []
    for ln in conteudo.splitlines():
        s = ln.strip()
        if s.startswith("- [ERRO]"):
            itens.append(f'<li><span class="marca-x">✕</span><span>{inline_md(s[8:].strip())}</span></li>')
        elif s.startswith("- [CERTO]"):
            itens.append(f'<li><span class="marca-ok">✓</span><span>{inline_md(s[9:].strip())}</span></li>')
        elif s:
            resto.append(s)
    inner = f'<ul class="par-pegadinha">{"".join(itens)}</ul>' if itens else md_simples_para_html(conteudo)
    if itens and resto:
        inner += md_simples_para_html("\n".join(resto))
    return f'<div class="bloco pegadinha">{render_titulo_bloco(titulo, "pegadinha")}{inner}</div>'


def render_checklist(titulo, conteudo):
    itens = []
    for ln in conteudo.splitlines():
        s = ln.strip()
        m = re.match(r"^-\s*\[\s*[xX ]?\s*\]\s*(.+)$", s)
        if m:
            itens.append(f'<li><span class="quadrado-check"></span><span>{inline_md(m.group(1))}</span></li>')
        elif s.startswith("- "):
            itens.append(f'<li><span class="quadrado-check"></span><span>{inline_md(s[2:])}</span></li>')
    return (
        f'<div class="bloco checklist">{render_titulo_bloco(titulo, "checklist")}'
        f'<ul class="lista-check">{"".join(itens)}</ul></div>'
    )


def normalizar_chave(nome):
    k = nome.lower().strip()
    k = re.sub(r"^\d+\.\s*", "", k)
    return k


def render_mapa_html(arq, ancora):
    texto = arq.read_text(encoding="utf-8")
    meta, corpo = parse_frontmatter(texto)
    titulo_h1, secoes = parse_secoes(corpo)
    titulo = meta.get("tema") or titulo_h1 or arq.stem
    subtitulo = meta.get("subtitulo", "")
    por_chave = {normalizar_chave(t): (t, c) for t, c in secoes}

    # Detecta se usa o layout modular novo
    chaves_especiais = {
        "conceito-chave",
        "ideia central",
        "esquema",
        "exemplo prático",
        "exemplo pratico",
        "cuidado com a pegadinha",
        "não confunda",
        "nao confunda",
        "memorize",
        "checklist de revisão",
        "checklist de revisao",
    }
    if not ("conceito-chave" in por_chave and ("ideia central" in por_chave or "memorize" in por_chave)):
        conteudo = md_simples_para_html(corpo)
        return titulo, f'<section class="mapa mapa-simples" id="{ancora}">{conteudo}</section>', "[VERIFICAR" in corpo

    # Cabeçalho
    caderno = meta.get("caderno", "Caderno de Mapas")
    materia = meta.get("materia", "")
    barra_topo = (
        '<div class="barra-topo">'
        f"<span>{html.escape(caderno)}</span>"
        f'<span class="badge-materia">{html.escape(materia)}</span>'
        "</div>"
    )
    sub_html = f'<p class="subtitulo">{html.escape(subtitulo)}</p>' if subtitulo else ""
    cabecalho = f'<header class="cabecalho"><h1>{html.escape(titulo)}</h1>{sub_html}</header>'

    # Linha 1: Abertura
    conceito = por_chave["conceito-chave"]
    conceito_html = f'<div class="bloco conceito">{render_titulo_bloco(conceito[0], "conceito")}{md_simples_para_html(conceito[1])}</div>'
    esquema_html = render_esquema(por_chave["esquema"][1]) if "esquema" in por_chave else ""
    ideia = por_chave.get("ideia central")
    ideia_html = (
        f'<div class="bloco ideia">{render_titulo_bloco(ideia[0], "ideia")}{md_simples_para_html(ideia[1])}</div>'
        if ideia
        else ""
    )
    cls_abertura = "linha-abertura" if esquema_html else "linha-abertura sem-fluxo"
    abertura = f'<div class="{cls_abertura}">{conceito_html}{esquema_html}{ideia_html}</div>'

    # Linha 2: Blocos técnicos (grade 2x2)
    devs = [
        render_dev(t, c)
        for t, c in secoes
        if normalizar_chave(t) not in chaves_especiais
    ]
    grade_html = f'<div class="grade-blocos">{"".join(devs)}</div>' if devs else ""

    # Linha 3: Prova (Exemplo | Pegadinha | Não confunda)
    exemplo = por_chave.get("exemplo prático") or por_chave.get("exemplo pratico")
    pegadinha = por_chave.get("cuidado com a pegadinha")
    confunda = por_chave.get("não confunda") or por_chave.get("nao confunda")
    prova_cards = []
    if exemplo:
        ex_txt = md_simples_para_html(exemplo[1])
        ex_txt = re.sub(
            r"<strong>((?:Alternativa|Item\s+autoral|Questão)[^<:]*:)</strong>",
            r'<span class="etiqueta-item">\1</span>',
            ex_txt,
        )
        ex_txt = re.sub(
            r"<strong>GABARITO:\s*(ERRAD[OA]|INCORRET[OA])\.?</strong>",
            r'<span class="veredito-erro">✕ \1.</span>',
            ex_txt,
            flags=re.I,
        )
        ex_txt = re.sub(
            r"<strong>GABARITO:\s*(CERT[OA]|CORRET[OA])\.?</strong>",
            r'<span class="marca-ok">✓ \1.</span>',
            ex_txt,
            flags=re.I,
        )
        prova_cards.append(f'<div class="bloco exemplo">{render_titulo_bloco(exemplo[0], "exemplo")}{ex_txt}</div>')
    if pegadinha:
        prova_cards.append(render_pegadinha(pegadinha[0], pegadinha[1]))
    if confunda:
        prova_cards.append(f'<div class="bloco nao-confunda">{render_titulo_bloco(confunda[0], "confunda")}{md_simples_para_html(confunda[1])}</div>')
    prova_html = f'<div class="linha-prova">{"".join(prova_cards)}</div>' if prova_cards else ""

    # Linha 4: Fechamento (Memorize + Checklist)
    memorize = por_chave.get("memorize")
    checklist = por_chave.get("checklist de revisão") or por_chave.get("checklist de revisao")
    fecha_cards = []
    if memorize:
        fecha_cards.append(f'<div class="bloco memorize">{render_titulo_bloco(memorize[0], "memorize")}{md_simples_para_html(memorize[1])}</div>')
    if checklist:
        fecha_cards.append(render_checklist(checklist[0], checklist[1]))
    fecha_html = f'<div class="linha-fechamento">{"".join(fecha_cards)}</div>' if fecha_cards else ""

    # Rodapé rastreável
    esq_parts = []
    if meta.get("mapa"):
        esq_parts.append(f'<strong>Mapa {html.escape(meta["mapa"])}</strong>')
    if meta.get("edital"):
        esq_parts.append(html.escape(meta["edital"]))
    item_ref = meta.get("item_edital", "")
    codigo = meta.get("codigo", "")
    if materia:
        esq_parts.append(html.escape(materia))
    if item_ref and codigo:
        esq_parts.append(f"{html.escape(item_ref)} ({html.escape(codigo)})")
    elif item_ref or codigo:
        esq_parts.append(html.escape(item_ref or codigo))
    fonte_str = f'Fonte: {html.escape(meta.get("fonte", "[VERIFICAR]"))}'
    rodape = (
        '<footer class="rodape-mapa">'
        f'<span>{" • ".join(esq_parts)}</span>'
        f"<span>{fonte_str}</span>"
        f'<span class="rodape-pag" data-pag-placeholder=""></span>'
        "</footer>"
    )

    col_cards = [c for c in [conceito_html, esquema_html, ideia_html] if c] + devs + prova_cards + fecha_cards
    colunas_html = f'<div class="mapa-colunas">{"".join(col_cards)}</div>'

    secao_html = (
        f'<section class="mapa" id="{ancora}">'
        f"{barra_topo}{cabecalho}{colunas_html}{rodape}"
        "</section>"
    )
    return titulo, secao_html, "[VERIFICAR" in corpo


def main():
    parser = argparse.ArgumentParser(
        description="Gera PDF ou prévia HTML a partir dos mapas Markdown."
    )
    parser.add_argument("entrada", type=Path, help="Pasta com mapas Markdown ou arquivo .md único")
    parser.add_argument("destino", type=Path, help="Arquivo .pdf ou .html de saída")
    parser.add_argument("titulo", nargs="?", help="Título exibido na capa (apenas volume)")
    parser.add_argument(
        "--pular-pendentes",
        action="store_true",
        help="Exclui mapas que contenham [VERIFICAR e lista os ignorados",
    )
    parser.add_argument(
        "--html",
        action="store_true",
        help="Exporta HTML autocontido com CSS embutido (útil para revisão antes do PDF)",
    )
    parser.add_argument(
        "--orientacao",
        choices=["paisagem", "retrato"],
        default="paisagem",
        help="Orientação A4: 'paisagem' (padrão, 3 colunas) ou 'retrato' (2 colunas)",
    )
    parser.add_argument(
        "--anexos",
        type=Path,
        default=None,
        help="Pasta opcional com anexos HTML/SVG (ex.: infográficos) inseridos após os mapas",
    )
    args = parser.parse_args()

    if not CSS_PATH.is_file():
        sys.exit(f"Stylesheet não encontrado: {CSS_PATH}")

    if args.entrada.is_file():
        arquivos = [args.entrada]
        modo_unico = True
    elif args.entrada.is_dir():
        arquivos = sorted(args.entrada.glob("*.md"))
        modo_unico = False
    else:
        sys.exit(f"Entrada não encontrada: {args.entrada}")

    titulo_vol = args.titulo or args.entrada.stem
    mapas, ignorados, com_alerta = [], [], []

    for arq in arquivos:
        ancora = f"mapa-{len(mapas) + 1}"
        titulo_mapa, sec_html, tem_verificar = render_mapa_html(arq, ancora)
        if args.pular_pendentes and tem_verificar:
            ignorados.append(arq.name)
            continue
        if tem_verificar:
            com_alerta.append(arq.name)
        mapas.append((ancora, arq.name, titulo_mapa, sec_html))

    if not mapas:
        sys.exit(
            f"Nenhum mapa selecionado em {args.entrada}"
            + (f" ({len(ignorados)} ignorados por [VERIFICAR])." if ignorados else ".")
        )

    # Carrega anexos HTML/SVG opcionais (somente no modo volume)
    anexos_list = []
    if not modo_unico and args.anexos and args.anexos.is_dir():
        for arq_anexo in sorted(args.anexos.glob("*.html")):
            raw = arq_anexo.read_text(encoding="utf-8")
            m_id = re.search(r'id="([^"]+)"', raw)
            m_tit = re.search(r'data-titulo="([^"]+)"', raw)
            m_sig = re.search(r'data-sigla="([^"]+)"', raw)
            anexos_list.append((
                m_id.group(1) if m_id else f"anexo-{len(anexos_list)+1}",
                m_sig.group(1) if m_sig else f"A{len(anexos_list)+1}",
                m_tit.group(1) if m_tit else arq_anexo.stem,
                raw,
            ))

    css_text = CSS_PATH.read_text(encoding="utf-8")
    if modo_unico:
        corpo = mapas[0][3].replace(
            '<span class="rodape-pag" data-pag-placeholder=""></span>', ""
        )
        doc_title = mapas[0][2]
    else:
        total_pags = len(mapas) + len(anexos_list) + 2  # 1 capa + 1 sumário + N mapas + M anexos
        sumario_itens = []
        secoes_paginadas = []
        for idx, (ancora, _, t, sec) in enumerate(mapas):
            num_pag = idx + 3  # pág. 1 = capa, pág. 2 = sumário, pág. 3+ = mapas
            sumario_itens.append(
                f'<li><a href="#{ancora}">'
                f'<span class="sumario-num">{idx + 1:02d}</span>'
                f'<span class="sumario-titulo">{html.escape(t)}</span>'
                f'<span class="sumario-pontilhado"></span>'
                f'<span class="sumario-pag">{num_pag}</span>'
                f"</a></li>"
            )
            secoes_paginadas.append(
                sec.replace(
                    '<span class="rodape-pag" data-pag-placeholder=""></span>',
                    f'<span class="rodape-pag">Pág. {num_pag} / {total_pags}</span>',
                )
            )
        anexos_html_parts = []
        if anexos_list:
            sumario_itens.append('<li class="sumario-sep">Anexos estratégicos (infográficos)</li>')
            for idx_a, (ancora_a, sigla_a, tit_a, raw_a) in enumerate(anexos_list):
                num_pag = len(mapas) + idx_a + 3
                sumario_itens.append(
                    f'<li class="sumario-anexo"><a href="#{ancora_a}">'
                    f'<span class="sumario-num sumario-sigla">{html.escape(sigla_a)}</span>'
                    f'<span class="sumario-titulo">{html.escape(tit_a)}</span>'
                    f'<span class="sumario-pontilhado"></span>'
                    f'<span class="sumario-pag">{num_pag}</span>'
                    f"</a></li>"
                )
                anexos_html_parts.append(
                    raw_a.replace("{{PAG_ATUAL}}", str(num_pag)).replace("{{PAG_TOTAL}}", str(total_pags))
                )

        sumario = "".join(sumario_itens)
        # Estatísticas dinâmicas para a capa
        materias_unicas = []
        for _, arq_nome, _, _ in mapas:
            arq_p = Path(args.entrada) / arq_nome
            if arq_p.is_file():
                m_meta, _ = parse_frontmatter(arq_p.read_text(encoding="utf-8"))
                mat = (m_meta.get("materia") or "").strip()
                if mat and mat not in materias_unicas:
                    materias_unicas.append(mat)
        n_mat = len(materias_unicas)
        materias_html = "".join(
            f'<span class="capa-chip">{html.escape(m)}</span>' for m in materias_unicas
        )
        capa_sub_extra = f" • {len(anexos_list)} anexos" if anexos_list else ""
        import base64 as _b64
        logo_path = CSS_PATH.parent / "logo-receita-federal.png"
        logo_html = ""
        if logo_path.is_file():
            b64_logo = _b64.b64encode(logo_path.read_bytes()).decode("ascii")
            logo_html = (
                f'<div class="capa-logo-box">'
                f'<img class="capa-logo" src="data:image/png;base64,{b64_logo}" alt="Receita Federal" />'
                f'</div>'
            )
        capa = (
            '<section class="capa capa-dossie">'
            '<div class="capa-hero">'
            '<svg class="capa-pattern" viewBox="0 0 400 200" preserveAspectRatio="xMidYMid slice" aria-hidden="true">'
            '<defs><pattern id="grid-rfb" width="24" height="24" patternUnits="userSpaceOnUse">'
            '<path d="M24 0H0v24" fill="none" stroke="rgba(255,255,255,0.08)" stroke-width="0.8"/>'
            '</pattern></defs>'
            '<rect width="400" height="200" fill="url(#grid-rfb)"/>'
            '<circle cx="355" cy="48" r="78" fill="none" stroke="rgba(180,125,30,0.28)" stroke-width="1.2"/>'
            '<circle cx="355" cy="48" r="52" fill="none" stroke="rgba(255,255,255,0.12)" stroke-width="0.9"/>'
            '</svg>'
            '<div class="capa-hero-top">'
            '<span class="capa-selo">DOSSIÊ FISCAL · RFB 2026</span>'
            '<span class="capa-banca">BANCA FGV · EDITAL Nº 1/2026</span>'
            '</div>'
            '<div class="capa-hero-main">'
            '<div class="capa-hero-body">'
            '<div class="capa-eyebrow">CADERNO DE MAPAS MENTAIS DE REVISÃO</div>'
            f'<h1>{html.escape(titulo_vol)}</h1>'
            '<p class="capa-subtitulo">Analista-Tributário e Auditor-Fiscal da Receita Federal do Brasil — '
            '1 página A4 por tema, com fontes primárias oficiais e pegadinhas no padrão FGV.</p>'
            '</div>'
            f'{logo_html}'
            '</div>'
            '</div>'
            '<div class="capa-corpo">'
            '<div class="capa-stats">'
            f'<div class="capa-stat"><span class="capa-stat-num">{len(mapas)}</span><span class="capa-stat-lbl">Mapas de 1 página</span></div>'
            f'<div class="capa-stat"><span class="capa-stat-num">{total_pags}</span><span class="capa-stat-lbl">Páginas totais{capa_sub_extra}</span></div>'
            f'<div class="capa-stat"><span class="capa-stat-num">{n_mat}</span><span class="capa-stat-lbl">Disciplinas cobertas</span></div>'
            '<div class="capa-stat"><span class="capa-stat-num">21/03/27</span><span class="capa-stat-lbl">Data da prova</span></div>'
            '</div>'
            '<div class="capa-materias">'
            '<div class="capa-materias-titulo">DISCIPLINAS DESTE VOLUME</div>'
            f'<div class="capa-chips">{materias_html}</div>'
            '</div>'
            '<div class="capa-guia">'
            '<div><strong>Como revisar:</strong> leia o <em>Conceito-chave</em>, confira o <em>Exemplo prático</em>, '
            'trave nas <em>Pegadinhas FGV</em> e valide no <em>Checklist</em>.</div>'
            '</div>'
            '</div>'
            '<div class="capa-rodape">'
            '<span>Dossiê Fiscal · Uso pessoal de revisão · Baseado em legislação oficial</span>'
            '<span class="capa-rodape-dir">ATRFB • 2026/2027</span>'
            '</div>'
            '</section>'
        )
        indice = f'<section class="sumario"><h1>Sumário</h1><ul>{sumario}</ul></section>'
        corpo = capa + indice + "".join(secoes_paginadas) + "".join(anexos_html_parts)
        doc_title = titulo_vol

    orient = args.orientacao
    page_css = (
        "\n@page { size: A4 portrait; margin: 4.5mm 5.5mm; }\n"
        if orient == "retrato"
        else "\n@page { size: A4 landscape; margin: 4.5mm 5.5mm; }\n"
    )
    fit_w_mm = 199 if orient == "retrato" else 286
    fit_h_mm = 286 if orient == "retrato" else 199
    body_cls = f' class="preview-tela" data-orientacao="{orient}"' if args.html else f' data-orientacao="{orient}"'
    style_tag = f"<style>\n{css_text}{page_css}</style>" if args.html else ""
    autofit_js = f"""<script>
(function(){{
  function mmToPx(mm){{ return mm * 96 / 25.4; }}
  function fitAll(){{
    var maxH = mmToPx({fit_h_mm});
    var mapas = document.querySelectorAll('section.mapa');
    for (var i = 0; i < mapas.length; i++){{
      var m = mapas[i];
      var cols = m.querySelector('.mapa-colunas');
      if (!cols) continue;
      var prevW = m.style.width, prevH = m.style.height, prevMaxH = m.style.maxHeight;
      var prevMinH = m.style.minHeight, prevPad = m.style.padding, prevOv = m.style.overflow;
      m.style.width = '{fit_w_mm}mm';
      m.style.minHeight = '0';
      m.style.height = 'auto';
      m.style.maxHeight = 'none';
      m.style.padding = '0';
      m.style.overflow = 'visible';
      var lo = 5.8, hi = 10.5, best = lo;
      for (var step = 0; step < 12; step++){{
        var mid = (lo + hi) / 2;
        m.style.fontSize = mid.toFixed(2) + 'pt';
        m.style.lineHeight = (mid >= 8.2 ? 1.24 : (mid >= 7.2 ? 1.18 : 1.13)).toFixed(2);
        var h = m.getBoundingClientRect().height;
        if (h <= maxH - 4){{ best = mid; lo = mid; }} else {{ hi = mid; }}
      }}
      m.style.fontSize = best.toFixed(2) + 'pt';
      m.style.lineHeight = (best >= 8.2 ? 1.24 : (best >= 7.2 ? 1.18 : 1.13)).toFixed(2);
      m.setAttribute('data-autofit-pt', best.toFixed(2));
      m.style.width = prevW;
      m.style.minHeight = prevMinH;
      m.style.height = prevH;
      m.style.maxHeight = prevMaxH;
      m.style.padding = prevPad;
      m.style.overflow = prevOv;
    }}
  }}
  if (document.readyState === 'loading'){{
    document.addEventListener('DOMContentLoaded', fitAll);
  }} else {{
    fitAll();
  }}
  window.addEventListener('beforeprint', fitAll);
}})();
</script>""" if args.html else ""
    documento = (
        f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">'
        f"<title>{html.escape(doc_title)}</title>{style_tag}</head>"
        f"<body{body_cls}>{corpo}{autofit_js}</body></html>"
    )

    args.destino.parent.mkdir(parents=True, exist_ok=True)
    if args.html:
        args.destino.write_text(documento, encoding="utf-8")
        print(f"HTML de prévia gerado: {args.destino} ({len(mapas)} mapa(s))")
    else:
        try:
            from weasyprint import CSS, HTML
        except ImportError as exc:
            sys.exit(
                f"Dependência ausente ({exc.name}). Instale com: pip install weasyprint "
                "(ou use --html para gerar prévia HTML)."
            )
        HTML(string=documento).write_pdf(args.destino, stylesheets=[CSS(filename=str(CSS_PATH))])
        print(f"PDF gerado: {args.destino} ({len(mapas)} mapa(s))")

    print(f"Incluídos ({len(mapas)}): {[nome for _, nome, _, _ in mapas]}")
    if ignorados:
        print(f"Excluídos por [VERIFICAR] ({len(ignorados)}): {ignorados}")
    elif com_alerta:
        print(f"Atenção — incluídos com [VERIFICAR] ({len(com_alerta)}): {com_alerta}")


if __name__ == "__main__":
    main()
