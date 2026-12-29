---
caderno: Caderno de Mapas • RFB 2026 (AFRFB)
edital: rfb-2026-afrfb
mapa: "059"
codigo: RFB-AF-BAS-029
materia: Raciocínio Lógico-Matemático e Estatística
item_edital: "AFRFB — Estatística 2.5 (Séries temporais)"
tema: Séries Temporais — Componentes, Médias Móveis e Suavização
subtitulo: Tendência, sazonalidade, ciclo e ruído (modelos aditivo × multiplicativo) e previsão
banca: multipla_escolha
fonte: Edital nº 1/2026 – RFB (AFRFB — Estatística 2.5)
---

# Séries Temporais — Componentes, Médias Móveis e Suavização

## Conceito-chave
Uma **série temporal** é uma sequência de observações indexadas no **tempo** (diária, mensal, trimestral, anual). Sua decomposição clássica separa **4 componentes**: **Tendência (`T`)**, **Sazonalidade (`S`)**, **Ciclo (`C`)** e **Aleatório/Irregular (`I`)**.

## Esquema
- Raiz: **Séries Temporais (AFRFB)**
- Ramo 1: **4 Componentes** | **Tendência** (longo prazo) · **Sazonalidade** (período fixo ≤ 1 ano) · **Ciclo** (flutuações > 1 ano) · **Irregular** (ruído)
- Ramo 2: **Modelos de Decomposição** | **Aditivo:** `Y = T + S + C + I` (amplitude constante) · **Multiplicativo:** `Y = T × S × C × I` (proporcional)
- Ramo 3: **Previsão & Estacionariedade** | **Média móvel** (suaviza) · **Suavização exponencial** (mais peso ao recente) · Série **estacionária** (média/var constantes)

## Ideia central
Na prova FGV, as 3 pegadinhas favoritas são: (1) **sazonalidade** tem período **fixo e conhecido** (ex.: pico no Natal, todo dezembro), enquanto **ciclo** tem duração **variável** (ex.: crises econômicas de 3–7 anos); (2) no modelo **multiplicativo**, a amplitude sazonal **cresce junto com a tendência**; e (3) **média móvel simples** atribui **pesos iguais**, enquanto **suavização exponencial** dá **maior peso às observações mais recentes**.

## Os 4 componentes e modelos de decomposição
- **Tendência (`T`):** movimento suave e persistente de **longo prazo** (crescimento, queda ou estabilidade).
- **Sazonalidade (`S`):** padrão que se repete em intervalos **fixos e regulares** (dia da semana, mês, trimestre — ex.: varejo em dezembro).
- **Ciclo (`C`):** oscilações de **médio/longo prazo** em torno da tendência, com **período e amplitude irregulares** (expansão e recessão econômica).
- **Irregular / Aleatório (`I` ou `ε`):** ruído imprevisível (ex.: greve, enchente, choque externo).
- **Modelo aditivo (`Y = T + S + C + I`):** a variação sazonal é **constante** em valor absoluto, independentemente do nível da série.
- **Modelo multiplicativo (`Y = T × S × C × I`):** a variação sazonal é **proporcional** ao nível/tendência da série.

> **Síntese:** **sazonalidade** = calendário **fixo**; **ciclo** = ondas **variáveis** de médio/longo prazo.

## Suavização e estacionariedade
- **Média móvel simples (`MM_k`):** média aritmética dos últimos `k` períodos. Suaviza oscilações aleatórias; quanto **maior** o `k`, **mais suave** (e mais lenta a reação).
- **Suavização exponencial simples:** `ŷ_{t+1} = α·y_t + (1−α)·ŷ_t` (`0 < α < 1`). **Quanto maior `α`**, maior o peso dado à observação **mais recente**.
- **Série estacionária:** possui **média constante**, **variância constante** e autocovariância que depende apenas da defasagem (*lag*), **não** do tempo — condição exigida em modelos clássicos como **ARMA**.

> **Síntese:** **tendência** ou **sazonalidade** violam a **estacionariedade** (é preciso diferenciar a série — ex.: ARIMA).

## Exemplo prático
A arrecadação tributária brasileira apresenta forte aumento todo mês de dezembro (13º salário e vendas de fim de ano), crescendo proporcionalmente ao PIB ao longo da década.
- **Alternativa (múltipla escolha — FGV):** "O pico recorrente em todo mês de dezembro é classificado como componente **cíclico**, e o crescimento proporcional sugere um modelo **aditivo**."
- **GABARITO: INCORRETA.** Há **dois erros**: (1) padrão que se repete em data **fixa do calendário** é **sazonalidade** (não ciclo); e (2) variação **proporcional** ao nível da série indica modelo **multiplicativo**.

## Cuidado com a pegadinha
- [ERRO] Uma série com **tendência crescente** e **sazonalidade forte** é classificada como **estacionária**.
- [CERTO] Série estacionária tem **média e variância constantes** no tempo (sem tendência/sazonalidade).
- [ERRO] Na **suavização exponencial**, valores de `α` próximos de **0** dão maior peso às observações **mais recentes**.
- [CERTO] **`α` próximo de 1** privilegia o passado **recente**; `α` próximo de 0 suaviza fortemente com base no histórico antigo.
- [ERRO] **Médias móveis** atribuem pesos exponencialmente decrescentes às observações passadas.
- [CERTO] A média móvel **simples** atribui **pesos iguais** aos `k` períodos.

## Não confunda
- **Sazonalidade × Ciclo:** período **fixo** (calendário) × período **variável** (economia).
- **Aditivo × Multiplicativo:** amplitude **constante** (`+`) × amplitude **proporcional** (`×`).
- **Média móvel × Suavização exponencial:** **pesos iguais** (`k` termos) × **peso maior ao recente** (`α`).
- **Estacionária:** média e variância **constantes** ao longo do tempo.

## Memorize
| Gatilho da questão | Conceito / Regra |
|---|---|
| Repete todo ano na mesma época | **Sazonalidade** |
| Oscilação irregular de vários anos | **Ciclo** |
| Amplitude sazonal proporcional | Modelo **multiplicativo** |
| Peso ao dado mais recente (`α → 1`) | **Suavização exponencial** |
| Média e variância constantes | Série **estacionária** |
| `MM_k` maior | Série **mais suave** (reação mais lenta) |

## Checklist de revisão
- [ ] Diferencio os 4 componentes (**T, S, C, I**), sobretudo **sazonalidade × ciclo**?
- [ ] Sei quando escolher modelo **aditivo** × **multiplicativo**?
- [ ] Lembro o efeito de `α` na **suavização exponencial** e de `k` na **média móvel**?
- [ ] Sei a definição de **série estacionária**?
