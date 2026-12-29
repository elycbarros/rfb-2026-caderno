# Caderno de Mapas — RFB 2026 (Analista-Tributário)

Caderno de mapas mentais de 1 página por tema para o concurso da **Secretaria Especial da Receita Federal do Brasil (RFB)** — **Edital nº 1/2026** (18/12/2026).

| Campo | Detalhe |
| :--- | :--- |
| **Órgão** | Secretaria Especial da Receita Federal do Brasil (RFB) |
| **Cargo foco** | Analista-Tributário da Receita Federal do Brasil (**ATRFB**) |
| **Banca / Formato** | **FGV** · Múltipla escolha (5 alternativas, sem penalidade por erro) |
| **Data provável da prova** | **21/03/2027** (manhã: Básicos + Discursiva · tarde: Específicos) |
| **Vagas** | 116 (76 AC · 6 PcD · 2 Quil. · 3 Ind. · 29 Negros) |
| **Itens na matriz** | 49 (28 básicos + 21 específicos) |

## Identidade Visual Própria (Dossiê Fiscal — v3)

Para diferenciar imediatamente dos demais cadernos da coleção:

| Caderno | Paleta Principal | Layout da Capa & Cabeçalho |
| :--- | :--- | :--- |
| ANPD 2026 | Vinho `#6e1b2a` + Ardósia `#24303d` | Capa centralizada clássica |
| BACEN 2026 | Azul Petróleo `#0f3d5e` + Teal `#0d7377` | Capa editorial alinhada à esquerda com barra lateral |
| **RFB 2026** | **Verde Fiscal `#12453b` + Ouro/Âmbar `#b47d1e`** | **Capa "Dossiê Fiscal" (faixa superior dupla + selo dourado), título em serifa editorial e cabeçalho estilo ficha técnica** |

## Estrutura

* `editais/rfb-2026.pdf` — Edital oficial (minuta assinada em 17/12/2026).
* `editais/registro.json` — Catálogo de controle (`scripts/status.py`).
* `matriz/rfb-2026-atrfb.json` — Conteúdo programático literal item a item (49 itens).
* `fontes/rfb-2026-atrfb/` — Textos primários (leis, normas, INs, portarias).
* `mapas/rfb-2026-atrfb/` — Mapas em Markdown (1 página A4 por item).
* `template/mapa.css` — Tema visual exclusivo **RFB 2026 (Verde Fiscal & Ouro)**.
* `scripts/` — `status.py`, `validar.py`, `gerar_pdf.py`.
* `saida/` — PDFs finais compilados.

## Comandos Úteis

```bash
python3 scripts/status.py
python3 scripts/validar.py rfb-2026-atrfb
python3 scripts/gerar_pdf.py rfb-2026-atrfb --orientacao retrato
python3 scripts/gerar_pdf.py rfb-2026-atrfb --orientacao paisagem
```
