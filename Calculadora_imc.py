import streamlit as st

st.title("CALCULADORA IMC")
st.sidebar.header("Parametros")
peso = st.sidebar.number_input("PESO (KG)", 30.0, 300.0, value= 70.0)
estatura = st.sidebar.number_input("ESTATURA (CM)", 110.0, 250.0 ,    170.0)

if st.button("CALCULAR"):
   estatura_m = estatura / 100
   imc = peso / (estatura_m ** 2)
   st.metric(label="SU IMC ES DE:", value=f"{imc:.2f}")
if imc < 25:
   st.success("RANGO OPTIMO")
else:
   st.warning("ATENCION")
