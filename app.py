import streamlit as st
import pandas as pd
import numpy as np

st.title("Aplicacion de streamlit")
st.header("Este es un encabezado")
st.write("Este es un parrafo")
st.write("Este es un segundo parrafo")
st.write("Este es un tercer parrafo")

"___________________________________________________"

df = pd.DataFrame(np.random.randn(10, 2), columns=['precio', 'ventas'])
st.line_chart(df)
st.dataframe(df)
