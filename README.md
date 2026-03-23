# 📊 Customer Churn Prediction App

Aplicação interativa desenvolvida com **Streamlit** para previsão de
churn (cancelamento de clientes) em empresas de telecomunicações
utilizando **Machine Learning**.

------------------------------------------------------------------------

## 🚀 Objetivo

Este projeto tem como objetivo prever a probabilidade de um cliente
cancelar um serviço (churn), auxiliando empresas na retenção de clientes
e tomada de decisões estratégicas.

------------------------------------------------------------------------

## 🧠 Tecnologias Utilizadas

-   Python
-   Streamlit
-   Pandas
-   NumPy
-   Scikit-learn
-   Joblib

------------------------------------------------------------------------

## 📦 Estrutura do Projeto

### 🔹 Carregamento de Artefatos

O sistema utiliza arquivos previamente treinados:

-   churn_model.pkl → Modelo de Machine Learning\
-   scaler.pkl → Normalizador de dados\
-   encoders.pkl → Codificadores para variáveis categóricas

------------------------------------------------------------------------

## 🔹 Features Utilizadas

``` python
FEATURES = [
'gender','SeniorCitizen','Partner','Dependents','tenure',
'PhoneService','MultipleLines','InternetService','OnlineSecurity',
'OnlineBackup','DeviceProtection','TechSupport','StreamingTV',
'StreamingMovies','Contract','PaperlessBilling','PaymentMethod',
'MonthlyCharges','TotalCharges','AvgCharges','NewCustomer'
]
```

------------------------------------------------------------------------

## 🖥️ Interface do Usuário

A interface permite inserir informações do cliente, como:

-   Dados demográficos (gênero, idade)\
-   Serviços contratados\
-   Tipo de contrato\
-   Forma de pagamento\
-   Valores financeiros

------------------------------------------------------------------------

## ⚙️ Engenharia de Features

Duas novas variáveis são criadas:

-   AvgCharges → Média de cobrança mensal\
-   NewCustomer → Indica se o cliente é novo (\< 12 meses)

``` python
data["AvgCharges"] = data["TotalCharges"] / (data["tenure"] + 1)
data["NewCustomer"] = (data["tenure"] < 12).astype(int)
```

------------------------------------------------------------------------

## 🔄 Processamento

-   Codificação de variáveis categóricas\
-   Ordenação das features\
-   Normalização com scaler

------------------------------------------------------------------------

## 🔮 Predição

O modelo retorna:

-   Classe (Churn ou Não Churn)\
-   Probabilidade de churn\
-   Probabilidade de permanência

------------------------------------------------------------------------

## 📊 Exemplo de Resultado

-   Cliente tende a permanecer\
-   Probabilidade de churn: 2.46%\
-   Probabilidade de permanência: 97.54%

------------------------------------------------------------------------

## 🎯 Benefícios do Projeto

-   Redução de churn\
-   Tomada de decisão baseada em dados\
-   Aplicação prática de Machine Learning\
-   Interface amigável para usuários não técnicos

------------------------------------------------------------------------

## 📌 Conclusão

Este projeto demonstra como modelos de Machine Learning podem ser
integrados a aplicações web simples, permitindo análises preditivas em
tempo real.
