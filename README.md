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
│   └── GUIA_USUARIO.md · LEIAME.md   guia de uso e notas do painel
├── .streamlit/config.toml       tema do painel
├── tests/                       pytest
├── notebooks/01_eda.ipynb       análise exploratória da tabela de ML
├── docs/                        plano, documentação das etapas, data card
├── docker/mlflow/Dockerfile     imagem do servidor MLflow
├── Dockerfile · .dockerignore   imagem do pipeline e do painel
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
| Código | `src/`, `painel/`, `tests/`, `coleta/`, `sql/`, `config/`, `docker/`, `notebooks/`, `Dockerfile`, `docker-compose.yml`, `Makefile`, `pyproject.toml` | [MIT](https://opensource.org/license/mit) |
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
