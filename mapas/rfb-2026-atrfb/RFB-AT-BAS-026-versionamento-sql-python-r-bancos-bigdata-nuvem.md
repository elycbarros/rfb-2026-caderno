---
caderno: Caderno de Mapas • RFB 2026 (ATRFB)
edital: rfb-2026-atrfb
mapa: "026"
codigo: RFB-AT-BAS-026
materia: Fluência em Dados
item_edital: "6 (Versionamento), 7 (SQL/Python/R), 8 (Bancos), 9 (Big Data), 10 (Nuvem) e 11 (Ciência de dados)"
tema: Versionamento, SQL/Python/R, Bancos de Dados, Big Data e Nuvem
subtitulo: Git, comandos SQL, modelagem relacional × NoSQL, os Vs do Big Data, cloud e ciclo de ciência de dados
banca: multipla_escolha
fonte: Edital nº 1/2026 – RFB (item Fluência em Dados 6–11)
---

# Versionamento, SQL/Python/R, Bancos de Dados, Big Data e Nuvem

## Conceito-chave
Projetos de dados combinam **versionamento de código** (Git), **linguagens analíticas** (`SQL`, `Python`, `R`), **bancos relacionais** (SQL/tabelas, ACID) e **não relacionais** (NoSQL — documento, chave-valor, colunar, grafo), **arquitetura de Big Data** (Volume, Velocidade, Variedade, Veracidade, Valor) e **nuvem** (IaaS, PaaS, SaaS).

## Esquema
- Raiz: **Engenharia & Ciência de Dados**
- Ramo 1: **Git & Linguagens** | `clone/add/commit/push/pull/branch/merge` · **SQL** (`SELECT/JOIN/GROUP BY`) · **Python** (`pandas`) · **R** (`dplyr`)
- Ramo 2: **Bancos & Modelagem** | Relacional (PostgreSQL, Oracle, SQL Server) × NoSQL (MongoDB, Redis, Neo4j, Cassandra)
- Ramo 3: **Big Data, Nuvem & Ciclo** | Data Lake × Warehouse × Lakehouse · IaaS/PaaS/SaaS · CRISP-DM (entendimento → implantação)

## Ideia central
Na prova FGV, as pegadinhas favoritas são: (1) em SQL, **`WHERE`** filtra **linhas** antes do agrupamento e **`HAVING`** filtra **grupos** depois do `GROUP BY`; (2) em Git, **`commit`** é **local** e **`push`** envia para o repositório remoto; e (3) **Data Lake** armazena dados brutos (schema-on-read), enquanto **Data Warehouse** armazena dados estruturados e tratados (schema-on-write).

## Versionamento (Git) e Linguagens (SQL, Python, R)
- **Git (comandos essenciais):** `git init` (cria repo), `git clone` (copia remoto), `git add` (stage), `git commit` (grava versão **local**), `git push` (envia ao remoto), `git pull` (baixa + mescla), `git branch`/`checkout` (ramificações), `git merge` (une branches).
- **SQL (grupos):** **DDL** (`CREATE`, `ALTER`, `DROP`), **DML** (`INSERT`, `UPDATE`, `DELETE`), **DQL** (`SELECT`), **DCL** (`GRANT`, `REVOKE`), **TCL** (`COMMIT`, `ROLLBACK`).
- **Ordem lógica do SELECT:** `FROM/JOIN` → `WHERE` (filtra linhas) → `GROUP BY` → `HAVING` (filtra grupos) → `SELECT` → `ORDER BY`.
- **Python × R:** Python (`pandas`, `numpy`, `scikit-learn`) é multiparadigma e forte em produção/IA; R (`tidyverse`, `dplyr`, `ggplot2`) é especializado em estatística e análise exploratória.

> **Síntese:** **`WHERE`** **não** aceita funções de agregação (`SUM`, `COUNT`); use **`HAVING`** após o `GROUP BY`.

## Bancos de dados, Big Data, nuvem e ciência de dados
- **Relacional (RDBMS):** tabelas, chaves primária/estrangeira, esquema rígido, propriedades **ACID** (Atomicidade, Consistência, Isolamento, Durabilidade). Ex.: PostgreSQL, MySQL, Oracle, SQL Server.
- **NoSQL (4 tipos):** **Documento** (MongoDB), **Chave-valor** (Redis), **Colunar** (Cassandra/HBase) e **Grafo** (Neo4j). Esquema flexível, alta escalabilidade horizontal.
- **Big Data (5 Vs):** **Volume**, **Velocidade**, **Variedade**, **Veracidade** e **Valor**.
- **Nuvem (modelos de serviço):** **IaaS** (infraestrutura: VMs/rede), **PaaS** (plataforma pronta para código/BD), **SaaS** (software pronto via web).
- **Ciência de dados (ciclo CRISP-DM):** entendimento do negócio → entendimento dos dados → preparação → modelagem → avaliação → implantação. Papéis: **Engenheiro de Dados** (pipelines/infra), **Analista de Dados** (BI/SQL/relatórios) e **Cientista de Dados** (ML/estatística).

> **Síntese:** **Lakehouse** une a flexibilidade do Data Lake com a governança/ACID do Data Warehouse.

## Exemplo prático
Uma consulta SQL precisa listar apenas os contribuintes cujo **valor total pago** (`SUM(valor)`) no ano ultrapasse R$ 100.000.
- **Alternativa (múltipla escolha — FGV):** "Deve-se utilizar `SELECT contribuinte, SUM(valor) FROM pagamentos WHERE SUM(valor) > 100000 GROUP BY contribuinte`."
- **GABARITO: INCORRETA.** A cláusula **`WHERE`** atua **antes** do agrupamento e **não aceita** funções de agregação como `SUM`. O correto é usar **`HAVING SUM(valor) > 100000`** após o `GROUP BY`.

## Cuidado com a pegadinha
- [ERRO] No Git, o comando `git commit` envia automaticamente as alterações para o repositório remoto (GitHub).
- [CERTO] `git commit` salva apenas no repositório **local**; para enviar ao remoto usa-se **`git push`**.
- [ERRO] O **MongoDB** é um SGBD relacional baseado em tabelas e SQL estrito.
- [CERTO] MongoDB é **NoSQL orientado a documentos** (JSON/BSON).
- [ERRO] No **Data Lake**, os dados precisam ser integralmente modelados antes de serem armazenados (*schema-on-write*).
- [CERTO] O Data Lake usa ***schema-on-read*** (aceita dados brutos, estruturados e não estruturados).

## Não confunda
- **Git `commit` × `push`:** salva local × envia ao remoto.
- **SQL `WHERE` × `HAVING`:** filtra linhas (antes do `GROUP BY`) × filtra grupos (depois do `GROUP BY`).
- **DDL × DML × DCL:** estrutura (`CREATE/ALTER`) × dados (`INSERT/UPDATE/DELETE`) × permissões (`GRANT/REVOKE`).
- **Data Lake × Data Warehouse:** dados brutos (*schema-on-read*) × dados tratados (*schema-on-write*).

## Memorize
| Gatilho da questão | Resposta rápida |
|---|---|
| Filtrar resultado de `SUM`/`COUNT` | **`HAVING`** (nunca `WHERE`) |
| Enviar commits ao remoto (Git) | **`git push`** |
| Banco **NoSQL** de documentos | **MongoDB** |
| Banco **NoSQL** de grafos | **Neo4j** |
| Banco **NoSQL** chave-valor | **Redis** |
| 5 Vs do Big Data | Volume, Velocidade, Variedade, Veracidade, Valor |

## Checklist de revisão
- [ ] Sei a diferença entre `WHERE` e `HAVING` e os comandos DDL/DML/DCL/TCL?
- [ ] Não confundo `git commit` (local) com `git push` (remoto)?
- [ ] Sei os 4 tipos de NoSQL (documento, chave-valor, colunar, grafo) e exemplos?
- [ ] Diferencio Data Lake, Data Warehouse e Lakehouse, e IaaS, PaaS e SaaS?
