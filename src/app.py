import streamlit as st
import joblib
import numpy as np
import pandas as pd


model = joblib.load('churn_model.pkl')
scaler = joblib.load('scaler.pkl')
encoders = joblib.load('encoders.pkl')


FEATURES = [
    'gender', 'SeniorCitizen', 'Partner', 'Dependents', 'tenure',
    'PhoneService', 'MultipleLines', 'InternetService', 'OnlineSecurity',
    'OnlineBackup', 'DeviceProtection', 'TechSupport', 'StreamingTV',
    'StreamingMovies', 'Contract', 'PaperlessBilling', 'PaymentMethod',
    'MonthlyCharges', 'TotalCharges', 'AvgCharges', 'NewCustomer'
]

st.title('Previsão de Churn de Clientes de Telecomunicações')

st.write("""Preencha as informações abaixo para prever se um cliente irá cancelar o serviço (churn).""")

# Inputs do usuário
gender = st.selectbox("Gender", ["Female", "Male"])

senior = st.selectbox("Senior Citizen", [0,1])

partner = st.selectbox("Partner", ["Yes","No"])

dependents = st.selectbox("Dependents", ["Yes","No"])

tenure = st.slider("Tenure (months)", 0, 72)

phone = st.selectbox("Phone Service", ["Yes","No"])

multiple = st.selectbox("Multiple Lines", ["Yes","No","No phone service"])

internet = st.selectbox("Internet Service", ["DSL","Fiber optic","No"])

online_sec = st.selectbox("Online Security", ["Yes","No","No internet service"])

online_backup = st.selectbox("Online Backup", ["Yes","No","No internet service"])

device_prot = st.selectbox("Device Protection", ["Yes","No","No internet service"])

tech_support = st.selectbox("Tech Support", ["Yes","No","No internet service"])

stream_tv = st.selectbox("Streaming TV", ["Yes","No","No internet service"])

stream_movies = st.selectbox("Streaming Movies", ["Yes","No","No internet service"])

contract = st.selectbox("Contract", ["Month-to-month","One year","Two year"])


paperless = st.selectbox("Paperless Billing", ["Yes","No"])

payment = st.selectbox(
"Payment Method",
[
"Electronic check",
"Mailed check",
"Bank transfer (automatic)",
"Credit card (automatic)"
]
)

monthly = st.number_input("Monthly Charges",min_value=0.0)

total = st.number_input("Total Charges",min_value=0.0)


if st.button("Predict Churn"):
    data = pd.DataFrame([{
        "gender": gender,
        "SeniorCitizen": senior,
        "Partner": partner,
        "Dependents": dependents,
        "tenure": tenure,
        "PhoneService": phone,
        "MultipleLines": multiple,
        "InternetService": internet,
        "OnlineSecurity": online_sec,
        "OnlineBackup": online_backup,
        "DeviceProtection": device_prot,
        "TechSupport": tech_support,
        "StreamingTV": stream_tv,
        "StreamingMovies": stream_movies,
        "Contract": contract,
        "PaperlessBilling": paperless,
        "PaymentMethod": payment,
        "MonthlyCharges": monthly,
        "TotalCharges": total
    }])

    #FEATURE ENGINEERING
    data['AvgCharges'] = data['TotalCharges'] / (data['tenure'] + 1)
    data['NewCustomer'] = (data['tenure'] < 12).astype(int)

    # ENCODING

    for col in encoders:
        if col in data.columns:
          data[col] = encoders[col].transform(data[col])

        #Insure features order
    data = data[FEATURES]

    # SCALING

    data_scaled = scaler.transform(data)

    prediction = model.predict(data_scaled)[0]

    probabilities = model.predict_proba(data_scaled)[0]

    churn_prob = probabilities[1]
    stay_prob = probabilities[0]

    # =========================
    # Output
    # =========================
    st.subheader("Prediction Result")
    if prediction == 1:
        st.error("Customer is likely to churn")
    else:
        st.success("Customer is likely to stay")
    
    st.write(f"Probability of churn: {churn_prob:.2%}")
    st.write(f"Probability of staying: {stay_prob:.2%}")

    st.progress(float(churn_prob))