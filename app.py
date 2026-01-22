import pandas as pd
import streamlit as st
import joblib


model = joblib.load('xgb_model.jb')

st.title("House Price Prediction")

st.write("Enter the Details Below to predict the House price")

inputs = ['OverallQual', 'GrLivArea', 'GarageArea', '1stFlrSF',
       'FullBath', 'YearBuilt', 'YearRemodAdd', 'MasVnrArea', 'Fireplaces',
       'BsmtFinSF1', 'LotFrontage', 'WoodDeckSF', 'OpenPorchSF', 'LotArea',
       'CentralAir']

input_data = {}
for i in inputs:
  if i == 'CentralAir':
    input_data[i] = st.selectbox(f"{i}",options=['Yes','No'],index=0)
  else:
    input_data[i] = st.number_input(
      f"{i}",
      value=0.0,
      step=1.0 if i in ['OverallQual','FullBatch','Firplaces'] else 0.1
    )

if st.button("Predict Price"):
  input_data['CentralAir'] = 1 if input_data['CentralAir'] == 'YES' else 0

  df = pd.DataFrame([input_data],columns=inputs)

  pred = model.predict(df)
  st.success(f"Predicted House Price : ${pred[0]:,.2f}")