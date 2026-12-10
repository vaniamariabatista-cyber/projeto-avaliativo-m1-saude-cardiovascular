# Decisões de limpeza

Este documento registra cada problema encontrado na base, a ação escolhida, a justificativa, o impacto e a alternativa considerada. As quantidades abaixo vêm da inspeção inicial e serão conferidas com o log da pipeline na execução final.

## 1. Códigos fora do domínio em `HighBP` e `Age`

- **Problema:** `HighBP` tem o valor 9 em 652 linhas, e `Age` tem o valor 99 em 402 linhas. O dicionário define `HighBP` como 0 ou 1 e `Age` como faixas de 1 a 13. Uma linha tem os dois problemas, então são 1.053 linhas distintas (0,41% da base).
- **Ação:** remover essas linhas, antes da divisão em treino e teste.
- **Justificativa:** os valores não correspondem a nenhuma resposta válida. Preencher exigiria assumir uma resposta que a pessoa não deu. Como a regra vem do dicionário e não dos dados, aplicá-la antes da divisão não causa vazamento.
- **Impacto:** perda de 0,41% das linhas. A proporção do alvo nas linhas removidas (8,93%) é próxima da base toda (9,42%), então a remoção não distorce a variável alvo.
- **Alternativa considerada:** transformar o código em ausente e preencher com a moda calculada no treino. Preservaria as outras 21 respostas, mas adicionaria valores assumidos e complicaria a pipeline por menos de meio por cento das linhas.

## 2. Valores impossíveis e extremos em `BMI`

- **Problema:** 201 linhas têm `BMI` igual a -5 (valor impossível) e 505 linhas têm `BMI` entre 120 e 160. Não há nenhuma linha entre 98 e 120, e o corpo da distribuição fica entre cerca de 15 e 50. Os 5.025 ausentes originais são tratados na decisão 4.
- **Ação:** transformar em ausente (`NaN`) todo `BMI` menor que 0 ou maior que 98, antes da divisão. A linha é mantida. [CONFIRMAR: máximo de `BMI` na base de referência sem ruído, para citar aqui]
- **Justificativa:** o -5 é impossível, e se repete 201 vezes com o mesmo valor, o que sugere código ou ruído. Os valores acima de 98 correspondem a pesos fisicamente implausíveis e formam um grupo isolado, separado dos demais por um intervalo vazio, e não uma cauda que decresce aos poucos. Por isso são tratados como erro e não como extremos reais. O limite de 98 é uma regra de plausibilidade fixa, não uma estatística calculada dos dados.
- **Impacto:** 706 valores (0,28% da base) viram ausentes, e o `BMI` passa de 5.025 para 5.731 ausentes (2,25%). O alvo nos valores acima de 98 é de 9,7%, parecido com o da base (9,4%).
- **Alternativa considerada:** remover as linhas, o que perderia 706 registros e as outras respostas corretas; manter os valores, o que distorceria média e desvio padrão; ou limitar ao valor 98 (*capping*), o que inventaria um valor que ninguém informou.