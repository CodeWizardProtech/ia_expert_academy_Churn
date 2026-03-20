# Guia de Preparação de Dados para Treinamento de Modelos

Este documento detalha os passos essenciais na preparação de dados para treinar modelos de machine learning, desde a divisão dos dados até a normalização de variáveis.

---

## 1. Divisão dos Dados com `train_test_split`

A primeira etapa crucial é dividir o dataset em conjuntos de treino e teste. Isso nos permite treinar o modelo com uma parte dos dados e validar sua performance com dados que ele nunca viu antes.

### O que cada parte significa:

*   **`x`**: As **features** (variáveis independentes). São os dados de entrada que o modelo usará para aprender.
*   **`y`**: O **target** (variável dependente). É o que queremos prever (por exemplo, a probabilidade de um cliente cancelar um serviço).
*   **`train_test_split`**: A função da biblioteca `sklearn.model_selection` responsável por realizar essa divisão.

### Saídas da Função:

*   **`x_train`**: Subconjunto de `x` para treinar o modelo (geralmente 80% dos dados, se `test_size=0.2`).
*   **`x_test`**: Subconjunto de `x` para testar o modelo (os 20% restantes).
*   **`y_train`**: Subconjunto de `y` correspondente ao `x_train`.
*   **`y_test`**: Subconjunto de `y` correspondente ao `x_test`.

### Parâmetros Importantes:

*   **`test_size=0.2`**: Define que 20% dos dados serão alocados para o conjunto de teste, e os 80% restantes para treino.
*   **`random_state=42`**: Garante que a divisão dos dados seja sempre a mesma a cada execução do código. Isso é fundamental para a reprodutibilidade dos resultados.

---

## 2. Entendendo o `shape` dos Dados

É comum notar que os `shapes` (formatos) dos conjuntos de treino e teste são diferentes. Isso ocorre porque `x` contém múltiplas colunas (features), enquanto `y` contém apenas uma (o target).

*   `x_train.shape` → **`(5634, 22)`**
    *   Significa que o conjunto de treino tem **5634 linhas** (amostras) e **22 colunas** (features).

*   `y_train.shape` → **`(5634,)`**
    *   Significa que temos **5634 valores** em uma única dimensão (um vetor).

*   `x_test.shape` → **`(1409, 22)`**
    *   O conjunto de teste tem **1409 linhas** e as mesmas **22 colunas** de features.

*   `y_test.shape` → **`(1409,)`**
    *   O target correspondente ao teste tem **1409 valores** em uma única dimensão.

### Forçar `y` para Duas Dimensões

Se for necessário que `y` tenha um formato de matriz `(linhas, colunas)`, você pode fazer o seguinte:

```python
y = y.values.reshape(-1, 1)
```

Com isso, o `y_train.shape` se tornaria `(5634, 1)`.

---

## 3. A Padronização de Dados com `StandardScaler`

A padronização é um passo de pré-processamento que ajusta a escala das features. O `StandardScaler` transforma os dados para que cada coluna tenha **média 0** e **desvio padrão 1**.

Isso é vital para algoritmos sensíveis à escala, como Regressão Logística, SVM e Redes Neurais.

```python
from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()

x_train = scaler.fit_transform(x_train)
x_test = scaler.transform(x_test)
```

### Como funciona:

1.  **`scaler.fit_transform(x_train)`**:
    *   O método `fit` calcula a média (μ) e o desvio padrão (σ) de cada coluna **usando apenas os dados de treino**.
    *   O método `transform` aplica a padronização: 
        $x' = \frac{x - \mu}{\sigma}$
    *   Isso garante que o `x_train` seja padronizado.

2.  **`scaler.transform(x_test)`**:
    *   Aqui, usamos apenas `transform` para aplicar a mesma média e desvio padrão calculados no conjunto de treino.
    *   **Atenção**: Nunca use `fit` ou `fit_transform` nos dados de teste. Isso causaria "vazamento de dados" (data leakage), onde o modelo "aprende" com os dados de teste, tornando a avaliação de sua performance irreal.

---

## 4. Pré-processamento de Colunas Categóricas e Numéricas

Antes de aplicar o `StandardScaler`, é fundamental separar as variáveis pelo tipo, pois ele só funciona com dados numéricos.

### Colunas Categóricas (texto)

Variáveis como `gender`, `Contract`, ou `PaymentMethod` precisam ser convertidas para um formato numérico.

*   **Excluir**: Colunas que são apenas identificadores (ex: `customerID`) devem ser removidas.
*   **Converter para numéricas**:
    *   **`LabelEncoder`**: Ideal para variáveis binárias (ex: Yes/No, Male/Female).
    *   **`OneHotEncoder`**: Ideal para múltiplas categorias (ex: DSL, Fiber optic). Ele cria colunas binárias para cada categoria, evitando que o modelo interprete os valores como uma ordem hierárquica.

### Colunas Numéricas (valores contínuos)

Variáveis como `MonthlyCharges`, `TotalCharges` e `tenure` são as que devem ser padronizadas com `StandardScaler`.

### Fluxo de Trabalho Correto:

1.  **Separar** as colunas em dois grupos: categóricas e numéricas.
2.  **Converter** as colunas categóricas para um formato numérico (`LabelEncoder` ou `OneHotEncoder`).
3.  **Aplicar** o `StandardScaler` **apenas** nas colunas numéricas.
4.  **Juntar** as colunas processadas para formar o conjunto de dados final para o treinamento.
