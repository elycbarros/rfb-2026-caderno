---
caderno: Caderno de Mapas • RFB 2026 (ATRFB)
edital: rfb-2026-atrfb
mapa: "025"
codigo: RFB-AT-BAS-025
materia: Fluência em Dados
item_edital: "1 (Conceitos), 2 (Análise), 3 (Visualização / Microsoft Fabric), 4 (Governança) e 5 (Qualidade)"
tema: Conceitos, Análise, Visualização (Fabric), Governança e Qualidade
subtitulo: Atributos/métricas, analytics, Microsoft Fabric, bibliotecas Python/R/JS, governança e dimensões da qualidade
banca: multipla_escolha
fonte: Edital nº 1/2026 – RFB (item Fluência em Dados 1–5)
---

# Conceitos, Análise, Visualização (Fabric), Governança e Qualidade

## Conceito-chave
A **Fluência em Dados** parte da distinção entre **atributos** (variáveis/dimensões que descrevem o dado) e **métricas** (medidas quantitativas agregáveis). A **governança** organiza papéis e decisões (centralizada, compartilhada ou federada), enquanto a **qualidade** avalia se os dados são confiáveis e adequados ao uso.

## Esquema
- Raiz: **Fundamentos & Governança de Dados**
- Ramo 1: **Análise (Analytics)** | Descritiva (o que houve) · Diagnóstica (por quê) · Preditiva (tendências/projeções) · Prescritiva (o que fazer)
- Ramo 2: **Visualização** | **Microsoft Fabric** (OneLake, Lakehouse, Power BI) · Python (`matplotlib`/`seaborn`/`plotly`) · R (`ggplot2`) · JS (`D3.js`/`Chart.js`)
- Ramo 3: **Governança & Qualidade** | Centralizada · Compartilhada · Federada | Dimensões: acurácia, completude, consistência, atualidade, unicidade

## Ideia central
Na prova FGV, as pegadinhas clássicas são: (1) confundir **atributo** (ex.: UF, categoria, CPF) com **métrica** (ex.: soma de vendas, média); (2) trocar **governança federada** (autonomia de domínios com padrões comuns) por **centralizada**; e (3) misturar **dimensões de qualidade** (ex.: completude ≠ acurácia).

## Conceitos, análise e visualização (Microsoft Fabric)
- **Atributos × Métricas:** atributos descrevem/agrupam (categóricos ou identificadores); métricas são numéricas agregáveis (soma, contagem, média, razão).
- **Transformação de dados (ETL/ELT):** limpeza, padronização, normalização, agregação e enriquecimento para uso analítico.
- **Analytics:** agrupamentos (*clustering*), detecção de tendências (direção ao longo do tempo) e projeções (*forecasting* — estimativa futura baseada em séries históricas).
- **Microsoft Fabric:** plataforma unificada de dados e analytics em nuvem (**OneLake**, Data Engineering/Lakehouse, Data Warehouse, Data Science, Real-Time Intelligence e **Power BI**).
- **Bibliotecas de visualização:**
  - **Python:** `matplotlib`, `seaborn`, `plotly`, `altair`.
  - **R:** `ggplot2`, `plotly`, `lattice`.
  - **JavaScript:** `D3.js`, `Chart.js`, `ECharts`.

> **Síntese:** no **Microsoft Fabric**, o **OneLake** funciona como o "OneDrive dos dados" — um único lago lógico compartilhado entre todas as cargas.

## Governança e qualidade de dados
- **Papéis de governança:** *Data Owner* (dono de negócio, define regras e acesso), *Data Steward* (curador operacional da qualidade/metadados) e *Data Custodian* (TI, mantém infraestrutura, backup e segurança).
- **Modelos de governança:**
  - **Centralizada:** um único comitê/equipe dita e executa todas as regras.
  - **Compartilhada (híbrida):** padrões centrais definidos em conjunto com unidades de negócio.
  - **Federada:** autonomia dos domínios/áreas para gerir seus próprios dados, seguindo diretrizes globais comuns.
- **Dimensões da qualidade:** **acurácia/exatidão** (reflete a realidade), **completude** (sem valores ausentes), **consistência** (sem contradição entre sistemas), **atualidade/tempestividade** (no tempo certo), **unicidade** (sem duplicidade) e **validade** (respeita formato/domínio).

> **Síntese:** **Data Owner** decide o *quê*; **Data Steward** cuida do *como* (regras/qualidade); **Data Custodian** mantém a *infraestrutura*.

## Exemplo prático
Um painel da RFB exibe "Total de Arrecadação por Estado (UF) no mês de março". Um registro apresenta o campo `Valor_Arrecadado` preenchido com `R$ 100.000`, quando o valor real no DARF foi `R$ 10.000`.
- **Alternativa (múltipla escolha — FGV):** "Trata-se de falha na dimensão de **completude** dos dados, pois o campo numérico apresentou divergência em relação à realidade."
- **GABARITO: INCORRETA.** O campo está preenchido (há completude), mas **diverge da realidade** — trata-se de falha de **acurácia (exatidão)**. Além disso, `UF` é **atributo** e `Total de Arrecadação` é **métrica**.

## Cuidado com a pegadinha
- [ERRO] **Completude** significa que o dado está correto e corresponde ao mundo real.
- [CERTO] Correspondência com a realidade é **acurácia**; **completude** é ausência de valores em branco/faltantes.
- [ERRO] O **Data Custodian** (TI) é quem define as regras de negócio e autoriza quem pode acessar os dados.
- [CERTO] Quem define regras de negócio e acesso é o **Data Owner** (TI é custodiante técnico).
- [ERRO] `ggplot2` é uma biblioteca nativa de **Python** e `seaborn` é de **R**.
- [CERTO] `ggplot2` = **R**; `seaborn`/`matplotlib` = **Python**; `D3.js` = **JavaScript**.

## Não confunda
- **Atributo × Métrica:** UF/ano/CPF (descreve/agrupa) × soma/média/taxa (calcula/agrega).
- **Acurácia × Completude × Consistência:** correto × preenchido × sem contradição entre bases.
- **Centralizada × Federada:** uma equipe controla tudo × domínios autônomos sob padrões globais.
- **Data Owner × Steward × Custodian:** dono de negócio × curador de qualidade × guardião de TI.

## Memorize
| Gatilho da questão | Conceito / Biblioteca |
|---|---|
| Biblioteca de gráficos em **Python** | `matplotlib`, `seaborn`, `plotly` |
| Biblioteca de gráficos em **R** | `ggplot2` |
| Biblioteca de gráficos em **JS** | `D3.js`, `Chart.js` |
| Lago único do **Microsoft Fabric** | **OneLake** |
| Valor preenchido, mas errado | Falha de **acurácia** |
| Valor em branco / ausente | Falha de **completude** |

## Checklist de revisão
- [ ] Sei diferenciar **atributo** de **métrica**?
- [ ] Não confundo os papéis de *Owner*, *Steward* e *Custodian*?
- [ ] Sei associar as bibliotecas de visualização a Python, R e JavaScript?
- [ ] Diferencio **acurácia, completude, consistência, atualidade e unicidade**?
