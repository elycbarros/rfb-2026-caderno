---
caderno: Caderno de Mapas • RFB 2026 (ATRFB)
edital: rfb-2026-atrfb
mapa: "008"
codigo: RFB-AT-BAS-008
materia: Raciocínio Lógico-Matemático e Estatística
item_edital: "2.1 (Estatística descritiva) e 2.2 (Probabilidade e distribuições)"
tema: Estatística Descritiva, Probabilidade e Distribuições
subtitulo: Média/mediana/moda, variância/desvio padrão/CV, probabilidade condicional, Bayes e Binomial/Poisson/Normal/Exponencial
banca: multipla_escolha
fonte: Edital nº 1/2026 – RFB (Estatística 2.1–2.2)
---

# Estatística Descritiva, Probabilidade e Distribuições

## Conceito-chave
A **estatística descritiva** resume os dados em **tendência central** (média, mediana, moda), **posição** (quartis/percentis) e **dispersão** (amplitude, variância, desvio padrão, CV). A **probabilidade** mede a chance de eventos (`0 ≤ P(A) ≤ 1`), modelados por distribuições **discretas** (Binomial, Poisson) ou **contínuas** (Normal, Exponencial).

## Esquema
- Raiz: **Estatística Descritiva & Probabilidade**
- Ramo 1: **Descritiva** | Média (sensível a *outliers*) · **Mediana** (robusta) · Moda · `DP = √Var` · **`CV = DP / Média`**
- Ramo 2: **Probabilidade** | `P(A∪B) = P(A)+P(B)−P(A∩B)` · Condicional `P(A|B) = P(A∩B)/P(B)` · Independência · Bayes
- Ramo 3: **Distribuições** | **Discretas:** Binomial, Poisson · **Contínuas:** Normal (`μ = Md = Mo`), Exponencial *(sem memória)*

## Ideia central
Na prova FGV, memorize as **propriedades de escala**: somar uma constante `k` a todos os dados **soma `k` na média**, mas **não altera variância nem desvio padrão**. Multiplicar todos por `k` **multiplica média e DP por `k`**, e a **variância por `k²`**.

## Tendência central, posição e dispersão
- **Média aritmética:** soma ÷ total. Muito sensível a valores extremos (*outliers*).
- **Mediana:** valor central dos dados **ordenados** (se `n` par, média dos 2 centrais). **Robusta** a *outliers*.
- **Moda:** valor mais frequente (pode ser amodal, unimodal, bimodal...).
- **Assimetria:** **simétrica** (`Média = Md = Mo`); **à direita/positiva** (`Média > Md > Mo`); **à esquerda/negativa** (`Média < Md < Mo`).
- **Dispersão:** **Variância** (`s²` ou `σ²`, em unidade ao quadrado) · **Desvio Padrão** (`DP = √Var`, mesma unidade dos dados) · **Coeficiente de Variação** (`CV = DP / Média`, adimensional — compara dispersão de conjuntos com escalas distintas!).
- **Posição:** **Q1** (25%), **Q2 = Mediana** (50%), **Q3** (75%). Intervalo interquartílico: `IIQ = Q3 − Q1`.

> **Síntese:** para comparar a dispersão entre **salários (R$)** e **idades (anos)**, use sempre o **Coeficiente de Variação (CV)**.

## Probabilidade e principais distribuições
- **União:** `P(A ∪ B) = P(A) + P(B) − P(A ∩ B)`. Se mutuamente exclusivos: `P(A ∩ B) = 0`.
- **Condicional:** `P(A | B) = P(A ∩ B) / P(B)`.
- **Independência:** `A` e `B` são independentes se `P(A ∩ B) = P(A) · P(B)`.
- **Teorema de Bayes:** atualiza a probabilidade da causa `B` dado que o efeito `A` ocorreu.
- **4 distribuições clássicas:**
  - **Binomial (discreta):** `n` ensaios independentes de Bernoulli (`p` sucesso). `E(X) = np` | `Var(X) = np(1−p)`.
  - **Poisson (discreta):** contagem de eventos raros por intervalo de tempo/espaço. **`E(X) = Var(X) = λ`**.
  - **Normal (contínua):** simétrica em sino, **`Média = Mediana = Moda`**. Regra empírica: **68%** (±1σ), **95%** (±2σ), **99,7%** (±3σ).
  - **Exponencial (contínua):** tempo entre eventos de Poisson; propriedade da **falta de memória**. `E(X) = 1/λ`.

> **Síntese:** **Poisson** tem uma assinatura inconfundível: **média igual à variância (`λ`)**.

## Exemplo prático
Todas as notas de uma turma (média = 6,0 e desvio padrão = 2,0) recebem um bônus de **+1,5 ponto**.
- **Alternativa (múltipla escolha — FGV):** "A nova média será **7,5** e o novo desvio padrão será **3,5**."
- **GABARITO: INCORRETA.** Somar uma constante (+1,5) **desloca a média** (`6,0 + 1,5 = 7,5`), mas **não altera a dispersão**: o desvio padrão continua **`2,0`**.

## Cuidado com a pegadinha
- [ERRO] Eventos **mutuamente exclusivos** (com probabilidade > 0) são sempre **independentes**.
- [CERTO] São conceitos distintos! Se `P(A∩B) = 0`, eles **não** podem ser independentes (pois `P(A)·P(B) > 0`).
- [ERRO] Na distribuição de **Poisson**, a variância é sempre menor que a média.
- [CERTO] Na Poisson, **`E(X) = Var(X) = λ`**.
- [ERRO] Na distribuição **Normal**, a média é maior que a mediana.
- [CERTO] A Normal é simétrica: **`Média = Mediana = Moda`**.

## Não confunda
- **Somar `k` × Multiplicar por `k`:** somar muda **só média**; multiplicar muda média/DP (`×k`) e variância (`×k²`).
- **Discreta × Contínua:** Binomial/Poisson × Normal/Exponencial.
- **Média × Mediana:** sensível a *outliers* × resistente a *outliers*.
- **Independência × Exclusão mútua:** `P(A∩B) = P(A)·P(B)` × `P(A∩B) = 0`.

## Memorize
| Gatilho da questão | Regra / Fórmula |
|---|---|
| Comparar dispersão (unidades diferentes) | **`CV = DP / Média`** |
| Somar `k` em todos os dados | `DP` e `Var` **não mudam** |
| Distribuição **Poisson** | **`E(X) = Var(X) = λ`** |
| Distribuição **Binomial** | `E(X) = np` · `Var(X) = np(1−p)` |
| Distribuição **Normal** | `68% / 95% / 99,7%` (±1σ, ±2σ, ±3σ) |
| **Exponencial** | Tempo entre eventos (**sem memória**) |

## Checklist de revisão
- [ ] Sei o efeito de somar e multiplicar constantes na média, no DP e na variância?
- [ ] Não confundo eventos **independentes** com **mutuamente exclusivos**?
- [ ] Lembro que na **Poisson**, `Média = Variância = λ`?
- [ ] Sei diferenciar Binomial, Poisson, Normal e Exponencial?
