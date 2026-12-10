<p align="center">
  <strong>Transformando o registro de equidade do PEC e-SUS APS em informação, inteligência e ação.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-141414?style=for-the-badge&logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/PostgreSQL-141414?style=for-the-badge&logo=postgresql&logoColor=white">
  <img src="https://img.shields.io/badge/Streamlit-141414?style=for-the-badge&logo=streamlit&logoColor=white">
  <img src="https://img.shields.io/badge/scikit--learn-141414?style=for-the-badge&logo=scikitlearn&logoColor=white">
  <img src="https://img.shields.io/badge/MLflow-141414?style=for-the-badge&logo=mlflow&logoColor=white">
  <img src="https://img.shields.io/badge/Docker-141414?style=for-the-badge&logo=docker&logoColor=white">
  <img src="https://img.shields.io/badge/Microsoft%20Azure-141414?style=for-the-badge&logo=microsoftazure&logoColor=white">
</p>

<p align="center">
  <b>Machine Learning I e Projeto 3 – Dados · CESAR School · 2026.2 · Equipe 2 – Nexus Data</b><br>
  Parceiro: Secretaria de Saúde do Recife (SESAU) – Secretaria Executiva de Atenção Básica<br>
  <a href="https://sites.google.com/cesar.school/equipe-2/in%C3%ADcio">Site do projeto (Google Sites)</a> · <a href="https://github.com/RedAkasha/nexus-data-aps-recife">Repositório</a> · <a href="https://drive.google.com/drive/folders/1pu6IyVOB9r4-AJSTOBTvU0OlDs8Ky7VF?usp=sharing">Google Drive</a>
</p>

<img width="1611" height="967" alt="Captura de tela 2026-11-29 231750" src="https://github.com/user-attachments/assets/563aa395-9f4e-46ec-8392-84248d99270e" />

<p align="center">
  <br><sub>Painel Streamlit – Visão Geral, sobre a base sintética de demonstração.</sub>
</p>

---

## Computação em Nuvem (SR2): Nexus Data na Microsoft Azure

> Seção da entrega SR2 de Computação em Nuvem. Ela resume o projeto, os serviços configurados na Azure e o relato da equipe sobre o uso da nuvem. O passo a passo para reproduzir o ambiente está na [seção 15](#15-implantação-na-azure).

### Visão Geral do Projeto

**Problema.** A Secretaria de Saúde do Recife (SESAU) depende de quatro marcadores de equidade do cadastro individual do PEC e-SUS APS: raça/cor, orientação sexual, identidade de gênero e deficiência. Hoje, porém, calcula os indicadores de preenchimento à mão, em planilhas, e só descobre depois do fato quais equipes estão deixando de registrar.

**Objetivo.** Automatizar o monitoramento desses indicadores por equipe, unidade e Distrito Sanitário, e antecipar quais equipes vão terminar o próximo quadrimestre com baixo preenchimento, para que a gestão apoie essas equipes antes da queda.

**Onde entram os dados e a IA.** Dados reais de pessoas não podem sair da SESAU. Por isso o projeto tem um **gerador de dados sintéticos** calibrado com fontes oficiais (Censo 2022, PNS 2019, CNES e boletim SESAU), no leiaute do PEC e-SUS APS 8.7.0. Os dados vão para um **banco PostgreSQL** com validações e uma **camada analítica** de indicadores. Sobre ela roda um **modelo de Machine Learning** (alerta de baixo preenchimento, com validação temporal e MLflow), e um **painel Streamlit** mostra os indicadores, o mapa e a Fila de Prioridade.

**Por que nuvem.** Até a SR2, tudo rodava no computador de cada integrante (Docker Compose). A nuvem dá à equipe e ao parceiro um **banco único e compartilhado**, as **saídas e os backups fora das máquinas pessoais**, os **segredos num cofre** e um **painel acessível por link**, com deploy automático a partir do GitHub. Como os dados são sintéticos (nenhuma linha corresponde a uma pessoa real), a base pode ficar numa nuvem pública sem conflito com a LGPD.

```mermaid
flowchart LR
  subgraph GH[GitHub]
    R[Repositório] --> A[GitHub Actions]
    A --> I[(GHCR<br>imagem do painel)]
  end
  PC[Computador da equipe<br>gerador + carga] -->|COPY via psycopg| PG
  PC -->|upload Parquet + pg_dump| B
  subgraph AZ[Azure · rg-nexusdata-sr2 · Brazil South]
    PG[(PostgreSQL Flexible<br>B1ms · aps_recife)]
    B[(Blob Storage<br>saidas · backups)]
    KV[Key Vault<br>senhas e DSN]
    CA[Container Apps<br>painel Streamlit]
    ID[Identidade id-github-deploy<br>Contributor no grupo]
    M[Azure Monitor<br>métricas]
  end
  I --> CA
  A -->|login OIDC| ID
  ID -->|az containerapp update| CA
  KV -.->|cópia das credenciais| CA
  PG --- M
```
*A linha tracejada indica que o Key Vault guarda as cópias das credenciais do painel, mas o app não as lê de lá: no ambiente Express, elas ficam como segredos do próprio Container App (ver o Relato de Uso).*

### Provedor e Serviços Utilizados

**Provedor:** Microsoft Azure, assinatura **Azure for Students** (US$ 100 de crédito, sem cartão). **Região:** Brazil South. A conta de estudante só permite criar recursos em algumas regiões, e a East US foi recusada para o PostgreSQL. Todos os recursos ficam no grupo de recursos **`rg-nexusdata-sr2`**, com tags de projeto, para que o custo seja acompanhado num lugar só e tudo possa ser apagado de uma vez.

| Categoria | Serviço Azure | Recurso | Configuração | Função no projeto | Situação |
|---|---|---|---|---|---|
| Governança | Resource Group + Cost Management | `rg-nexusdata-sr2` | tags do projeto; análise de custos e orçamento com alertas | Agrupar, acompanhar custo e apagar no fim | ✅ |
| Banco de dados gerenciado | Azure Database for PostgreSQL – Flexible Server | `psql-nexusdata-fon01` | PostgreSQL 16, Burstable **B1ms** (1 vCore, 2 GiB), 32 GiB, backup 7 dias, acesso público com firewall, SSL obrigatório | Esquemas `stg`, `nucleo` e `analitica` do banco `aps_recife` | ✅ |
| Armazenamento | Azure Blob Storage | `stnexusdatafon01` | StorageV2, **LRS**, camada Hot, sem acesso anônimo | Contêiner `saidas` (Parquet da camada analítica) e `backups` (`pg_dump` de 188 MB) | ✅ |
| Segredos | Azure Key Vault | `kv-nexusdata-fon01` | Standard, permissões por **RBAC** | Senhas do painel e cadeia de conexão do banco, fora do Git | ✅ |
| Monitoramento | Azure Monitor (métricas) | métricas do PostgreSQL | CPU, memória, armazenamento, créditos de CPU | Acompanhar a carga e dimensionar o servidor | ✅ |
| Processamento / hospedagem | Azure Container Apps | `ca-painel-nexus` (ambiente `cae-nexusdata`, modo Express) | **1 vCPU, 2 GiB**, **0 a 1 réplica** (escala a zero), credenciais `cred-gestor` e `cred-admin` como segredos do próprio app | Publicar o painel Streamlit | ✅ |
| Pipeline CI/CD | GitHub Actions + GitHub Container Registry | `.github/workflows/deploy-painel-azure.yml` | build de `Dockerfile.painel` → push no GHCR → `az containerapp update`; login por **OIDC** com a identidade atribuída pelo usuário `id-github-deploy` (papel Contributor no grupo), sem senha guardada | Cada push na `main` gera uma nova versão do painel | ✅ |

**Painel na nuvem:** <https://ca-painel-nexus.bravesand-83b6b918.brazilsouth.azurecontainerapps.io/>. Como o app escala a zero, o primeiro acesso depois de um tempo parado pode levar alguns segundos enquanto a réplica sobe.

**Custo estimado.** O PostgreSQL B1ms custa US$ 0,035/h em Brazil South (cerca de US$ 25/mês ligado o tempo todo), mas a oferta gratuita de 12 meses da assinatura cobre **750 h/mês de B1ms, 32 GB de armazenamento e 32 GB de backup**, ou seja, um servidor ligado o mês inteiro. O Blob (menos de 1 GB) e o Key Vault (poucas operações) custam centavos e também têm cota gratuita de 12 meses. O Container Apps escalado a zero fica dentro da concessão mensal permanente (180.000 vCPU-s e 360.000 GiB-s). Com 1 vCPU e 2 GiB, essa concessão cobre cerca de 50 horas de réplica ativa por mês. **Estimativa: de US$ 0 a US$ 2 por mês dentro das cotas.** Fora delas, cerca de US$ 26/mês com o banco ligado o tempo todo, ou poucos dólares se o banco for parado fora do uso. Preços da Azure Retail Prices API consultados em 07/12/2026.

**Por que não Databricks.** Avaliamos o Azure Databricks para o processamento e o descartamos. Ele cobra por hora de cluster ligado (máquinas virtuais mais DBUs), e mesmo um cluster pequeno consumiria o crédito de estudante em poucos dias de uso. Além disso, o volume do projeto (cerca de 1 GB a 10% do Recife, ~3 milhões de linhas no núcleo) cabe com folga num PostgreSQL gerenciado e no pandas, sem a escala distribuída do Spark. A transformação já existe em SQL (`07_analitica.sql`) e em Python (`analitica.py`). Databricks faria sentido com a base real do município inteiro e cargas recorrentes de grande volume.

### Relato de Uso na Prática

**Como foi.** Começamos pela governança: um único grupo de recursos com tags, para acompanhar o custo e apagar tudo de uma vez no fim. Em seguida criamos o PostgreSQL Flexible B1ms e carregamos a base completa (cenário `base`, Recife a 10%) a partir de uma máquina Linux. Usamos o próprio pacote do projeto (`python -m aps_sintetico`), apontando a variável `APS_DSN` para o servidor na nuvem. Depois criamos o Blob Storage, para as saídas e os backups, e o Key Vault, para os segredos. Também preparamos a imagem própria do painel e o workflow do GitHub Actions para publicá-la. Por fim, publicamos o painel no Container Apps e ligamos o deploy automático por OIDC: a execução #3 do workflow `deploy-painel-azure` terminou verde, com a imagem publicada no GHCR e o app atualizado na Azure.

**O que funcionou bem.**
- O código do projeto já lia a conexão de uma variável de ambiente, então **a mesma carga que rodava no Docker local rodou contra a nuvem sem mudar código**.
- A carga do núcleo e da staging terminou, e a validação ficou limpa: **55 de 55 verificações de calibração** dentro da tolerância e `analitica.vw_validacao_carga` **vazia** (nenhuma violação de integridade).
- As **métricas do Azure Monitor** mostraram o comportamento do servidor durante a carga sem configurar nada: picos de CPU perto de 88%, memória perto de 65% e 30% do armazenamento usado.
- O `pg_dump` no Blob (188 MB) permite **apagar o servidor e recriá-lo** quando precisarmos, o que protege o crédito.

**Desafios na integração.**
- **Regiões restritas na conta de estudante.** A East US, mais barata, foi recusada para o PostgreSQL pela política da assinatura, e tudo foi para Brazil South. Aprendemos a conferir a política *Allowed resource deployment regions* antes de criar recursos.
- **Saídas fora do Git.** O clone novo não tinha `saida/base`, porque a pasta não é versionada. Foi preciso rodar `gerar` antes da carga, já que a mesma semente reproduz a base.
- **Senha no DSN.** Uma senha com `#` quebrou a URL de conexão. A solução foi codificar o caractere (`%23`), e a lição foi usar senhas fortes só com letras e números em cadeias de conexão.
- **Camada analítica lenta no B1ms.** O `07_analitica.sql` passou de **2 horas** no servidor B1ms. O gargalo era a tabela temporária `tmp_vig` (cerca de 5,7 milhões de linhas, lida várias vezes), com espera de E/S (`DataFileRead`). Aumentar o disco de P4 para P10 não ajudou, porque o limite era memória e CPU da camada Burstable, e o disco voltou para P4 depois da carga. Recarregamos com `carregar --sem-analitica` e subimos a camada analítica a partir dos **Parquet gerados em Python** (`analitica.py`, conferido contra o SQL pelos testes), o que levou cerca de 1 minuto.
- **Imagem do painel.** O `.dockerignore` excluía a pasta `saida` inteira, inclusive a base de demonstração, e o painel lia as senhas de um arquivo local. Criamos `Dockerfile.painel` (imagem enxuta com `painel/requirements.txt`), a exceção `!saida/demo` e o `painel/entrypoint.sh`, que gera o `secrets.toml` a partir de variáveis de ambiente.
- **Ambiente Express do Container Apps.** O ambiente `cae-nexusdata` foi criado em modo Express, que não aceita referência a segredos do Key Vault nem identidade gerenciada. Por isso as credenciais do painel (`cred-gestor` e `cred-admin`) ficaram como segredos do próprio app, e o Key Vault continua guardando as cópias. A lição foi conferir o tipo de ambiente antes de desenhar a leitura de segredos.
- **Painel reiniciando sem erro no log.** Com 0,5 vCPU e 1 GiB, o contêiner reiniciava ao ler as tabelas analíticas, sem nenhuma mensagem de erro, e o link respondia 503 (*App replicas are not ready*). Era falta de memória. Subimos os recursos para 1 vCPU e 2 GiB, e o painel ficou estável, com o login funcionando.
- **Subject do OIDC em formato novo.** Criamos a identidade `id-github-deploy`, com papel Contributor no grupo `rg-nexusdata-sr2` e uma credencial federada para a branch `main` no formato clássico (`repo:<dono>/<repositório>:ref:refs/heads/main`). Na primeira execução, o login falhou com o erro `AADSTS700213`, porque o GitHub agora envia o subject com os IDs numéricos do dono e do repositório (`repo:<dono>@<id-do-dono>/<repositório>@<id-do-repositório>:ref:refs/heads/main`). A solução foi criar uma segunda credencial federada com esse subject. O repositório recebeu os secrets `AZURE_CLIENT_ID`, `AZURE_TENANT_ID` e `AZURE_SUBSCRIPTION_ID` e a variável `AZURE_DEPLOY=true`, e a execução #3 do workflow terminou verde.
- **Avisos de Node.js 20 no workflow.** As actions usadas estão na versão para Node.js 20, que o GitHub descontinuou. Isso gera avisos na execução, mas não impede o deploy.

**O que aprendemos.**
- Em nuvem, o tamanho da máquina muda a estratégia, não só o tempo. Uma consulta que leva minutos num notebook com 7 GB pode levar horas numa camada Burstable. Às vezes vale levar o resultado pronto (Parquet) em vez de recalcular no servidor.
- Custo é configuração. Região, camada, escala a zero e o hábito de **parar o banco** pesam mais que qualquer otimização de código. O orçamento com alertas é o primeiro recurso a criar.
- Segredos não vão para o repositório nem para a imagem. O ideal é guardá-los no Key Vault e lê-los por identidade, mas o tipo de ambiente pode limitar isso, como aconteceu no modo Express.
- Deploy sem senha guardada (OIDC) exige que o subject da credencial federada seja exatamente o que o GitHub envia. Quando o login falha, a mensagem de erro da Azure mostra o subject recebido, e é dele que se cria a credencial.
- Dados sintéticos destravaram o uso de nuvem pública. Com dados reais do PEC, seriam necessários rede privada, região no Brasil e acordo com a SESAU.

**Próximos passos.** (1) Atualizar as actions do workflow para as versões que rodam em Node.js 24 e eliminar os avisos de descontinuação. (2) Automatizar a parada noturna do banco (Azure Functions ou tarefa de automação). (3) Se o painel continuar no ar depois da SR2, recriar o ambiente do Container Apps com perfis de carga de trabalho, para ler as credenciais direto do Key Vault por identidade gerenciada. (4) Depois da avaliação, guardar o `pg_dump` e apagar o grupo de recursos.

---

## 📌 Sobre o projeto

O **Nexus Data** reúne um gerador de dados **sintéticos** da Atenção Primária à Saúde (APS) do Recife, no leiaute do PEC e-SUS APS 8.7.0, um banco PostgreSQL, uma camada analítica, um **painel gerencial** e um modelo de **Machine Learning** que antecipa quais equipes vão terminar o próximo quadrimestre com baixo preenchimento dos campos de equidade.

> **Dados sintéticos.** Nenhuma linha corresponde a uma pessoa real. Nomes, CPF, CNS e endereços são fictícios (CPF e CNS têm dígito verificador válido). A base **não** é um retrato da população do Recife e não pode ser apresentada como tal (RN28).

## 🎯 O problema

As políticas de equidade em saúde do Recife dependem de quatro marcadores registrados no **cadastro individual** do PEC e-SUS APS:

- Raça/cor
- Orientação sexual
- Identidade de gênero
- Deficiência

Os registros existem, mas transformá-los em informação confiável e acionável ainda é um processo manual. Hoje, a Secretaria de Saúde precisa lidar com:

- extrações e consolidações recorrentes, feitas à mão;
- falta de padronização e de regras claras (consentimento, idade mínima, semântica do "Não");
- cálculo dos indicadores por Equipe de Saúde da Família, unidade e Distrito Sanitário;
- pouca visibilidade do histórico e do efeito de oficinas e ações formativas;
- dificuldade de saber **quais equipes precisam de apoio antes** de o preenchimento cair.

Como dados reais de pessoas são sensíveis e não podem ser versionados, o problema também tem uma segunda face: **como desenvolver e testar o pipeline de monitoramento sem dado pessoal**, e como avaliar os métodos contra uma verdade conhecida. É isso que o gerador sintético resolve.

## 🎯 Objetivos

1. Gerar uma base sintética realista e reprodutível (mesma semente, mesmo SHA-256), calibrada com fontes oficiais (Censo 2022, PNS 2019, CNES, boletim SESAU).
2. Automatizar a carga, a validação e a camada analítica que alimentam o monitoramento por equipe.
3. Oferecer um painel gerencial com indicadores, tendências, mapa por bairro/Distrito Sanitário e ranking de equipes.
4. Antecipar equipes com risco de baixo preenchimento com um modelo auditável, sem vazamento de dados, e entregar uma **Fila de Prioridade**.

## 💡 A solução

| Camada | O que entrega |
|---|---|
| ⚙️ **Engenharia de dados** | Gerador estatístico (DAG), carga em PostgreSQL direta ou via *staging* LEDI, validações VC01–VC15 e camada analítica em SQL e Parquet |
| 📊 **Indicadores** | Proporção de "Sim", "Não" e "não informado" por equipe, unidade e DS; planilha de monitoramento da SESAU (colunas H a U); qualidade do registro × gabarito |
| 🧠 **Machine Learning** | Alerta de baixo preenchimento no próximo quadrimestre, com persistência como piso, KNN, árvore, floresta, AdaBoost e logística, walk-forward, Grid/Random Search, auditoria anti-vazamento e MLflow |
| 🎯 **Priorização** | Fila de Prioridade ordenada pelo risco estimado, com download em CSV |
| 📈 **Painel** | Streamlit com Visão Geral, Ad. Preenchimento, Prevenção IA, Preenchimento Virtual, Banco de Dados, e SQL e Inferência |

### Fila de Prioridade (aba "Prevenção IA")

O painel lista as equipes por risco estimado de ficar abaixo de 15% de "Sim" no próximo quadrimestre, com o "Sim" atual, o escore de risco e o alerta. O escore serve para ordenar e não é uma probabilidade. A classificação é **apoio à decisão**, sempre a ser lida junto das regras e do contexto definidos pela gestão. O modelo não infere atributos sensíveis de nenhuma pessoa: ele trabalha só com indicadores agregados por equipe.

## 🏗️ Fluxo da solução

<img width="700" height="400" alt="image" src="https://github.com/user-attachments/assets/43c38f1b-5508-46e5-9584-df7e8e5c2225" />

---

## 👥 Equipe

### Nexus Data Team

<table>
<tr>

<td align="center">
  <img width="120" height="120" alt="Filipe Nava" src="https://github.com/user-attachments/assets/91405b85-3789-42c4-9beb-ac0ce52c7e16" /><br>
  <b>Filipe Nava</b><br>
  <sub>Developer</sub><br>
  <sub><a href="mailto:fon2@cesar.school">fon2@cesar.school</a></sub><br>
  <sub><a href="https://github.com/RedAkasha">@RedAkasha</a></sub>
</td>

<td align="center">
  <img width="120" height="120" alt="Hallana Santana" src="https://github.com/user-attachments/assets/6234947c-f093-430a-96f8-0a5256881c38" /><br>
  <b>Hallana Santana</b><br>
  <sub>Product Owner</sub><br>
  <sub><a href="mailto:hso3@cesar.school">hso3@cesar.school</a></sub>
</td>

<td align="center">
  <img width="120" height="120" alt="Kiara Souza" src="https://github.com/user-attachments/assets/acff5161-3bdd-4314-9189-d974d07ceefa" /><br>
  <b>Kiara Souza</b><br>
  <sub>Developer</sub><br>
  <sub><a href="mailto:kfds@cesar.school">kfds@cesar.school</a></sub>
</td>

<td align="center">
  <img width="120" height="120" alt="Leandro Tavarez" src="https://github.com/user-attachments/assets/a85468b6-0c87-46ae-ba8d-858dbc074ad2" /><br>
  <b>Leandro Tavarez</b><br>
  <sub>Scrum Master</sub><br>
  <sub><a href="mailto:lsgt@cesar.school">lsgt@cesar.school</a></sub><br>
  <sub><a href="https://github.com/Tavarezzzz">@Tavarezzzz</a></sub>
</td>

<td align="center">
  <img width="120" height="120" alt="Patricia Cedraz" src="https://github.com/user-attachments/assets/7d7925de-95cd-489c-970a-030ab75c07b1" /><br>
  <b>Patricia Cedraz</b><br>
  <sub>Developer</sub><br>
  <sub><a href="mailto:pvccso@cesar.school">pvccso@cesar.school</a></sub>
</td>

<td align="center">
  <img width="120" height="120" alt="Paulo Bueno" src="https://github.com/user-attachments/assets/910b8f17-e6c8-4641-ab2b-1af3abd254c7" /><br>
  <b>Paulo Bueno</b><br>
  <sub>Developer</sub><br>
  <sub><a href="mailto:pfdb@cesar.school">pfdb@cesar.school</a></sub>
</td>

</tr>
</table>

### 🎓 Contexto acadêmico

**CESAR School — Machine Learning I e Projeto 3 – Dados (2026.2).** Tema: *Equidade em Dados — Inteligência Analítica sobre o PEC/e-SUS APS para as Políticas de Equidade em Saúde do Recife.* Parceiro: Secretaria Executiva de Atenção Básica, Secretaria de Saúde do Recife (SESAU). Professores: Diego Bezerra (Machine Learning I) e Lucas Farias (Projeto 3). Áreas: Engenharia de Dados · Machine Learning · Analytics · Saúde Pública.

---

### 📦 Entregas

| Entrega | Onde está |
|---|---|
| Site do projeto | <https://sites.google.com/cesar.school/equipe-2/in%C3%ADcio> |
| Análise exploratória (EDA) | [`notebooks/01_eda.ipynb`](notebooks/01_eda.ipynb) |
| Modelos, validação e justificativa da escolha | [`docs/resultados/ml_base_10pct.md`](docs/resultados/ml_base_10pct.md) e seção 9 |
| Inferência estatística | [`docs/resultados/inferencia_base_10pct.md`](docs/resultados/inferencia_base_10pct.md) |
| Painel interativo | `painel/` ([Guia de uso](painel/GUIA_USUARIO.md)) |
| Contêineres (banco, MLflow, pipeline e painel) | [`docker-compose.yml`](docker-compose.yml) e seção 4 |
| Implantação em nuvem (Azure, SR2) | Seção [Computação em Nuvem](#computação-em-nuvem-sr2-nexus-data-na-microsoft-azure) e seção 15 |
| Relatório técnico de Machine Learning I (template SBC) | Documento entregue à disciplina |

## Sumário

1. [O que o gerador faz](#1-o-que-o-gerador-faz)
2. [Estrutura do repositório](#2-estrutura-do-repositório)
3. [Instalação](#3-instalação)
4. [Execução rápida](#4-execução-rápida)
5. [Comandos](#5-comandos)
6. [Cenários e parâmetros](#6-cenários-e-parâmetros)
7. [Saídas](#7-saídas)
8. [Banco de dados](#8-banco-de-dados)
9. [Painel, inferência e aprendizado de máquina](#9-painel-inferência-e-aprendizado-de-máquina)
10. [Testes e reprodutibilidade](#10-testes-e-reprodutibilidade)
11. [Etapas do plano × código](#11-etapas-do-plano--código)
12. [Limitações e pendências](#12-limitações-e-pendências)
13. [Repositório no GitHub](#13-repositório-no-github)
14. [Licença e citação](#14-licença-e-citação)
15. [Implantação na Azure](#15-implantação-na-azure)

## 1. O que o gerador faz

O gerador é um **modelo estatístico gerativo**, montado como um grafo acíclico dirigido (DAG). Cada variável é sorteada a partir das que a antecedem, e a ordem segue o Plano Metodológico (`docs/Plano_Metodologico_Etapa6_Gerador.pdf`):

| Passo | Método | Fonte principal |
|---|---|---|
| População por bairro × sexo × idade × raça/cor | *Iterative proportional fitting* (IPF) com restrição agrupada bairro → DS, seguido de integerização TRS | Censo 2022 (SIDRA 9606, 9922/9923); boletim SESAU 01/2025 (raça por DS) |
| Domicílios | Pessoa de referência por amostragem ponderada; homofilia racial nos demais moradores | Censo 2022 (domicílios por bairro) |
| Renda, instrução, trabalho | Cópula gaussiana (latente domiciliar) | Censo 2022 (SIDRA 10296, 10061) |
| Deficiência e tipos | Logística aditiva calibrada por *raking*; cópula gaussiana entre os tipos; TEA | Censo 2022 (SIDRA 10125, 10132, 10145) |
| Orientação sexual e identidade de gênero (verdade) | Bernoulli com gradiente etário | PNS 2019; Spizzirri et al. (2021) |
| Rede e território | Equipes e unidades reais do CNES; microáreas pela PNAB; profissionais fictícios | CNES (Etapa 5) |
| Cobertura | Seleção logística por domicílio, com intercepto da equipe calibrado à meta | Premissa SESAU (80%), teto por DS |
| **Registro** (o objeto do estudo) | Logística mista em duas etapas: a pergunta é feita (R) e a pessoa aceita (A). Efeitos de equipe correlacionados e efeito da pessoa; interceptos por USF calibrados por quadratura de Gauss–Hermite | Planilha SESAU (linha 3, faixa entre USF) |
| Dinâmica 2023-01 → data de corte | Óbitos por idade × raça; nascimentos por DS × raça da mãe; mudanças; renovação das fichas; tendência + AR(1) por equipe; oficinas escalonadas | Boletim SESAU 01/2025 |
| Atendimentos (FAI) | Poisson–Gama (binomial negativa) por idade × sexo; pré-natal pela distribuição de consultas por raça | Premissas; boletim SESAU (Tabela 1) |
| Defeitos (Etapa 7) | 13 tipos com gabarito em `controle_defeito` | Modelo lógico, seção 4.3 |

A **verdade** fica em `verdade/`: os atributos latentes de cada pessoa e a probabilidade de "Sim" por versão e por equipe × mês. Com ela, os métodos podem ser avaliados como num estudo de simulação (ADEMP). O banco não recebe nenhuma informação da verdade.

## 2. Estrutura do repositório

```
├── config/
│   ├── cenario_base.yaml        parâmetros do cenário base, com a classe de evidência de cada um
│   └── cenarios/*.yaml          cenários de sensibilidade (só as chaves que mudam)
├── dados/
│   ├── parametros/              CSV oficiais (Censo, PNS, literatura, premissas)
│   ├── parametros_complementares/boletim_sesau_2025.csv
│   ├── estrutura/               DS, bairros, unidades e equipes reais (CNES)
│   ├── raw/                     extrações brutas (SIDRA, CNES, CID-10) e manifesto
│   └── dominios.json            domínios do LEDI 8.7.0
├── coleta/                      coleta_parametros.py e gen_carga.py
├── src/aps_sintetico/           o pacote (gerador, carga, validação, analítica, inferência, ML)
├── sql/postgresql/              01–05 (DDL, domínios, validação, estrutura, parâmetros),
│                                06 staging → núcleo, 07 camada analítica
├── sql/mysql/                   01–05 equivalentes para MySQL 8
├── painel/                      painel Streamlit (segue o wireframe do grupo)
│   ├── app.py · estilo.py · geo.py   aplicação, visual e leitura da malha de bairros
│   ├── banco.py · extra.py      páginas Banco de Dados, Preenchimento Virtual, SQL e Inferência
│   ├── assets/bairros-do-recife.geojson   malha de bairros (Prefeitura do Recife)
│   ├── entrypoint.sh            início do contêiner: gera secrets.toml a partir de variáveis
│   └── GUIA_USUARIO.md · LEIAME.md   guia de uso e notas do painel
├── .streamlit/config.toml       tema do painel
├── tests/                       pytest
├── notebooks/01_eda.ipynb       análise exploratória da tabela de ML
├── docs/                        plano, documentação das etapas, data card
├── docker/mlflow/Dockerfile     imagem do servidor MLflow
├── Dockerfile · .dockerignore   imagem do pipeline e do painel
├── Dockerfile.painel           imagem enxuta do painel para a nuvem (Azure Container Apps)
├── .github/workflows/deploy-painel-azure.yml   build → GHCR → deploy no Azure
├── docker-compose.yml           PostgreSQL 16, MinIO, MLflow, pipeline e painel
├── pyproject.toml · requirements.txt · Makefile · .env.example
```

Os módulos de `src/aps_sintetico/`:

| Módulo | Conteúdo |
|---|---|
| `config.py`, `rng.py`, `parametros.py` | Cenários em YAML; fluxos de números aleatórios independentes por componente (PCG64 + SeedSequence); leitura dos CSV oficiais |
| `gerador.py`, `modelo.py`, `identificadores.py` | Orquestração do DAG, estruturas de dados do modelo, CPF/CNS/uuid sintéticos com dígito verificador |
| `ipf.py`, `populacao.py` | IPF, TRS, pessoas, domicílios, setores sintéticos, socioeconômico |
| `atributos.py` | Deficiência, TEA, orientação sexual e identidade de gênero |
| `territorio.py`, `cobertura.py` | Rede, metas, microáreas, profissionais, adscrição, cobertura, primeiro cadastro |
| `registro.py` | Modelo de registro e calibração dos interceptos |
| `dinamica.py` | Componente temporal, oficinas, óbitos, mudanças, nascimentos, versões da FCI, verdade mensal, defeitos de comportamento |
| `atendimentos.py` | FAI: atendimentos, fichas, problemas e condições |
| `defeitos.py` | Identidades e defeitos de processo |
| `exporta.py` | Núcleo, *staging* (LEDI), verdade, referências e manifesto SHA-256 |
| `carga.py` | Carga no PostgreSQL (direta ou via *staging*); script para MySQL |
| `valida.py` | Calibração, integridade (VC), qualidade × gabarito (RQ), planilha SQL × Python |
| `analitica.py` | Camada analítica em Parquet (equivalente ao `07_analitica.sql`) |
| `inferencia.py` | Wilson, bayesiano empírico, viés MNAR, efeito das oficinas |
| `ml.py` | Classificação com partição temporal, *walk-forward*, Grid/Random Search, MLflow |
| `ml_distrito.py` | Regressão por distrito, *walk-forward* e Leave-One-Out (comparação) |
| `sensibilidade.py` | Cenários, réplicas e hipercubo latino |
| `cli.py` | Linha de comando |

## 3. Instalação

Requisitos: **Python 3.10 ou superior**. O PostgreSQL 16 é opcional e só é necessário para etapas em SQL. O Docker também é opcional para uso local; com ele, o fluxo inteiro roda em contêineres (seção 4).

**Windows (PowerShell)**

```powershell
cd "C:\Users\<você>\...\nexus-data-aps-recife"
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -e ".[tudo]"          # ou: pip install -r requirements.txt
```

Se o PowerShell bloquear o `Activate.ps1`, rode antes `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`.

**Linux, macOS ou WSL**

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[tudo]"
```

O extra `tudo` instala banco, painel, MLflow, geração do documento Word e testes. Sem MLflow, use `pip install -e ".[banco,painel,docs,dev]"`; o treino continua e grava os resultados em arquivo.

## 4. Execução rápida

```bash
# 1) base pequena (DS I e III, 2% da população), sem banco: ~20 s
python -m aps_sintetico tudo --cenario demo --sem-banco --sem-mlflow

# 2) painel com essa base
python -m aps_sintetico painel --cenario demo
```

A base `demo` é pequena de propósito: na última conferência, 23 das 24 verificações de calibração passaram (a proporção negra no DS 3 fica fora da tolerância por causa da amostra reduzida). A aprovação de 55 de 55 vale para o cenário base (seção 10).

Fluxo completo com banco, no cenário base (Recife inteiro a 10%):

```bash
docker compose up -d postgres            # ou um PostgreSQL 16 local (ajuste a porta)
# PowerShell: $env:APS_DSN="postgresql://aps:aps@localhost:5433/aps_recife"
export APS_DSN=postgresql://aps:aps@localhost:5433/aps_recife
python -m aps_sintetico tudo
python -m aps_sintetico painel
```

O PostgreSQL do Compose fica na porta **5433** do computador (5432 dentro da rede do Docker), para não disputar com um PostgreSQL já instalado. Para usar outra, defina `POSTGRES_PORTA`.

**Tudo em Docker.** Crie antes `.streamlit/secrets.toml` (fora do Git) com as senhas do painel:

```toml
[credentials]
gestor = "<senha>"
admin = "<senha>"
```

```bash
docker compose up -d --build postgres minio minio-init mlflow app
docker compose --profile pipeline run --rm pipeline    # fluxo completo, com registro no MLflow
```

| Serviço | Endereço | Função |
|---|---|---|
| `app` | <http://127.0.0.1:8501> | Painel Streamlit |
| `mlflow` | <http://127.0.0.1:5000> | Experimentos, métricas e modelos |
| `postgres` | `127.0.0.1:5433` | Dados do projeto e metadados do MLflow |
| `minio` | <http://127.0.0.1:9001> (console; API na 9000) | Artefatos do MLflow |
| `minio-init` | – | Cria o bucket `mlflow` e termina |
| `pipeline` | – | Executa `python -m aps_sintetico tudo` e termina |

O `pipeline` recria os esquemas do banco e grava em `saida/`. Se o painel já estava aberto, limpe o cache ("Clear cache") para ver os números novos.

`tudo` executa, nesta ordem: gerar → analítica (Parquet) → carregar (PostgreSQL, com a analítica em SQL) → validar → inferência → ML.

## 5. Comandos

`python -m aps_sintetico <comando> --help` mostra todas as opções. Opções comuns: `--cenario NOME` (padrão `base`), `--saida PASTA` (padrão `saida/<cenário>`), `--escala`, `--distritos 1,3,7`, `--semente`, `--set chave.subchave=valor`.

| Comando | O que faz |
|---|---|
| `gerar` | Gera a base e exporta núcleo, *staging*, verdade e manifesto |
| `carregar [--via-staging] [--dsn …] [--mysql]` | Recria os esquemas, roda `01`–`05`, carrega e roda `07_analitica.sql`. `--via-staging` carrega as fichas no leiaute LEDI e transforma com `06_staging_para_nucleo.sql`. `--mysql` só escreve `carga_mysql.sql` |
| `validar [--sem-banco]` | `relatorios/validacao.md`: calibração, VC01–VC15, RQ × gabarito, planilha SQL × Python |
| `analitica` | `analitica/*.parquet` sem banco (Power BI e painel) |
| `inferencia` | `relatorios/inferencia.md` |
| `ml [--sem-mlflow]` | `ml/comparacao.csv`, `ml/predicoes.parquet`, `ml/resumo.json`, `ml/JUSTIFICATIVA.md` e previsões por distrito |
| `sensibilidade [--cenarios a,b] [--replicas R] [--lhs N]` | `saida/sensibilidade/sensibilidade.md` |
| `painel` | Abre o Streamlit |
| `tudo [--sem-banco]` | Fluxo completo |

Exemplos:

```bash
python -m aps_sintetico gerar --cenario mnar_menor --escala 0.05
python -m aps_sintetico gerar --set registro.pi_nao_sem_pergunta=0.5 --saida saida/teste_pi
python -m aps_sintetico sensibilidade --replicas 3 --escala 0.02 --distritos 1,3
```

## 6. Cenários e parâmetros

`config/cenario_base.yaml` traz todos os parâmetros, cada um com a classe de evidência: **[A]** fonte oficial, **[B]** literatura ou derivado com premissa, **[C]** direção de estudo de serviço, **[P]** premissa do grupo. Um cenário em `config/cenarios/` sobrescreve só as chaves que mudam:

| Cenário | Pergunta que responde |
|---|---|
| `pi_alto`, `pi_muito_alto` | E se o "Não" for registrado sem a pergunta ter sido feita? (Apêndice A, pergunta 10) |
| `mnar_menor`, `mnar_maior` | Quanto as pessoas LGBT+ aceitam menos ou mais informar: viés da não resposta informativa |
| `equipe_sigma_baixo`, `equipe_sigma_alto` | Quanto pesa a variação entre equipes da mesma USF |
| `oficina_nula`, `oficina_moderada`, `oficina_focalizada` | Efeito verdadeiro das oficinas; alocação nas piores equipes (regressão à média) |
| `idade_min_10` | Regra do "dado real" com 10 anos (pendência P1) |
| `cobertura_baixa`, `cobertura_alta` | Cobertura municipal de 75% ou 90% |
| `deficiencia_sens_baixa`, `deficiencia_sens_alta` | Sensibilidade do registro de deficiência |
| `uso_lgb_trans_menor` | Menor uso dos serviços por pessoas LGBT+ e trans (Souza, 2018) |
| `demo` | Base pequena para testar a instalação |

**Metas por USF.** Sem a planilha autorizada, as metas de cada USF vêm de uma priori Beta ancorada na linha 3. Quando a SESAU autorizar, basta apontar `registro.metas_usf_csv` para um CSV `cnes,prop_sim,prop_ni`.

**Escala e memória.** `escala` é a fração da população. Com 8 GB de RAM, `escala ≤ 0.3` roda com folga; o Recife inteiro (`escala: 1.0`, ~1,5 milhão de pessoas e ~6 milhões de versões da FCI) pede 16 GB ou mais. Tempo e memória medidos estão na seção 10.

## 7. Saídas

Ficam em `saida/<cenário>/` (fora do Git; a mesma semente reproduz tudo):

```
nucleo/*.csv            tabelas do esquema nucleo, na ordem das FKs (carga direta)
staging/*.csv           fichas no leiaute LEDI (datas em ms, uuid originadora = uuid na 1ª versão)
analitica/              ref_parametro_complementar.csv + *.parquet da camada analítica
verdade/*.parquet       atributos latentes, P(Sim) por versão, verdade por equipe × mês,
                        componentes temporais, metas por USF, nascimentos, duplicidades
relatorios/             validacao.md, calibracao.csv, qualidade_vs_gabarito.csv, inferencia.md
ml/                     comparacao.csv, importancia.csv, predicoes.parquet, resumo.json, JUSTIFICATIVA.md,
                        comparacao_distritos.csv, distritos.parquet, resumo_distritos.json
config_usada.yaml       parâmetros efetivos da execução
manifesto.json          linhas e SHA-256 de cada arquivo
```

Convenções dos CSV: UTF-8, vírgula, cabeçalho, booleano `1`/`0`, nulo `\N`, datas ISO 8601.

**Chaves substitutas determinísticas.** Cada id é o posto (*rank*) da chave natural, por exemplo `id_cidadao` ← `COALESCE(cpf, 'CNS'||cns)`. Por isso a carga direta e a rota *staging* → núcleo produzem linhas idênticas, e o gabarito vale para as duas. Isso é testado em `tests/test_banco.py`.

## 8. Banco de dados

**PostgreSQL 16 (testado).** `carregar` faz o seguinte:

1. Recria os esquemas `stg`, `nucleo` e `analitica` e roda `01`–`05`.
2. Retira as equipes dos DS que não foram gerados (VC12).
3. Carrega as referências complementares (boletim e raça × bairro do IPF).
4. Carrega o núcleo e a *staging*.
5. Roda `07_analitica.sql`.

Consultas úteis:

```sql
SELECT regra, COUNT(*) FROM analitica.vw_validacao_carga GROUP BY 1;   -- vazio = carga íntegra
SELECT * FROM analitica.vw_monitoramento_usf;                         -- colunas H a U da planilha
SELECT regra, COUNT(*) FROM analitica.vw_qualidade_registro GROUP BY 1;
SELECT * FROM analitica.fato_painel_ml WHERE ine = '0000153044' ORDER BY periodo;
```

**MySQL 8 (scripts equivalentes, não testados nesta entrega).**

```bash
mysql -u root -p < sql/mysql/01_ddl.sql      # e 02 a 05, na ordem
python -m aps_sintetico carregar --mysql      # escreve saida/base/carga_mysql.sql
mysql --local-infile=1 -u root -p < saida/base/carga_mysql.sql
```

A camada analítica para MySQL é a de Parquet (`python -m aps_sintetico analitica`). O `07_analitica.sql` usa recursos do PostgreSQL.

**Power BI.** Duas formas de conectar:

- Pelo conector PostgreSQL, apontando para as tabelas `analitica.*` e para a visão `vw_monitoramento_usf`.
- Pela pasta `saida/<cenário>/analitica/`, usando o conector Parquet.

## 9. Painel, inferência e aprendizado de máquina

**Painel** (`python -m aps_sintetico painel`). Tem seis páginas, com o visual do site do projeto:

- **Visão Geral:** cartões, mapa por Distrito Sanitário, ranking e tendência dos distritos.
- **Ad. Preenchimento:** adequação do preenchimento por campo, ranking por equipe, planilha da SESAU (colunas H a U) e qualidade do registro × gabarito.
- **Prevenção IA:** fila de equipes (com download em CSV), previsão por distrito, mapa, comparação de modelos, justificativa da escolha e importância das variáveis, com filtros por distrito e unidade.
- **Preenchimento Virtual**, **Banco de Dados** e **SQL e Inferência:** formulário de demonstração, operações no banco e consultas.

O mapa coroplético usa o GeoJSON dos bairros em `painel/assets/bairros-do-recife.geojson` (dados abertos da Prefeitura), que já vem no repositório. Se o arquivo for removido, o painel mostra barras por DS no lugar do mapa. Para abrir o painel direto numa pasta de saída: `streamlit run painel/app.py -- --saida saida/<cenário>`. Detalhes em `painel/LEIAME.md`.

O painel pede login (perfis Gestor e Analista), com as senhas em `.streamlit/secrets.toml`, e compara os indicadores por distrito em barras, além do mapa. Consulte o [Guia de uso do painel](painel/GUIA_USUARIO.md) para navegação, interpretação dos indicadores e geração do relatório Qualidade × gabarito.

**Inferência** (`inferencia`). Compara cada método com a verdade sintética:

- Intervalo de Wilson: cobertura.
- Estimativa beta-binomial empírica contra a proporção bruta: RMSE, Spearman e precisão@k das equipes com menor preenchimento.
- Viés da estimativa LGB+ entre respondentes, antes e depois da pós-estratificação por idade, com erro-padrão estratificado.
- Efeito das oficinas: diferença ingênua e diferença-em-diferenças observada, comparadas à verdade da simulação.

**ML de equipes** (`ml`). Classifica o risco de uma equipe terminar o próximo quadrimestre com menos de 15% de respostas "Sim" à pergunta sobre informar orientação sexual. **Não prevê orientação sexual individual.**

- O alvo é futuro: as variáveis usam apenas informações até o fim do quadrimestre *t*; o rótulo é o de *t+1*.
- Partição temporal (nunca aleatória) e validação *walk-forward* para escolher o modelo e o limiar.
- O pré-processamento fica no `Pipeline` do scikit-learn, ajustado apenas no treino de cada dobra; os hiperparâmetros vêm de Grid/Random Search só no treino, com dobras temporais. O quadrimestre em curso não é usado como alvo.
- Uma auditoria automática **aborta a execução** se o treino não for anterior ao teste, se uma coluna-alvo entrar nas variáveis ou se um modelo com rótulos embaralhados tiver desempenho acima do esperado.
- Compara persistência, regressão logística, árvore de decisão, KNN, floresta aleatória e AdaBoost. A escolha usa a regra de um erro-padrão no *walk-forward*, favorecendo o modelo mais explicável.
- Métricas: AP, AUC, precisão, recall, F1, precisão@10%, importância por permutação e IC95% por *bootstrap* agrupado por equipe. Na persistência, o alerta é Sim < 15%; nos modelos treinados, o limiar maximiza o F1 no *walk-forward*. Os escores ordenam risco e não são probabilidades calibradas.
- Saídas em `ml/` (`comparacao.csv`, `resumo.json`, `importancia.csv`, `predicoes.parquet`, `JUSTIFICATIVA.md`).

**ML por distrito** prevê a proporção agregada de respostas "Sim" no próximo quadrimestre. Com apenas oito distritos, compara persistência, média móvel, ridge, árvore e floresta. O Leave-One-Out é calculado apenas como comparação, porque ignora a ordem do tempo; a seleção usa o *walk-forward*, inclui as linhas de base e usa MAE em pontos percentuais.

**Resultado reproduzível da base de 10%:** a persistência foi escolhida no alerta por equipe (3.162 linhas de treino, 861 de teste; AP 0,991, precisão 0,950, recall 0,921 e F1 0,935), com empate técnico na validação com AdaBoost e floresta; a regra sinaliza 86 das 431 equipes para 2026/3. Ela não antecipa alertas novos: dos 13 do teste, não encontrou nenhum. Versões anteriores do projeto já haviam consultado esse teste. No modelo por distrito, a persistência também venceu, com MAE de 0,29 p.p. na validação e 0,22 p.p. no teste. Na inferência por equipe, cobertura Wilson de 94,7%; RMSE bruta 0,0294 e beta-binomial 0,0297; DiD observado +3,17 p.p. contra +2,91 p.p. na verdade sintética. Os detalhes estão em [ML](docs/resultados/ml_base_10pct.md) e [inferência](docs/resultados/inferencia_base_10pct.md). São resultados da simulação, não estimativas da população real do Recife.

**MLflow.** São dois experimentos: `aps_recife_alerta_baixo_preenchimento` (6 execuções por rodada, 5 modelos salvos) e `aps_recife_previsao_distrito` (5 execuções, 3 modelos salvos), com parâmetros e métricas. As regras sem treino (persistência e média móvel) não geram modelo. O contêiner `pipeline` já registra no servidor do Compose (metadados no PostgreSQL, artefatos no MinIO). Fora do Docker, defina `MLFLOW_TRACKING_URI=http://127.0.0.1:5000` para usar esse servidor. Sem a variável, as execuções ficam num SQLite local (`./mlflow.db`); como o servidor do Compose ocupa a porta 5000, abra o local em outra: `mlflow ui --backend-store-uri sqlite:///mlflow.db --port 5001`.

## 10. Testes e reprodutibilidade

```bash
python -m pytest            # os testes de banco são pulados por padrão (veja abaixo)
```

São 23 testes. Três usam PostgreSQL, **apagam os esquemas `nucleo`, `stg` e `analitica`** e só rodam com `APS_TESTE_BANCO=1` e `APS_DSN` apontando para um banco exclusivo de testes; sem isso, são pulados.

Os testes cobrem:

- Peças estatísticas: IPF, TRS, calibração por quadratura conferida por Monte Carlo, dígitos verificadores, formato do uuid do LEDI.
- Restrições do DDL reproduzidas em pandas.
- Gabarito.
- Reprodutibilidade: mesma semente, mesmo SHA-256.
- Calibração.
- Carga sem violação.
- Igualdade das rotas direta e *staging*.
- Igualdade SQL × Python da camada analítica.

A reprodutibilidade byte a byte vale para a mesma versão das bibliotecas. O Faker está fixado em `requirements.txt` porque as listas de nomes mudam entre versões. Com NumPy ou pandas de outra versão, a base continua válida, mas pode não ser idêntica.

**Medições** (cenário base, Recife inteiro a 10%, máquina de 2 vCPU e 7 GB):

| Medida | Valor |
|---|---|
| População gerada | 148.896 residentes + 680 pessoas acompanhadas por eCR/eAPP + 6.014 nascimentos na série |
| Núcleo | 127.207 cidadãos · 622.750 versões da FCI · 53.726 domicílios · 799.486 atendimentos · 1.030.742 problemas · 243.317 linhas de gabarito |
| Tempo | ~2,5 min para gerar e exportar; ~10 min para o fluxo `tudo` (com carga, analítica SQL, validação e ML) |
| Memória (pico) | 2,5 GB |
| Calibração | 55 de 55 verificações dentro da tolerância |
| Integridade | VC01–VC15 sem violação; rota *staging* idêntica à direta; analítica SQL idêntica à Python |

Os relatórios dessa execução estão em `docs/resultados/`.

## 11. Etapas do plano × código

| Etapa | Produto | Onde está |
|---|---|---|
| 1 | Dicionário de dados | `docs/etapas/01_dicionario_dados.md` |
| 2 | Modelo conceitual e regras de negócio | `docs/etapas/02_regras_de_negocio.md`, `docs/etapas/modelo_conceitual_aps_recife.brM3` |
| 3 | Modelo lógico | `docs/etapas/03_modelo_logico.md` (+ `modelo_logico_aps_recife.brM3`, `.xml`, `.png`) |
| 4 | Modelo físico | `sql/*/01_ddl.sql`, `03_validacao_carga.sql`, `docs/etapas/04_documentacao_fisica.md` |
| 5 | Parâmetros oficiais | `coleta/`, `dados/`, `sql/*/04–05`, `docs/etapas/05_parametros_oficiais.md` |
| 6 | Gerador | `src/aps_sintetico/` (população → atendimentos), `config/`, `docs/Plano_Metodologico_Etapa6_Gerador.pdf` |
| 7 | Defeitos e gabarito | `dinamica.defeitos_comportamento`, `defeitos.py`, `nucleo.controle_defeito` |
| 8 | Carga e validação | `exporta.py`, `carga.py`, `sql/postgresql/06_staging_para_nucleo.sql`, `valida.py` |
| 9 | Camada analítica e painel | `sql/postgresql/07_analitica.sql`, `analitica.py`, `painel/app.py` |
| 10 | Inferência, ML e sensibilidade | `inferencia.py`, `ml.py`, `ml_distrito.py`, `sensibilidade.py`, `config/cenarios/`, `notebooks/01_eda.ipynb` |
| 11.1 | Repositório Git com README | este repositório |

`docs/data_card.md` descreve a base gerada: finalidade, fontes, premissas, limites e uso permitido.

## 12. Limitações e pendências

- **Metas por USF.** Saem de uma priori ancorada na linha 3 da planilha. Com a planilha autorizada, os interceptos passam a reproduzir cada USF.
- **Setores censitários.** São sintéticos (pendência E6). O Censo 2022 não publica raça/cor por bairro, então a referência de raça por território (Hellinger, RQ04) é a do próprio IPF.
- **Taxas de atendimento.** As taxas por idade × sexo são premissas de ordem de grandeza e devem ser calibradas com o SISAB.
- **Pendências da SESAU** (Apêndice A). Seguem abertas a semântica do "Não" (π), a idade mínima (10 ou 11) e se a recusa conta entre os ativos. Todas viraram parâmetros e cenários.
- **Aprendizado de máquina.** Os resultados são da base sintética e parte da persistência vem do próprio gerador. Há só 13 alertas novos no teste e oito distritos, e o escore não é calibrado.
- **MySQL.** Os scripts estão escritos, mas não foram executados nesta entrega. A rota PostgreSQL foi testada de ponta a ponta, inclusive o fluxo completo em Docker (03/12/2026).

## 13. Repositório no GitHub

O código fica em <https://github.com/RedAkasha/nexus-data-aps-recife> (ramo `main`). Para obter uma cópia:

```bash
git clone https://github.com/RedAkasha/nexus-data-aps-recife.git
cd nexus-data-aps-recife
```

As mudanças entram por *pull request* a partir de um ramo próprio. As pastas `saida/` e `mlruns/`, o arquivo `mlflow.db` e os `*.parquet` (exceto os de `dados/`) ficam fora do Git, porque a semente reproduz tudo.

## 14. Licença e citação

Este repositório usa duas licenças, conforme o tipo de material. Os dados de terceiros continuam sob as condições das fontes.

| Material | Onde está | Licença |
|---|---|---|
| Código | `src/`, `painel/`, `tests/`, `coleta/`, `sql/`, `config/`, `docker/`, `notebooks/`, `Dockerfile`, `Dockerfile.painel`, `.github/`, `docker-compose.yml`, `Makefile`, `pyproject.toml` | [MIT](https://opensource.org/license/mit) |
| Documentação | `README.md`, `docs/` (incluindo os PDFs do plano e da emulação e os modelos `.brM3`, `.xml` e `.png`) | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.pt-br) |
| Dados sintéticos gerados | tudo o que o gerador grava em `saida/` (núcleo, *staging*, verdade, camada analítica e relatórios) | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.pt-br) |
| Dados de fontes públicas | `dados/parametros/`, `dados/parametros_complementares/`, `dados/estrutura/`, `dados/raw/`, `dados/dominios.json` | Condições de cada fonte (abaixo) |

### Código: licença MIT

```text
MIT License

Copyright (c) 2026 Equipe 2 – Nexus Data (Projeto 3 – Dados, CESAR School)

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

As bibliotecas usadas (NumPy, pandas, SciPy, scikit-learn, PyYAML, PyArrow, Faker, psycopg, Streamlit, Altair, MLflow) mantêm as próprias licenças, todas compatíveis com a MIT.

### Documentação e dados sintéticos: CC BY 4.0

© 2026 Equipe 2 – Nexus Data. A documentação e as bases geradas podem ser copiadas, adaptadas e redistribuídas para qualquer fim, desde que se dê crédito ao projeto e se indique se houve alteração. Texto completo: <https://creativecommons.org/licenses/by/4.0/legalcode.pt>.

Quem redistribuir uma base gerada deve manter o aviso de que os **dados são sintéticos**: nenhuma linha corresponde a pessoa real, e os números não são estatística do Recife (`docs/data_card.md`).

### Dados de fontes públicas

Os arquivos de `dados/` são cópias ou derivações de dados públicos. Eles foram incluídos para que a geração seja reprodutível e **não** estão cobertos pelas licenças acima. Quem reutilizá-los deve citar a fonte original e seguir as condições dela:

| Fonte | Arquivos |
|---|---|
| IBGE – Censo Demográfico 2022 (SIDRA) e Pesquisa Nacional de Saúde 2019 | `censo2022_*.csv`, `censo_pop_raca.csv`, `dados/raw/sidra_*` |
| Ministério da Saúde – CNES (DATASUS) | `cnes_*.csv`, `dados/estrutura/`, `dados/raw/cnes_recife_aps.tsv` |
| Ministério da Saúde – CID-10 (DATASUS) | `dados/raw/cid10/`, `dados/estrutura/dom_cid10.csv` |
| Ministério da Saúde – LEDI e-SUS APS 8.7.0 (tabelas de referência) | `dados/dominios.json` |
| Prefeitura do Recife – Portal de Dados Abertos (bairros e RPA) | `dados/raw/bairros_rpa_recife.csv` |
| Secretaria de Saúde do Recife – Boletim 01/2025 | `dados/parametros_complementares/boletim_sesau_2025.csv` |
| Literatura científica (Spizzirri et al., 2021, *Scientific Reports*, e demais citadas no plano) | `literatura_os_ig.csv` (só parâmetros numéricos extraídos) |

### Como citar

> EQUIPE 2 – NEXUS DATA. *Gerador de dados sintéticos da APS do Recife (PEC e-SUS APS)*. Versão 1.0.0. Recife: CESAR School, Machine Learning I e Projeto 3 – Dados, 2026. Disponível em: <https://github.com/RedAkasha/nexus-data-aps-recife>.

Projeto acadêmico de alunos, sem vínculo comercial nem caráter oficial da Secretaria de Saúde do Recife.

## 15. Implantação na Azure

Resumo do que foi feito na assinatura Azure for Students (seção [Computação em Nuvem](#computação-em-nuvem-sr2-nexus-data-na-microsoft-azure)). Os nomes são os usados pela equipe; troque o sufixo `fon01` se for recriar o ambiente.

**1. Grupo, banco e firewall** (Cloud Shell, Bash):

```bash
RG=rg-nexusdata-sr2; LOC=brazilsouth; PG=psql-nexusdata-fon01
az group create -n $RG -l $LOC --tags projeto=nexus-data disciplina=nuvem-sr2
az postgres flexible-server create -g $RG -n $PG -l $LOC --tier Burstable --sku-name Standard_B1ms \
  --storage-size 32 --version 16 --high-availability Disabled --backup-retention 7 \
  --admin-user nexusadmin --admin-password "<senha>" --public-access 0.0.0.0
az postgres flexible-server db create -g $RG -s $PG -d aps_recife
az postgres flexible-server firewall-rule create -g $RG -n $PG --rule-name pc-carga \
  --start-ip-address <ip-do-pc> --end-ip-address <ip-do-pc>
```

**2. Carga** (na máquina da equipe). No B1ms, a camada analítica vai pelos Parquet, não pelo `07_analitica.sql` (ver o Relato de Uso):

```bash
export APS_DSN="postgresql://nexusadmin:<senha-url-encoded>@psql-nexusdata-fon01.postgres.database.azure.com:5432/aps_recife?sslmode=require"
python -m aps_sintetico gerar --cenario base          # se saida/base não existir
python -m aps_sintetico analitica --cenario base      # Parquet da camada analítica
python -m aps_sintetico carregar --cenario base --sem-analitica
python - <<'PY'
from pathlib import Path
from aps_sintetico import carga, carga_neon
s = Path("saida/base"); conn = carga.conecta()
with conn.cursor() as cur:
    for t in carga_neon.ANALITICA:
        carga_neon._copy_parquet(cur, f"analitica.{t}", s / "analitica" / f"{t}.parquet")
    cur.execute(carga_neon._visao_rq04()); cur.execute("ANALYZE")
conn.commit(); conn.close()
PY
python -m aps_sintetico validar --cenario base
```

**3. Blob Storage e Key Vault:**

```bash
az storage account create -g $RG -n stnexusdatafon01 -l $LOC --sku Standard_LRS --kind StorageV2 \
  --allow-blob-public-access false --min-tls-version TLS1_2
az storage container create --account-name stnexusdatafon01 -n saidas --auth-mode login
az storage container create --account-name stnexusdatafon01 -n backups --auth-mode login
az keyvault create -g $RG -n kv-nexusdata-fon01 -l $LOC --enable-rbac-authorization true
```

Para usar `--auth-mode login` e gravar segredos, a conta precisa dos papéis *Storage Blob Data Contributor* e *Key Vault Secrets Officer*.

Depois da carga, o disco pode voltar ao tamanho padrão (`az postgres flexible-server update -g $RG -n $PG --performance-tier P4`). Aumentar o disco não acelera a camada analítica no B1ms.

**4. Painel e pipeline.** `Dockerfile.painel` gera a imagem do painel com a base `saida/demo`. O `painel/entrypoint.sh` escreve o `.streamlit/secrets.toml` a partir das variáveis `CRED_GESTOR` e `CRED_ADMIN`. O ambiente `cae-nexusdata` está em modo Express, que não aceita referência ao Key Vault, então essas variáveis vêm de segredos do próprio app. Com 1 GiB o contêiner reinicia ao ler as tabelas analíticas, por isso use 1 vCPU e 2 GiB:

```bash
az containerapp create -g $RG -n ca-painel-nexus --environment cae-nexusdata \
  --image ghcr.io/redakasha/nexus-data-painel:latest --ingress external --target-port 8501 \
  --cpu 1 --memory 2Gi --min-replicas 0 --max-replicas 1 \
  --secrets cred-gestor="<credencial-gestor>" cred-admin="<credencial-admin>" \
  --env-vars CRED_GESTOR=secretref:cred-gestor CRED_ADMIN=secretref:cred-admin
```

**5. Deploy por OIDC.** O workflow `.github/workflows/deploy-painel-azure.yml` publica a imagem em `ghcr.io/redakasha/nexus-data-painel` a cada push na `main`. O passo de deploy (`az containerapp update`) só roda quando a variável do repositório `AZURE_DEPLOY` é `true` e os secrets `AZURE_CLIENT_ID`, `AZURE_TENANT_ID` e `AZURE_SUBSCRIPTION_ID` estão configurados. A identidade e as credenciais federadas:

```bash
az identity create -g $RG -n id-github-deploy -l $LOC
az role assignment create --assignee-object-id "$(az identity show -g $RG -n id-github-deploy --query principalId -o tsv)" \
  --assignee-principal-type ServicePrincipal --role Contributor --scope "$(az group show -n $RG --query id -o tsv)"
# formato clássico do subject
az identity federated-credential create -g $RG --identity-name id-github-deploy -n github-main \
  --issuer https://token.actions.githubusercontent.com --audiences api://AzureADTokenExchange \
  --subject "repo:RedAkasha/nexus-data-aps-recife:ref:refs/heads/main"
# formato com IDs, que o GitHub passou a enviar (copie o subject da mensagem AADSTS700213)
az identity federated-credential create -g $RG --identity-name id-github-deploy -n github-main-ids \
  --issuer https://token.actions.githubusercontent.com --audiences api://AzureADTokenExchange \
  --subject "repo:RedAkasha@<id-do-dono>/nexus-data-aps-recife@<id-do-repositório>:ref:refs/heads/main"
```

No GitHub (*Settings > Secrets and variables > Actions*), `AZURE_CLIENT_ID` é o `clientId` da identidade (`az identity show -g $RG -n id-github-deploy --query clientId -o tsv`), e `AZURE_TENANT_ID` e `AZURE_SUBSCRIPTION_ID` vêm de `az account show`.

**6. Custo e encerramento.** Pare o banco quando não estiver em uso (`az postgres flexible-server stop -g $RG -n $PG`). Parado, ele volta a ligar sozinho depois de 7 dias. Depois da avaliação, guarde o `pg_dump` e apague tudo com `az group delete -n $RG --yes`.

