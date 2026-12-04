# Guia de uso do painel Nexus Data

Este guia explica as páginas e controles do dashboard. Os dados apresentados são **sintéticos** e não representam pessoas reais nem a população do Recife.

## Abrir o painel

No PowerShell, na pasta do projeto:

```powershell
.\.venv\Scripts\python.exe -m streamlit run painel\app.py --server.address 127.0.0.1 -- --saida saida\base
```

Abra `http://127.0.0.1:8501`. O endereço local limita o acesso ao computador onde o painel está rodando.

O primeiro acesso solicita usuário e senha. O perfil **Gestor** usa o usuário `gestor`; o perfil **Analista** usa `admin`. Neste momento, os dois perfis veem as mesmas páginas. As credenciais ficam em `.streamlit\secrets.toml`, que é ignorado pelo Git. Para configurar outro computador, copie o exemplo e substitua os valores:

```powershell
Copy-Item .streamlit\secrets.toml.example .streamlit\secrets.toml
```

As senhas de demonstração são fracas. Troque-as por senhas únicas antes de disponibilizar o painel para outras pessoas; uma tela de login simples não substitui autenticação adequada para um sistema publicado.

## Navegação e controles comuns

- **Navegação superior:** escolha uma página nas guias da barra preta no topo.
- **Seletores e filtros:** clique no campo para escolher outra opção. Os filtros de Distrito Sanitário e Unidade afetam as páginas que os exibem.
- **Abas:** cada aba organiza uma visão diferente dentro da mesma página.
- **Gráficos:** passe o cursor sobre barras, linhas ou áreas do mapa para ver valores detalhados. Clique na legenda quando ela estiver disponível para destacar séries.
- **Tabelas:** use a tabela para conferir os valores exatos. Botões de download exportam os dados indicados para CSV.
- **Expansores:** clique no título para abrir explicações ou informações técnicas adicionais.
- **Sair:** encerra a sessão de acesso; será necessário informar as credenciais novamente.

### Componentes e funções visíveis

| Componente | Para que serve | Como usar |
|---|---|---|
| Guias da barra superior (`st.button`) | Navegar entre as páginas | Clique no nome da página; a página ativa fica em negrito |
| Cartões (`st.metric` e cartões de resumo) | Resumir valores e mudanças recentes | Leia o valor principal e a observação logo abaixo |
| Lista de opções (`st.selectbox`) | Escolher um distrito, unidade, indicador ou período | Abra a lista e selecione uma opção |
| Seleção múltipla (`st.multiselect`) | Aplicar mais de um distrito ao mesmo tempo | Marque todas as opções desejadas |
| Controle deslizante (`st.slider`) | Ajustar um limite numérico, como o mínimo de elegíveis | Arraste o marcador ou clique na posição desejada |
| Abas (`st.tabs`) | Organizar análises diferentes na mesma página | Clique no título da aba |
| Expansor (`st.expander`) | Mostrar explicações ou detalhes quando necessário | Clique no título para abrir ou fechar |
| Formulário (`st.form`) | Agrupar campos que são enviados juntos | Preencha os campos e clique em Salvar/Entrar |
| Tabela (`st.dataframe`) | Consultar valores detalhados | Role a tabela; use os controles disponíveis para buscar ou ordenar |
| Gráfico (`st.altair_chart`) | Comparar categorias e tendências | Passe o cursor sobre uma marca para ver detalhes |
| Download (`st.download_button`) | Exportar uma tabela para CSV | Clique e escolha onde salvar o arquivo |
| Botão (`st.button`) | Executar uma ação pontual, como atualizar o relatório | Clique uma vez e aguarde a página atualizar |

## Páginas

### Visão Geral

Apresenta três cartões: cadastros ativos, proporção de pessoas elegíveis que responderam “Sim” à orientação sexual e proporção de equipes abaixo do limite de atenção de 15%.

Na seção **Mapa por Distrito Sanitário**, o mapa e as barras aparecem lado a lado:

1. **Colorir o mapa por** começa em **Sem filtro**, com uma cor própria para cada distrito. Selecione uma proporção para colorir o mapa em azul.
2. **Indicador para círculos e barras** também começa em **Sem filtro**; nesse estado, não há círculos nem gráfico de comparação.
3. Escolha um indicador para mostrar círculos vermelhos no mapa e barras comparativas ao lado. Se também selecionar uma proporção em **Colorir o mapa por**, as duas camadas serão combinadas.
4. **Medida** alterna entre quantidade e percentual do denominador do indicador.
5. Passe o cursor sobre um círculo ou uma barra para consultar valores e denominadores.

Logo abaixo do mapa, à esquerda, **Ranking de Distritos** ordena os distritos pela proporção observada. À direita, a tendência apresenta a evolução da proporção de “Sim”; escolha 6, 12 ou 24 meses e abra **Ver como tabela** para consultar os valores.

### Adequação do preenchimento

Use **Distrito Sanitário** e **Unidade de Saúde** para filtrar os dados. O gráfico de completude compara quatro campos de equidade; completude é a proporção de registros preenchidos entre os registros esperados. Orientação sexual e identidade de gênero consideram apenas pessoas elegíveis.

As abas mostram:

- **Ranking por equipe:** equipes com menores proporções de “Sim”; o gráfico mostra as primeiras 30.
- **Planilha de monitoramento:** indicadores agregados por unidade e botão para baixar CSV.
- **Qualidade × gabarito:** compara regras de qualidade com defeitos conhecidos. O relatório só aparece depois de executar `validar` contra um PostgreSQL carregado com a mesma base.

#### Gerar o relatório Qualidade × gabarito

Esse relatório não é produzido ao abrir o painel nem pelo comando `validar --sem-banco`. Ele depende das tabelas e visões de qualidade no PostgreSQL e é salvo em `saida\base\relatorios\qualidade_vs_gabarito.csv`.

1. Inicie o serviço PostgreSQL, se estiver usando o Docker Compose:

   ```powershell
   docker compose up -d postgres
   ```

2. Configure a conexão no PowerShell:

   ```powershell
   $env:APS_DSN = "postgresql://aps:aps@localhost:5432/aps_recife"
   ```

3. Confirme que esse banco já foi carregado com os arquivos de `saida\base`. Se ainda não foi carregado, `carregar` recria os esquemas do banco; confirme que está usando o banco correto e que os dados existentes podem ser substituídos antes de executar:

   ```powershell
   .\.venv\Scripts\python.exe -m aps_sintetico carregar --saida saida\base
   ```

4. Gere o relatório:

   ```powershell
   .\.venv\Scripts\python.exe -m aps_sintetico validar --saida saida\base
   ```

5. Volte à aba e clique em **Verificar relatório novamente**. A tabela será carregada quando o CSV existir.

Sem conexão ao banco ou sem os dados carregados, a aba informa que o relatório ainda não está disponível. O restante do painel pode ser usado com as tabelas analíticas Parquet.

### Prevenção IA

Exibe a fila de equipes que podem ficar abaixo de 15% de “Sim” no próximo quadrimestre, desde que os resultados do comando `ml` estejam disponíveis. O **score de risco** ordena as equipes e não deve ser interpretado como probabilidade calibrada.

As abas incluem a fila para download, previsões por distrito, mapa com círculos vermelhos e gráficos de barras, comparação de modelos, justificativa e **O que pesa na decisão**. Quando o modelo escolhido é Persistência (regra), não há importância por permutação: a página explica isso e compara o “Sim” atual das 15 equipes priorizadas. As previsões apoiam a priorização; não identificam pessoas nem substituem a avaliação da gestão.

### Preenchimento Virtual

Formulário demonstrativo para registrar uma pessoa sintética, com equipe, microárea, raça/cor, orientação sexual, identidade de gênero e deficiência. A idade pode bloquear campos conforme as regras do projeto. **Salvar cadastro** grava no banco SQLite local da pasta de saída. **Gerar 200 cadastros de exemplo** cria registros sintéticos para explorar os cruzamentos e tabelas; não use dados pessoais reais.

À direita, selecione os campos de linhas e colunas para visualizar o cruzamento, consulte os cadastros recentes ou baixe-os em CSV.

### Banco de Dados

Página didática do SQLite local do formulário. **Estatística** mostra distribuição, médias e comparações; escolha distritos e número mínimo de elegíveis para filtrar.

As outras abas permitem consultar e demonstrar tabelas, gatilhos, procedimento de fechamento de carga e views. **CRUD** pode inserir, editar e excluir registros; **Salvar alterações** grava as mudanças. Fechar uma carga torna os registros anteriores imutáveis. Use essas ações apenas na base demonstrativa.

### SQL e Inferência

- **Consultas SQL:** escolha uma consulta pronta, confira o SQL e seus resultados. A consulta livre aceita somente instruções `SELECT`.
- **KPI χ² por equipe:** compara a distribuição de raça/cor da equipe com a do distrito e mostra medidas de significância e tamanho do efeito.
- **Inferência × referências:** compara estimativas sintéticas e intervalos com valores de referência, quando o relatório correspondente existe.

## Termos usados no painel

- **DS:** Distrito Sanitário.
- **Elegíveis:** pessoas que atendem às regras de idade e denominador do indicador.
- **“Sim” no dado real:** resposta afirmativa entre as pessoas elegíveis; não é uma inferência de atributo individual.
- **p.p.:** pontos percentuais, usados para comparar diferenças entre proporções.
- **Gabarito:** defeitos conhecidos usados para avaliar as regras de qualidade.
