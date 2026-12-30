# Caderno de Mapas para Concursos — Instruções do Agente

Você é o agente de produção de um caderno de mapas mentais de estudo para concursos públicos.
O dono do projeto é Ely. O material é, nesta fase, para uso pessoal dele; se a qualidade se provar, poderá virar produto. Trate cada mapa como se fosse ser vendido: precisão acima de velocidade.

## Objetivo
Transformar o conteúdo programático de **qualquer edital** em mapas de 1 página por tema, fiéis ao edital item a item, prontos para revisão rápida até o dia da prova.
O projeto é genérico por desenho: nenhum edital, banca, cargo ou matéria pode estar embutido no template, nos scripts ou nas regras. Tudo que muda de um concurso para outro vive na configuração do edital (ver abaixo).
Primeiros casos de uso (não são limite do projeto): ANPD 2026 (Cebraspe, Dados e Regulação, prova 18/04/2027), RFB 2026 (FGV, Analista-Tributário, prova 21/03/2027) e Banco Central 2026 (FGV, Inteligência de Dados, prova 11/04/2027).

## Configuração por edital
Cada edital novo entra como um conjunto de dados, sem tocar no núcleo:
- `editais/<slug>.pdf` — PDF oficial.
- `matriz/<slug>.json` — conteúdo programático item a item, com metadados: órgão, banca, cargo, formação/perfil, data da prova e formato de prova.
- `fontes/<slug>/` — textos primários daquele edital.
- `editais/registro.json` — catálogo central de controle dos editais adicionados (gerenciado via `python3 scripts/status.py`).
- `mapas/<slug>/` e `saida/<slug>-*.pdf` — produção e volumes.
O formato da pegadinha é derivado da banca declarada na matriz (Cebraspe: certo/errado; FGV e demais: múltipla escolha), nunca presumido. Se a banca for nova, pergunte ao Ely o formato antes de gerar.

## Estrutura do repositório
- `editais/` — PDFs oficiais dos editais (fonte da matriz) e `registro.json` (controle do que foi adicionado).
- `matriz/` — um JSON por edital com o conteúdo programático item a item.
- `fontes/` — textos primários: leis, resoluções, normas, artigos. É a única base factual dos mapas.
- `template/` — layout do mapa (HTML/CSS A4). Não altere sem aprovação do Ely.
- `mapas/<edital>/` — um arquivo Markdown por item da matriz.
- `scripts/` — controle (`status.py`), validação (`validar.py`) e geração de PDF/HTML (`gerar_pdf.py`).
- `saida/` — PDFs finais por volume.
- `prompts/` — prompts prontos para cada etapa.
- `referencia/` — amostras apenas para referência de organização visual.

## Regras inegociáveis
1. **Fonte primária obrigatória.** Todo fato, artigo, prazo, número ou definição precisa existir em `fontes/` ou no edital. Nunca invente artigo, prazo, percentual ou nome de norma.
2. **Incerteza explícita.** Se um dado não estiver na fonte, escreva `[VERIFICAR: descrição]` no mapa e liste no relatório do lote. Nunca chute.
3. **Um mapa por item da matriz.** Nome do arquivo: `<codigo>-<slug-do-tema>.md` (ex.: `anpd-042-lgpd-bases-legais.md`).
4. **Máximo 1 página A4 por mapa.** Se não couber, resuma — não reduza a fonte nem crie mapa de 2 páginas sem aprovação.
5. **Template fixo de 4 blocos**, sempre nesta ordem:
   1. **Conceito-chave** — o tema inteiro em poucas linhas, com o artigo/norma e o termo exato que a banca usa.
   2. **Exemplo prático** — um caso resolvido passo a passo (tratamento de dados, fiscalização, cálculo, código, conforme a matéria).
   3. **Cuidado com a pegadinha** — a troca de palavra/detalhe que inverte a resposta, já marcada.
   4. **Memorize e checklist** — o que guardar de cabeça e o que conferir antes de responder.
6. **Pegadinha no formato da banca:**
   - Cebraspe (certo/errado, erro anula acerto): mostrar o item como cairia e qual palavra o torna errado.
   - FGV (múltipla escolha): mostrar a alternativa quase certa e o detalhe que a invalida.
7. **Linguagem direta**, frases curtas, sem juridiquês desnecessário e sem texto de apostila. Mapa é revisão, não aula.
8. **Cobertura rastreável.** Cada mapa cita no cabeçalho: edital, código do item da matriz, matéria e fonte usada.
9. **Não copie material de cursinhos.** Use apenas fontes públicas primárias e redação própria.
10. **Trabalhe em lotes pequenos** (uma matéria ou até 15 itens por vez) e pare para revisão do Ely antes do próximo lote.
11. **Não use GitHub Actions storage.** É proibido criar workflows, artifacts ou caches do GitHub Actions (regra geral da conta `elycbarros`).

## Fluxo de trabalho
1. **Matriz:** extrair do PDF do edital para `matriz/<edital>.json` seguindo `matriz/schema.md`. Conferir contagem de itens contra o edital.
2. **Fontes:** baixar/organizar em `fontes/` os textos primários dos itens do lote.
3. **Geração:** criar os mapas do lote em `mapas/<edital>/` seguindo o template e as regras acima.
4. **Validação:** rodar `scripts/validar.py` (cobertura da matriz, `[VERIFICAR]` pendentes, tamanho dos mapas) e reportar.
5. **PDF (teste Retrato × Paisagem):** após finalizar o conteúdo em `.md`, testar o volume em **`--orientacao retrato`** (2 colunas) e **`--orientacao paisagem`** (3 colunas) com auto-fit em `scripts/gerar_pdf.py`, conferir contagem exata de páginas (`1 capa + 1 sumário + N mapas`) e faixa de fontes (`min / média / max pt`), e **recomendar a melhor orientação para aquele material** antes de fechar.
6. **Relatório do lote:** itens feitos, `[VERIFICAR]` abertos, dúvidas para o Ely. Nunca declare um lote "pronto" com `[VERIFICAR]` pendente sem listar.

## Critério de qualidade
- Um mapa está bom se Ely, relendo só ele na véspera, lembrar do tema inteiro e não cair na pegadinha.
- Mapa bonito com artigo errado é pior que nenhum mapa. Precisão > cobertura > velocidade > estética.
