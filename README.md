# projeto-avaliativo-m1-saude-cardiovascular
Pipeline de limpeza e preparação de dados de saúde cardiovascular em Python (POO), com logs e divisão treino/teste.
# Pipeline de limpeza de dados de saúde cardiovascular

Projeto Avaliativo do Módulo 1 do curso Desenvolvimento de IA para Análise Preditiva (T5), SCTec/SENAI.

## Objetivo

Pipeline em Python orientado a objetos que acompanha uma base de pesquisa de saúde cardiovascular desde a leitura, passando pela inspeção, limpeza e divisão em treino e teste, até a exportação dos arquivos preparados. As decisões de limpeza são justificadas e registradas, e a execução gera logs para que o processo possa ser reproduzido.

A variável alvo é `HeartDiseaseorAttack` (0 = sem histórico relatado; 1 = histórico autorrelatado de doença coronariana ou infarto). Este projeto **só prepara os dados**: não treina modelo e não deve ser usado para diagnóstico.

## Origem dos dados

- Base: *Heart Disease Health Indicators*, recorte da pesquisa BRFSS 2015 (CDC, EUA).
- Fonte original: https://www.cdc.gov/brfss/annual_data/annual_2015.html
- Recorte usado: https://www.kaggle.com/datasets/alexteboul/heart-disease-health-indicators-dataset
- Cópia didática fornecida no curso, com ruído controlado: 254.880 linhas e 23 colunas, incluindo o identificador artificial `id_registro_didatico`, que não identifica pessoa real.
- Como obter: [PREENCHER: onde baixar o CSV e em qual pasta colocar]

## Estrutura do repositório

```
projeto-avaliativo-m1-saude-cardiovascular/
├── README.md
├── requirements.txt
├── projeto.ipynb
├── dados/
│   ├── brutos/            # dados originais, antes da limpeza
│   └── processados/       # treino_limpo.csv e teste_limpo.csv
├── pipeline_limpeza/      # classes da pipeline
├── docs/
│   └── decisoes_limpeza.md
├── logs/
│   └── pipeline.log
└── saidas/                # gráficos
```

## Tecnologias

Python 3.13, pandas, matplotlib, seaborn, Jupyter. [PREENCHER: confirmar com `pip freeze`]

## Como executar

1. Clonar o repositório:
   ```bash
   git clone https://github.com/vaniamariabatista-cyber/projeto-avaliativo-m1-saude-cardiovascular.git
   cd projeto-avaliativo-m1-saude-cardiovascular
   ```
2. Criar e ativar o ambiente virtual:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```
3. Instalar as dependências:
   ```bash
   pip install -r requirements.txt
   ```
4. Colocar o CSV em `dados/brutos/`.
5. Executar a pipeline: [PREENCHER: abrir `projeto.ipynb` e rodar todas as células]

## Arquivos gerados

- `dados/processados/treino_limpo.csv` e `teste_limpo.csv`
- `logs/pipeline.log`
- `saidas/`: gráficos da inspeção
- Resultado esperado: [PREENCHER: quantidade de linhas em cada arquivo]

## Etapas da pipeline

1. Leitura e inspeção
2. Limpeza (cópias, ausentes, códigos fora do domínio, valores extremos)
3. Padronização e transformações
4. Divisão 80/20 com semente fixa
5. Exportação e conferência

Classes: [PREENCHER: nome e responsabilidade de cada uma, coordenadas por `PipelineLimpeza`]

## Decisões de limpeza

Todas as decisões, com justificativa, impacto e alternativa considerada, estão em [`docs/decisoes_limpeza.md`](docs/decisoes_limpeza.md).

## Limitações

- Os dados são autorrelatados e vêm de uma pesquisa de 2015.
- `Age`, `Education` e `Income` são categorias codificadas, não valores reais.
- [PREENCHER: limitações que você encontrar ao longo do projeto]

## Melhorias futuras

[PREENCHER: por exemplo, testes automatizados, parametrização por arquivo de configuração]

## Uso de inteligência artificial

[PREENCHER com o que realmente aconteceu. Veja a observação abaixo.]

## Vídeo de apresentação

[PREENCHER: link do Google Drive]

## Referências

- Material e códigos das aulas do curso: [PREENCHER: indicar quais trechos foram reaproveitados]