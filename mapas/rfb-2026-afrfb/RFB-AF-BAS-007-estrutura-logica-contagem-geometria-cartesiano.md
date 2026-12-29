---
caderno: Caderno de Mapas • RFB 2026 (AFRFB)
edital: rfb-2026-afrfb
mapa: "007"
codigo: RFB-AF-BAS-007
materia: Raciocínio Lógico-Matemático e Estatística
item_edital: "1.6 a 1.13 (Estrutura lógica, contagem, geometria e plano cartesiano)"
tema: Estrutura Lógica, Contagem, Geometria e Plano Cartesiano
subtitulo: Análise combinatória (P/A/C), área/perímetro, Pitágoras, polígonos e distância entre dois pontos
banca: multipla_escolha
fonte: Edital nº 1/2026 – RFB (RLM 1.6–1.13)
---

# Estrutura Lógica, Contagem, Geometria e Plano Cartesiano

## Conceito-chave
Problemas de **estrutura lógica** resolvem-se por tabela de associação ou eliminação de hipóteses. Na **análise combinatória**, a pergunta-chave é se a **ordem importa** (**Arranjo** × **Combinação**). Na **geometria** e no **plano cartesiano**, áreas, Pitágoras e distância entre dois pontos resolvem a maior parte das questões FGV.

## Esquema
- Raiz: **Contagem, Geometria & Lógica**
- Ramo 1: **Contagem** | **PFC** (multiplica escolhas) · **Permutação** `n!` · **Arranjo** (ordem importa) · **Combinação** (ordem **não** importa)
- Ramo 2: **Geometria Plana** | Triângulo `b·h/2` · Trapézio `(B+b)·h/2` · Círculo `πr²` · **Pitágoras** `a² = b² + c²`
- Ramo 3: **Plano Cartesiano** | Distância `d = √[(x₂−x₁)² + (y₂−y₁)²]` · Ponto médio `((x₁+x₂)/2, (y₁+y₂)/2)`

## Ideia central
Na prova FGV, antes de aplicar qualquer fórmula de combinatória, faça **uma pergunta**: *se eu trocar a ordem dos escolhidos, muda o resultado?*
- **Sim (muda):** senha, pódio, fila, cargos distintos → **Arranjo / Permutação**.
- **Não (mesmo grupo):** comissão, dupla sem cargo, equipe → **Combinação**.

## Análise combinatória e problemas lógicos
- **Princípio Fundamental da Contagem (PFC):** eventos **sucessivos/independentes** ("e") → **multiplica**; eventos **mutuamente exclusivos** ("ou") → **soma**.
- **Permutação simples:** `Pₙ = n!`. Com repetição: `n! / (a!·b!…)`.
- **Arranjo simples (ordem importa):** `A(n,p) = n! / (n − p)!`.
- **Combinação simples (ordem NÃO importa):** `C(n,p) = n! / [p! · (n − p)!]`.
- **Princípio da Casa dos Pombos:** para garantir **pelo menos 2** no mesmo grupo com `k` categorias, retire `k + 1` elementos.
- **Lógica sequencial e matrizes:** identificar padrão (PA/PG, diferenças, alternância) e checar **linhas × colunas** em questões de associação.

> **Síntese:** **senhas e pódios** = ordem importa (**Arranjo**); **comissões e grupos** = ordem não importa (**Combinação**).

## Geometria básica e plano cartesiano
- **Soma dos ângulos internos:** triângulo = **180°**; polígono convexo de `n` lados = **`(n − 2) · 180°`**.
- **Áreas essenciais:**
  - Quadrado: `L²` | Retângulo: `b · h` | Triângulo: `(b · h) / 2`
  - Trapézio: `((B + b) · h) / 2` | Losango: `(D · d) / 2` | Círculo: `π · r²`
- **Comprimento da circunferência:** `C = 2πr`.
- **Teorema de Pitágoras (triângulo retângulo):** `a² = b² + c²` (trio clássico: **3, 4, 5** e múltiplos como 6, 8, 10).
- **Plano cartesiano:**
  - Distância entre `A(x₁, y₁)` e `B(x₂, y₂)`: `d = √[(x₂ − x₁)² + (y₂ − y₁)²]`.
  - Ponto médio: `M = ((x₁ + x₂)/2 , (y₁ + y₂)/2)`.

> **Síntese:** dobrou o lado de uma figura plana → a **área** multiplica por **`2² = 4`** (razão linear `k` → razão de área `k²`).

## Exemplo prático
Um setor precisa formar uma **comissão** de **3 servidores** distintos (sem cargos diferenciados) a partir de um grupo de **5 servidores**.
- **Alternativa (múltipla escolha — FGV):** "Há **60** comissões diferentes possíveis, pois trata-se de um arranjo simples `A(5,3) = 5 × 4 × 3`."
- **GABARITO: INCORRETA.** Como a comissão não tem cargos diferenciados, a **ordem não importa** — trata-se de **Combinação**: `C(5,3) = 5! / (3! · 2!) = (5 × 4) / 2 = 10` comissões.

## Cuidado com a pegadinha
- [ERRO] Se os lados de um quadrado **triplicam**, sua **área** também **triplica**.
- [CERTO] A área multiplica pelo **quadrado** da razão: `3² = 9` vezes maior.
- [ERRO] No cálculo de **comissões sem cargos**, aplica-se a fórmula de **Arranjo**.
- [CERTO] Sem distinção de cargos/funções, a ordem não importa → **Combinação**.
- [ERRO] A soma dos ângulos internos de um pentágono (5 lados) é **360°**.
- [CERTO] `(5 − 2) × 180° = 540°`.

## Não confunda
- **Arranjo × Combinação:** ordem importa (pódio/senha) × ordem não importa (comissão).
- **Perímetro × Área:** soma dos lados (unidade linear) × superfície (`m²`, escala `k²`).
- **Trio pitagórico 3-4-5:** se catetos são 6 e 8, hipotenusa é **10**.
- **Casa dos Pombos:** pior caso primeiro, depois `+1` para garantir.

## Memorize
| Gatilho da questão | Fórmula / Regra |
|---|---|
| Combinação (ordem **não** importa) | `C(n,p) = n! / [p!(n−p)!]` |
| Soma ângulos internos (`n` lados) | `(n − 2) · 180°` |
| Área do trapézio | `(B + b) · h / 2` |
| Razão linear `k` → Área | Multiplica por **`k²`** |
| Distância no plano cartesiano | `√[(Δx)² + (Δy)²]` |
| Garantir 2 da mesma cor (`k` cores) | Retirar **`k + 1`** |

## Checklist de revisão
- [ ] Sei decidir na hora entre **Arranjo** e **Combinação**?
- [ ] Lembro das fórmulas de área (triângulo, trapézio, losango, círculo)?
- [ ] Sei o trio **3-4-5** e a distância entre dois pontos no plano cartesiano?
- [ ] Lembro que se o lado multiplica por `k`, a área multiplica por `k²`?
