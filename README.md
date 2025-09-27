
-----

# 🛍️ Projeto de Segmentação de Clientes para Farmácia

## 📖 Visão Geral

Este repositório contém um projeto de Data Science focado na segmentação de clientes de uma farmácia. O objetivo principal é identificar diferentes perfis de consumidores com base em seu comportamento de compra (frequência e gasto total), utilizando o algoritmo de clusterização não supervisionado **K-Means**.

O projeto demonstra um fluxo de trabalho completo, desde a geração de dados sintéticos, passando pelo pré-processamento, treinamento do modelo, até a visualização e interpretação dos resultados. Além disso, o projeto inclui testes unitários para garantir a qualidade e a confiabilidade da lógica de negócio.

-----

## ✨ Principais Funcionalidades

  * **Análise e Clusterização**: Utiliza o algoritmo K-Means da biblioteca Scikit-learn para agrupar clientes em 4 segmentos distintos.
  * **Testes Unitários**: Garante a robustez da lógica de negócio (ex: busca de produtos, regras de desconto) com testes automatizados usando Pytest.
  * **Código Documentado**: O código é limpo e comentado profissionalmente para facilitar o entendimento e a manutenção.
  * **Visualização de Dados**: Gera um gráfico de dispersão claro e informativo com Matplotlib e Seaborn para visualizar os segmentos de clientes.

-----

## 🛠️ Tecnologias Utilizadas

  * **Linguagem:** Python 3.10+
  * **Análise de Dados:**
      * Pandas
      * NumPy
  * **Machine Learning:**
      * Scikit-learn
  * **Visualização de Dados:**
      * Matplotlib
      * Seaborn
  * **Testes:**
      * Pytest

-----

## 🚀 Como Executar o Projeto

Siga os passos abaixo para configurar e executar o projeto em sua máquina local.

### 1\. Pré-requisitos

  * Python 3.10 ou superior instalado.
  * Git instalado.

### 2\. Instalação

**a. Clone o repositório:**

```bash
git clone https://github.com/SEU-USUARIO/projeto-analise-farmacia.git
cd projeto-analise-farmacia
```

**b. (Recomendado) Crie e ative um ambiente virtual:**

  * No Windows:
    ```bash
    python -m venv venv
    .\venv\Scripts\activate
    ```
  * No macOS/Linux:
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

**c. Instale as dependências do projeto:**

```bash
pip install -r requirements.txt
```

### 3\. Execução

**a. Para rodar a análise de segmentação de clientes:**

Execute o script principal. Ele irá processar os dados e exibir o gráfico de resultados no final.

```bash
python analise_de_clientes.py
```

*(Lembre-se de fechar a janela do gráfico para que o programa finalize completamente.)*

**b. Para rodar os testes unitários:**

Verifique se toda a lógica de negócio está funcionando corretamente.

```bash
pytest
```

Você deverá ver uma saída indicando que todos os testes passaram com sucesso.

-----

## 📂 Estrutura do Projeto

```
/projeto-analise-farmacia
|
├── analise_de_clientes.py    # Script principal com a análise e o modelo K-Means
├── regras_da_farmacia.py     # Módulo com a lógica de negócio (ex: descontos)
├── teste_das_regras.py       # Testes unitários para a lógica de negócio
└── requirements.txt          # Lista de dependências do projeto
```

-----

## 📊 Resultados

O modelo K-Means conseguiu agrupar os clientes em 4 segmentos distintos com base em seu comportamento de compra, como pode ser visto no gráfico abaixo.

***Para que a imagem apareça, suba uma captura de tela do seu gráfico para o repositório e substitua o nome do arquivo abaixo.***

A análise dos clusters permite uma interpretação de negócio valiosa:

  * **Segmento 0 (Azul):** Clientes com baixo volume de compras e baixo gasto. Podem ser clientes novos ou casuais.
  * **Segmento 1 (Verde):** Clientes com alto volume de compras e gasto moderado. Podem ser clientes fiéis que compram itens de menor valor.
  * **Segmento 2 (Roxo):** Clientes com baixo volume de compras, mas alto gasto. São compradores ocasionais de produtos de alto valor.
  * **Segmento 3 (Amarelo):** Clientes de alto valor, com alta frequência de compras e alto gasto total. São os clientes "VIP" da farmácia.

Esses insights podem ser usados para criar campanhas de marketing direcionadas, programas de fidelidade e otimizar a gestão de estoque.

-----

## 👨‍💻 Autor

Feito por **[Seu Nome Aqui]** 👋

  * **LinkedIn:** [seu-linkedin-aqui]
  * **GitHub:** [seu-github-aqui]
