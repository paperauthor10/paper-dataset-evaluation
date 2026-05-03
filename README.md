# Avaliação Automatizada de Imóveis via VLM - Repositório de Pesquisa

Este repositório anônimo contém todos os dados, metodologias (prompts) e scripts de teste mencionados no artigo científico. Ele permite a reprodutibilidade integral dos testes realizados neste estudo utilizando o modelo Gemini 2.5 Flash.

## Estrutura do Repositório

O projeto está dividido em três componentes principais:

* **`/datasets`**
  Contém o conjunto de dados utilizado na nossa avaliação. Inclui o arquivo `gabarito.csv` (contendo o *ground truth* das características para o cálculo sistemático das métricas de F1-Score) e o diretório de imagens.

* **`/prompts`**
  Guarda as instruções de sistema (*system prompts*) projetadas ao longo da pesquisa. Estão categorizados pelas tipologias estudadas (`apartamento`, `casa terrea` e `casa de condominio`) e divididos nas arquiteturas de engenharia de prompt propostas:
  * **Generalista:** 1 prompt longo e detalhado estipulando a regra para extração simultânea de todas as 12 características edilícias.
  * **Especialistas:** 12 prompts separados, construídos de forma independente para extrair cada componente avaliado.
  * **Agrupados:** 7 blocos de prompts onde as características afins do sistema de avaliação de imóveis foram unidas.

* **`/scripts`**
  Códigos estruturais completos em Python pré-configurados para executar o experimento utilizando a API do Google Gemini como um VLM (Vision Language Model). Cada tipologia possui scripts isolados para carregar nativamente os três níveis hierárquicos de prompts da pesquisa.

## Como Explorar e Executar

Para reproduzir os testes com o modelo:

1. Clone o repositório localmente e instale os pacotes necessários:
   `pip install google-generativeai pillow`
2. Abra os arquivos `.py` dentro da pasta `scripts/` correspondente ao design de prompt pretendido.
3. Substitua a variável de ambiente `API_KEY = "SUA_CHAVE_API_AQUI"` pela credencial local com permissivo no AI Studio.
4. Ao rodar os scripts (como no exemplo: `python run_especialistas.py`), os arquivos contendo toda a inferência de retorno do modelo serão automaticamente salvos no formato **JSON** em sua pasta `resultados/`.
