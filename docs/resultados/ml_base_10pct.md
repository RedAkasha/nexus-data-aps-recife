# Comparação final de modelos e justificativa técnica

**Problema:** classificar se a equipe terminará o próximo quadrimestre com "Sim" em orientação sexual abaixo de 15% (alerta de baixo preenchimento). Prevalência no teste: 0,192.

**Modelo definitivo: Persistência (regra).** Treino 20231–20252 (3162 linhas), teste [20253, 20261] (861 linhas).

## 1. Comparação (persistência alerta se Sim < 15%; demais, limiar de maior F1 no walk-forward)

| Modelo | AP walk-forward (± EP) | AP teste | AUC | Precisão | Revocação | F1 | Precisão@10% |
|---|---|---|---|---|---|---|---|
| Persistência (regra) ✅ | 0,991 ± 0,001 | 0,991 | 0,998 | 0,950 | 0,921 | 0,935 | 1,000 |
| Regressão logística | 0,987 ± 0,002 | 0,990 | 0,998 | 0,956 | 0,927 | 0,942 | 1,000 |
| Árvore de decisão | 0,976 ± 0,005 | 0,979 | 0,992 | 0,980 | 0,885 | 0,930 | 1,000 |
| KNN | 0,970 ± 0,004 | 0,971 | 0,992 | 0,913 | 0,891 | 0,902 | 1,000 |
| Floresta aleatória | 0,990 ± 0,001 | 0,991 | 0,998 | 0,934 | 0,945 | 0,940 | 1,000 |
| AdaBoost | 0,991 ± 0,001 | 0,989 | 0,997 | 0,944 | 0,921 | 0,933 | 1,000 |

Recall no teste: 0,921. O limiar da persistência é a própria definição do alerta (15%) e não foi ajustado.
Os escores servem para ordenar risco; não foram calibrados como probabilidades.

**Onde a persistência não enxerga** (equipes hoje fora de alerta; novos alertas no teste: 13):

| Modelo | Revocação dos novos alertas | AP entre equipes fora de alerta |
|---|---|---|
| Persistência (regra) | 0,000 | 0,606 |
| Regressão logística | 0,077 | 0,509 |
| Árvore de decisão | 0,000 | 0,418 |
| KNN | 0,231 | 0,338 |
| Floresta aleatória | 0,308 | 0,514 |
| AdaBoost | 0,000 | 0,443 |

IC 95% (bootstrap por equipe) do AP do definitivo: 0,983–0,997. A diferença para a persistência não se aplica porque ela foi escolhida.

## 2. Por que este modelo

- **Critério definido antes do teste:** maior AP médio no walk-forward; entre os que ficam a 1 erro-padrão do melhor (Persistência (regra), Floresta aleatória, AdaBoost), o mais explicável. Venceu a persistência no walk-forward: não.
- **Persistência é um rival muito forte:** cerca de 98% das equipes mantêm (base de 10%) o estado (baixo/não baixo) de um quadrimestre para o outro, então "quem está baixo hoje" já acerta quase tudo. Por isso o modelo definitivo é avaliado também onde a regra é cega: nas equipes que HOJE estão fora de alerta (tabela abaixo). A linha de base também participa da escolha; o modelo só é preferido se melhorar a validação de forma consistente.
- **Métrica principal = AP** (área sob precisão–revocação): só ~1 em cada 5 equipes entra em alerta, e a acurácia seria enganosa com classe rara.
- **Limiar:** corte natural de 15% na persistência; maior F1 no walk-forward nos modelos treinados.
- **Período completo:** o quadrimestre em curso não é usado como alvo nem como ponto de partida da previsão.
- **Explicabilidade:** a equipe de saúde precisa entender por que foi sinalizada; a regra de 1 EP favorece a alternativa mais simples, incluindo linhas de base.

## 3. Como evitamos vazamento

- Treino termina em 20252, teste começa em 20253 (treino anterior ao teste: sim).
- Variáveis só usam dados até o fim do quadrimestre t; o rótulo é do t+1.
- Walk-forward (janela expansível) para escolher modelo e limiar; pré-processamento dentro do Pipeline.
- Hiperparâmetros por Grid/Random Search só no treino, com dobras temporais. O AP do walk-forward dos modelos ajustados é levemente otimista, porque as mesmas dobras escolhem os hiperparâmetros.
- O teste não entra em nenhuma escolha automática, mas já havia sido consultado em versões anteriores do projeto.
- Teste de sanidade: com rótulos embaralhados o AP foi 0,235 (≈ prevalência 0,192).
- Bootstrap agrupado por equipe (linhas da mesma equipe não são independentes).

## 4. Variáveis mais importantes: AdaBoost (permutação no teste)

| Variável | Queda no AP |
|---|---|
| prop_sim_os | 0,380 |
| prop_sim_ig | 0,035 |
| media_movel_3 | 0,005 |
| prop_sim_os_lag2 | 0,001 |
| prop_nao_os | 0,000 |
| prop_sim_os_lag1 | 0,000 |
| prop_ni_os | 0,000 |
| prop_criancas | 0,000 |

## 5. Limites

- Base sintética: o desempenho mostra o método, não o desempenho real na rede.
- O score ordena risco e não está calibrado como probabilidade.
- O modelo prevê risco, não causa; a decisão de apoio é da equipe gestora.
