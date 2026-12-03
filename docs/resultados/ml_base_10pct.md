# Comparação final de modelos e justificativa técnica

**Problema:** classificar se a equipe terminará o próximo quadrimestre com "Sim" em orientação sexual abaixo de 15% (alerta de baixo preenchimento). Prevalência no teste: 0,202.

**Modelo definitivo: Persistência (regra).** Treino 20231–20253 (3592 linhas), teste [20261, 20262] (862 linhas).

## 1. Comparação (teste, usado uma vez; limiar fixado no walk-forward p/ revocação ≥ 80%)

| Modelo | AP walk-forward (± EP) | AP teste | AUC | Precisão | Revocação | F1 | Precisão@10% |
|---|---|---|---|---|---|---|---|
| Persistência (regra) ✅ | 0,991 ± 0,001 | 0,994 | 0,999 | 1,000 | 0,787 | 0,881 | 1,000 |
| Regressão logística | 0,987 ± 0,003 | 0,994 | 0,999 | 0,993 | 0,764 | 0,864 | 1,000 |
| Árvore de decisão | 0,979 ± 0,005 | 0,980 | 0,990 | 1,000 | 0,747 | 0,855 | 1,000 |
| KNN | 0,969 ± 0,003 | 0,978 | 0,994 | 0,986 | 0,787 | 0,875 | 1,000 |
| Floresta aleatória | 0,989 ± 0,003 | 0,994 | 0,999 | 1,000 | 0,776 | 0,874 | 1,000 |

Recall no teste: 0,787; a meta de 80% foi usada apenas para definir o limiar no walk-forward e não é garantida no futuro.
Os escores servem para ordenar risco; não foram calibrados como probabilidades.

**Onde a persistência não enxerga** (equipes hoje fora de alerta; novos alertas no teste: 13):

| Modelo | Revocação dos novos alertas | AP entre equipes fora de alerta |
|---|---|---|
| Persistência (regra) | 0,000 | 0,724 |
| Regressão logística | 0,000 | 0,714 |
| Árvore de decisão | 0,000 | 0,507 |
| KNN | 0,231 | 0,434 |
| Floresta aleatória | 0,000 | 0,628 |

IC 95% (bootstrap por equipe) do AP do definitivo: 0,987–0,999. A diferença para a persistência não se aplica porque ela foi escolhida.

## 2. Por que este modelo

- **Critério definido antes do teste:** maior AP médio no walk-forward; entre os que ficam a 1 erro-padrão do melhor (Persistência (regra)), o mais explicável. Venceu a persistência no walk-forward: não.
- **Persistência é um rival muito forte:** ~95% das equipes mantêm o estado (baixo/não baixo) de um quadrimestre para o outro, então "quem está baixo hoje" já acerta quase tudo. Por isso o modelo definitivo é avaliado também onde a regra é cega: nas equipes que HOJE estão fora de alerta (tabela abaixo). A linha de base também participa da escolha; o modelo só é preferido se melhorar a validação de forma consistente.
- **Métrica principal = AP** (área sob precisão–revocação): só ~1 em cada 5 equipes entra em alerta, e a acurácia seria enganosa com classe rara.
- **Limiar:** definido no walk-forward para buscar a revocação desejada; a tabela mostra o desempenho real no teste, que pode ficar abaixo da meta.
- **Explicabilidade:** a equipe de saúde precisa entender por que foi sinalizada; a regra de 1 EP favorece a alternativa mais simples, incluindo linhas de base.

## 3. Como evitamos vazamento

- Treino termina em 20253, teste começa em 20261 (treino anterior ao teste: sim).
- Variáveis só usam dados até o fim do quadrimestre t; o rótulo é do t+1.
- Walk-forward (janela expansível) para escolher modelo e limiar; pré-processamento dentro do Pipeline.
- Hiperparâmetros fixos a priori; teste usado uma única vez.
- Teste de sanidade: com rótulos embaralhados o AP foi 0,237 (≈ prevalência 0,202).
- Bootstrap agrupado por equipe (linhas da mesma equipe não são independentes).

## 4. Limites

- Base sintética: o desempenho mostra o método, não o desempenho real na rede.
- O score ordena risco e não está calibrado como probabilidade.
- O modelo prevê risco, não causa; a decisão de apoio é da equipe gestora.
