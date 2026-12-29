---
caderno: Caderno de Mapas • RFB 2026 (AFRFB)
edital: rfb-2026-afrfb
mapa: "028"
codigo: RFB-AF-BAS-028
materia: Fluência em Dados
item_edital: "16 (Segurança em dados), 17 (Criptografia), 18 (Engenharia social) e 19 (Segurança em IA)"
tema: Segurança da Informação, Criptografia, Engenharia Social e IA
subtitulo: Pilares CIDA, controle de acesso, HTTPS/VPN, phishing/smishing e riscos de vazamento em prompts (LGPD)
banca: multipla_escolha
fonte: LGPD (L13709.pdf), arts. 6º e 46; Portaria RFB nº 647/2026, art. 16; Edital nº 1/2026 – RFB
---

# Segurança da Informação, Criptografia, Engenharia Social e IA

## Conceito-chave
A **segurança da informação** protege os ativos de dados por meio de quatro pilares (**CIDA**): **Confidencialidade**, **Integridade**, **Disponibilidade** e **Autenticidade**. Em projetos de dados e IA, exige **controle de acesso** (menor privilégio), **criptografia** (em repouso e em trânsito), prevenção contra **engenharia social** e proteção de dados sensíveis em **prompts** (**LGPD, art. 46**; **Portaria RFB nº 647/2026, art. 16**).

## Esquema
- Raiz: **Segurança da Informação em Dados & IA**
- Ramo 1: **Pilares (CIDA)** | **Confidencialidade** (sigilo) · **Integridade** (não alterado) · **Disponibilidade** (acessível) · **Autenticidade** (origem legítima)
- Ramo 2: **Proteção Técnica** | Em **trânsito** (HTTPS/TLS, VPN) · Em **repouso** (disco/BD criptografado) · Controle de acesso (**menor privilégio**)
- Ramo 3: **Ameaças Humanas & IA** | **Phishing** (e-mail) · **Smishing** (SMS) · Vazamento em **prompts** · Bases de treino/teste/validação

## Ideia central
Na prova FGV, as pegadinhas clássicas são: (1) trocar os pilares (**integridade** ≠ **confidencialidade** ≠ **disponibilidade**); (2) confundir **phishing** (e-mail/web) com **smishing** (SMS) e **vishing** (voz/ligação); e (3) achar que **anonimização** ou **criptografia** em trânsito dispensa cuidados com dados **em repouso** ou com **prompts** de IA.

## Pilares CIDA, classificação e controle de acesso
- **Confidencialidade:** garante que a informação só seja acessada por pessoas/sistemas **autorizados**.
- **Integridade:** garante que a informação **não foi alterada indevidamente** (exata e completa).
- **Disponibilidade:** garante que a informação esteja **acessível quando necessária** aos usuários autorizados.
- **Autenticidade:** garante a **identidade/origem** legítima de quem gerou ou enviou a informação (ex.: assinatura digital).
- **Controle de acesso (princípio do menor privilégio):** conceder apenas as permissões **estritamente necessárias** para a função (compartilhamento seguro de dashboards/pastas — nunca link aberto ao público com dados restritos!).
- **Privacidade (LGPD, arts. 6º e 46):** segurança técnica e administrativa apta a proteger dados pessoais contra acessos não autorizados e situações acidentais/ilícitas (vazamento, perda, alteração).

> **Síntese:** **hash** verifica **integridade**; **criptografia** protege **confidencialidade**; **backup/redundância** garante **disponibilidade**.

## Criptografia, engenharia social e segurança em IA
- **Em trânsito:** protege o dado enquanto trafega pela rede — **HTTPS** (HTTP sobre TLS) e **VPN** (túnel criptografado).
- **Em repouso:** protege o dado armazenado em disco, banco de dados ou backup (ex.: AES, criptografia de volume).
- **Engenharia social:** manipulação psicológica para obter credenciais/dados ou induzir ações inseguras:
  - **Phishing:** golpes por e-mail/páginas falsas imitando órgãos ou bancos.
  - **Smishing:** golpes via **SMS/mensagens de texto**.
  - **Vishing:** golpes por **ligação telefônica/voz**.
- **Segurança em IA e automação:**
  - **Prompts:** **nunca** inserir dados pessoais, sigilosos ou credenciais em ferramentas de IA públicas/não autorizadas (risco de vazamento e retenção para retreinamento — Portaria RFB nº 647/2026, art. 16).
  - **Bases de treino, teste e validação:** higienizar/anonimizar dados sensíveis, evitar *data leakage* (vazamento do teste para o treino) e monitorar acessos.

> **Síntese:** **HTTPS** protege o dado no **caminho** (em trânsito), mas **não** garante que o site seja honesto nem protege o arquivo depois de salvo no disco.

## Exemplo prático
Um servidor recebe um SMS urgente supostamente da área de TI pedindo para clicar em um link e confirmar sua senha institucional para "evitar bloqueio da VPN".
- **Alternativa (múltipla escolha — FGV):** "O golpe descrito caracteriza **ransomware**, pois visa criptografar os arquivos do computador da vítima mediante pedido de resgate."
- **GABARITO: INCORRETA.** Trata-se de **smishing** (engenharia social via **SMS** para roubar credenciais). **Ransomware** é um malware que sequestra/criptografa dados exigindo resgate.

## Cuidado com a pegadinha
- [ERRO] A **criptografia em trânsito** (HTTPS) protege automaticamente os dados salvos em uma planilha no disco local.
- [CERTO] HTTPS protege apenas **em trânsito**; no disco local exige-se criptografia **em repouso**.
- [ERRO] O pilar da **disponibilidade** refere-se a impedir que terceiros não autorizados leiam um arquivo sigiloso.
- [CERTO] Impedir leitura não autorizada é **confidencialidade**; **disponibilidade** é manter o dado acessível quando necessário.
- [ERRO] É seguro colar CPF e declaração de IR em chatbots públicos desde que se peça à IA "não salvar os dados".
- [CERTO] É **expressamente vedado** inserir dados pessoais ou sigilosos em IA não autorizada (Portaria RFB nº 647/2026, art. 16).

## Não confunda
- **Confidencialidade × Integridade × Disponibilidade:** sigilo × não alteração × acesso garantido.
- **Em trânsito × Em repouso:** HTTPS/TLS e VPN (rede) × disco/BD/backup criptografado (armazenamento).
- **Phishing × Smishing × Vishing:** e-mail/web × SMS/mensagem × voz/telefone.
- **Menor privilégio:** cada usuário recebe só o mínimo necessário (nunca permissão total por padrão).

## Memorize
| Gatilho da questão | Conceito / Pilar |
|---|---|
| Dado não alterado indevidamente | **Integridade** |
| Só pessoas autorizadas leem | **Confidencialidade** |
| Acessível quando necessário | **Disponibilidade** |
| Golpe por **SMS** | **Smishing** |
| Proteção na rede (trânsito) | **HTTPS (TLS)** / **VPN** |
| Dados sigilosos em prompt de IA | **Vedado** (Portaria 647, art. 16) |

## Checklist de revisão
- [ ] Sei os 4 pilares (**CIDA**) e um mecanismo para cada um?
- [ ] Diferencio criptografia **em trânsito** (HTTPS/VPN) de **em repouso** (disco/BD)?
- [ ] Não confundo **phishing**, **smishing** e **vishing**?
- [ ] Lembro dos riscos de inserir dados sensíveis em prompts de IA e do art. 16 da Portaria 647/2026?
