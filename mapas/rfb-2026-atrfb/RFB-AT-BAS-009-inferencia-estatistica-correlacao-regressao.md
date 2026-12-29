---
caderno: Caderno de Mapas • RFB 2026 (ATRFB)
edital: rfb-2026-atrfb
mapa: "009"
codigo: RFB-AT-BAS-009
materia: Raciocínio Lógico-Matemático e Estatística
item_edital: "2.3 (Inferência estatística) e 2.4 (Correlação e regressão)"
tema: Inferência Estatística, Correlação e Regressão
subtitulo: Amostragem, intervalos de confiança, testes de hipóteses, valor-p, erros Tipo I/II, correlação e regressão
banca: multipla_escolha
fonte: Edital nº 1/2026 – RFB (Estatística 2.3–2.4)
---

# Inferência Estatística, Correlação e Regressão

## Conceito-chave
A **inferência estatística** generaliza conclusões de uma **amostra** para uma **população** por meio de **estimação** (pontual e intervalar) e **testes de hipóteses** (`H₀` × `H₁`). A **correlação** mede a associação linear entre variáveis (`−1 ≤ r ≤ 1`), enquanto a **regressão** modela uma variável resposta `Y` em função de preditoras `X`.

## Esquema
- Raiz: **Inferência, Correlação & Regressão**
- Ramo 1: **Estimação & Amostragem** | Probabilística (aleatória, estratificada, sistemática, conglomerado) · **IC:** `x̄ ± z · σ/√n`
- Ramo 2: **Testes de Hipóteses** | **Erro Tipo I (`α`)**: rejeitar `H₀` verdadeira · **Erro Tipo II (`β`)**: não rejeitar `H₀` falsa · **Poder = `1 − β`**
- Ramo 3: **Correlação & Regressão** | Pearson `r ∈ [−1, 1]` · **`R² ∈ [0, 1]`** (simples/múltipla) · **Logística** (`Y` binária, `0/1`)

## Ideia central
Na prova FGV, os **3 acertos rápidos** são: (1) **se `valor-p ≤ α`, rejeita-se `H₀`** (memorize: *"se p é baixo, H₀ vai pro chão"*); (2) **aumentar `n` (tamanho da amostra)** **estreita** (melhora a precisão) o intervalo de confiança; e (3) **correlação não implica causalidade**, e regressão **logística** é para variável resposta **categórica/binária**.

## Amostragem, estimação e testes de hipóteses
- **Amostragem probabilística:** **aleatória simples** (mesma chance), **estratificada** (divide em estratos homogêneos e sorteia em cada), **conglomerados** (sorteia grupos/clusters inteiros) e **sistemática** (intervalo fixo `k`).
- **Estimação intervalar (IC):** `x̄ ± z_(α/2) · (σ / √n)`.
  - Aumentar nível de confiança (ex.: 95% → 99%) → **alarga** o IC.
  - Aumentar tamanho da amostra (`n`) → **estreita** o IC (reduz margem de erro).
- **Testes de hipóteses:**
  - **Erro Tipo I (`α` — nível de significância):** rejeitar `H₀` quando `H₀` é **verdadeira** (falso positivo).
  - **Erro Tipo II (`β`):** **não** rejeitar `H₀` quando `H₀` é **falsa** (falso negativo).
  - **Poder do teste (`1 − β`):** probabilidade de **rejeitar `H₀` quando ela é falsa**.
- **Regra do valor-p:** se **`valor-p ≤ α`** → **rejeita `H₀`** (resultado estatisticamente significativo).

> **Síntese:** **Erro Tipo I** = falso alarme (`α`); **Poder** = acertar o alarme (`1 − β`).

## Correlação e regressão
- **Correlação de Pearson (`r`):** varia de **`−1`** (negativa perfeita) a **`+1`** (positiva perfeita); **`r = 0`** indica ausência de relação **linear** (pode haver relação não linear!). **Correlação ≠ causalidade.**
- **Regressão linear simples:** `Y = β₀ + β₁X + ε` (estimada por **Mínimos Quadrados Ordinários — MQO**). `β₁` é a inclinação (variação média de `Y` quando `X` aumenta 1 unidade).
- **Coeficiente de determinação (`R²`):** varia entre **`0` e `1`** (`R² = r²` na simples). Indica a **proporção da variabilidade de `Y` explicada pelo modelo**.
- **Regressão linear múltipla:** duas ou mais variáveis explicativas (`X₁, X₂, …`); usa-se **`R² ajustado`** para comparar modelos com diferentes números de variáveis.
- **Regressão logística:** usada quando a variável dependente **`Y` é binária/categórica** (ex.: inadimplente = 1, adimplente = 0) — estima a **probabilidade** via função sigmoide (*logit*).

> **Síntese:** na regressão **linear**, `Y` é **contínua**; na **logística**, `Y` é **binária** (`0` ou `1`).

## Exemplo prático
Um teste de hipóteses com nível de significância **`α = 0,05`** retorna **`valor-p = 0,012`**.
- **Alternativa (múltipla escolha — FGV):** "Como o valor-p é menor que α, não se deve rejeitar a hipótese nula `H₀`, concluindo-se pela ausência de evidência estatística."
- **GABARITO: INCORRETA.** Como **`valor-p = 0,012 < 0,05 = α`**, a decisão correta é **rejeitar `H₀`** (há evidência estatística significativa a favor de `H₁`).

## Cuidado com a pegadinha
- [ERRO] Se o **valor-p** for menor que `α`, **aceita-se** a hipótese nula `H₀`.
- [CERTO] Se **`valor-p ≤ α`**, **rejeita-se `H₀`**.
- [ERRO] Uma correlação de Pearson igual a **zero** prova que duas variáveis são completamente independentes.
- [CERTO] Prova apenas ausência de relação **linear** (pode existir relação quadrática/curva).
- [ERRO] Para prever se um contribuinte é **adimplente (0) ou sonegador (1)**, o modelo ideal é a **regressão linear simples**.
- [CERTO] Variável resposta **binária** exige **regressão logística**.

## Não confunda
- **Erro Tipo I (`α`) × Tipo II (`β`):** rejeitar `H₀` verdadeira × não rejeitar `H₀` falsa.
- **Aumentar `n` × Aumentar confiança:** **estreita** o IC × **alarga** o IC.
- **`R²` × `R² ajustado`:** simples (sempre sobe ao adicionar variável) × múltipla (penaliza variável inútil).
- **Linear × Logística:** `Y` contínua × `Y` binária (`0/1`).

## Memorize
| Gatilho da questão | Regra / Fórmula |
|---|---|
| `valor-p ≤ α` | **Rejeita `H₀`** |
| Poder do teste | **`1 − β`** |
| Aumentar amostra (`n`) | **Estreita** o intervalo de confiança |
| Pearson `r = 0` | Sem relação **linear** (não prova independência) |
| `R²` | Proporção da variância de `Y` **explicada** |
| `Y` binária (0 ou 1) | **Regressão logística** |

## Checklist de revisão
- [ ] Sei a regra do **valor-p** (`p ≤ α` → rejeita `H₀`) e os **Erros Tipo I e II**?
- [ ] Lembro o efeito de aumentar `n` e de aumentar o nível de confiança no IC?
- [ ] Sei interpretar `r` (Pearson) e `R²` (coeficiente de determinação)?
- [ ] Diferencio regressão **linear** (`Y` contínua) de **logística** (`Y` binária)?
