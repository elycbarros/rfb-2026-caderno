---
caderno: Caderno de Mapas • RFB 2026 (ATRFB)
edital: rfb-2026-atrfb
mapa: "006"
codigo: RFB-AT-BAS-006
materia: Raciocínio Lógico-Matemático e Estatística
item_edital: "1.1 a 1.5 (Lógica proposicional, conjuntos, porcentagem, juros, proporcionalidade e medidas)"
tema: Lógica Proposicional, Conjuntos e Matemática Básica
subtitulo: Conectivos, tabela-verdade, negações (De Morgan), equivalências, quantificadores, conjuntos e juros
banca: multipla_escolha
fonte: Edital nº 1/2026 – RFB (RLM 1.1–1.5)
---

# Lógica Proposicional, Conjuntos e Matemática Básica

## Conceito-chave
Uma **proposição** é uma sentença declarativa fechada que pode ser valorada como **verdadeira (V)** ou **falsa (F)**. Conectivos combinam proposições em tabelas-verdade fixas; **equivalências** preservam o valor lógico e **negações** o invertem integralmente.

## Esquema
- Raiz: **Lógica, Conjuntos & Matemática Básica**
- Ramo 1: **Conectivos & Negações** | `¬(p∧q) ≡ ¬p∨¬q` · `¬(p∨q) ≡ ¬p∧¬q` · `¬(p→q) ≡ p∧¬q` *(MANÉ)*
- Ramo 2: **Equivalência da Condicional** | `p→q ≡ ¬q→¬p` *(contrapositiva)* · `p→q ≡ ¬p∨q` *(NE-OU)*
- Ramo 3: **Conjuntos & Juros** | `n(A∪B) = n(A)+n(B)−n(A∩B)` · Simples `J=C·i·t` · Composto `M=C·(1+i)^t`

## Ideia central
Na prova FGV, os **3 atalhos de ouro** são: (1) **negação do "Se... então"** é **MA-NÉ** (**MA**ntém a 1ª e **NE**ga a 2ª, trocando por **E**); (2) **equivalência do "Se... então"** é **inverte e nega** (`¬q → ¬p`) ou **NE-OU** (`¬p ∨ q`); e (3) **negação de "Todo A é B"** é **"Algum A não é B"** (nunca "Nenhum").

## Lógica proposicional e quantificadores
- **Quando cada conectivo é F ou V:**
  - `p ∧ q` (**E**): só é **V** se **ambas** forem V.
  - `p ∨ q` (**OU**): só é **F** se **ambas** forem F.
  - `p ⊻ q` (**OU...OU**): **V** quando os valores são **diferentes**.
  - `p → q` (**SE...ENTÃO**): só é **F** no caso **V → F** (*Vera Fischer*).
  - `p ↔ q` (**SE E SOMENTE SE**): **V** quando os valores são **iguais**.
- **Negação dos quantificadores:**
  - `¬(Todo A é B)` = **Algum / Pelo menos um / Existe** A **não é** B.
  - `¬(Nenhum A é B)` = **Algum** A **é** B.
  - `¬(Algum A é B)` = **Nenhum** A **é** B.

> **Síntese:** para negar **"Todo"**, troque por **"Algum não"** (ou "Pelo menos um não").

## Conjuntos, porcentagem, juros e medidas
- **União de 2 conjuntos:** `n(A ∪ B) = n(A) + n(B) − n(A ∩ B)`.
- **Aumentos/descontos sucessivos:** multiplique os fatores! Ex.: +20% e depois −20% = `1,2 × 0,8 = 0,96` (**queda de 4%**, não zero!).
- **Juros simples:** `J = C · i · t` e `M = C · (1 + i · t)` (taxa e tempo na mesma unidade!).
- **Juros compostos:** `M = C · (1 + i)^t` (regime de juros sobre juros).
- **Proporcionalidade:** **direta** (`y/x = k`, regra de três simples); **inversa** (`x · y = k`, inverte uma razão).
- **Medidas:** `1 m³ = 1.000 L` · `1 ha = 10.000 m²` · `1 km = 1.000 m` · `1 kg = 1.000 g` · `1 h = 3.600 s`.

> **Síntese:** **+10% seguido de −10%** resulta em **−1%** (`1,1 × 0,9 = 0,99`).

## Exemplo prático
Um preço sofre aumento de 25% e, no mês seguinte, desconto de 20%.
- **Alternativa (múltipla escolha — FGV):** "Após as duas operações, o preço final é **5% superior** ao preço inicial."
- **GABARITO: INCORRETA.** Multiplicando os fatores: `1,25 × 0,80 = 1,00`. O preço final é **exatamente igual** ao preço inicial (0% de variação).

## Cuidado com a pegadinha
- [ERRO] A negação da proposição **"Se chove, então faz frio"** é **"Se não chove, então não faz frio"**.
- [CERTO] Negação do `→` é **MA-NÉ**: **"Chove E não faz frio"** (`p ∧ ¬q`).
- [ERRO] A negação de **"Todo servidor é pontual"** é **"Nenhum servidor é pontual"**.
- [CERTO] A negação é **"Algum (pelo menos um) servidor não é pontual"**.
- [ERRO] A equivalência de `p → q` é `q → p` (inversa simples).
- [CERTO] A equivalência é a **contrapositiva** (`¬q → ¬p`) ou **`¬p ∨ q`**.

## Não confunda
- **Negação de `p → q` × Equivalência:** `p ∧ ¬q` (MA-NÉ) × `¬q → ¬p` ou `¬p ∨ q` (NE-OU).
- **`V → F`:** único caso em que a condicional é **falsa**.
- **Juros simples × compostos:** linear (`1 + i·t`) × exponencial (`(1 + i)^t`).
- **Aumento e desconto iguais:** sempre geram **redução líquida** (`-x²/100 %`).

## Memorize
| Gatilho da questão | Fórmula / Equivalência |
|---|---|
| `¬(p → q)` | **`p ∧ ¬q`** (MA-NÉ) |
| `p → q` equivalente | **`¬q → ¬p`** ou **`¬p ∨ q`** |
| `¬(Todo A é B)` | **Algum A não é B** |
| `n(A ∪ B)` | `n(A) + n(B) − n(A ∩ B)` |
| Volume ↔ Litro | **`1 m³ = 1.000 L`** |
| +20% e −20% | **`−4%`** (`1,2 × 0,8 = 0,96`) |

## Checklist de revisão
- [ ] Sei negar `∧`, `∨`, `→` e os 3 quantificadores sem hesitar?
- [ ] Lembro das 2 equivalências da condicional (`¬q → ¬p` e `¬p ∨ q`)?
- [ ] Uso fatores multiplicativos em aumentos e descontos sucessivos?
- [ ] Sei converter `m³ → L`, `ha → m²` e `h → s`?
