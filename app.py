import streamlit as st
import pandas as pd

import plotly.express as px

st.set_page_config(
    page_title="Panel de anuncios de coches",
    layout="wide"
)

@st.cache_data
def load_data():
    return pd.read_csv('vehicles_us.csv')

car_data = load_data()

st.header("Panel interactivo de anuncios de venta de coches")

st.write(
    """
    Esta aplicación web permite explorar de forma interactiva un conjunto de datos de anuncios 
    de venta de coches. Puedes visualizar la distribución del odómetro y la relación entre el 
    kilometraje y el precio.
    """
)

if st.checkbox("Mostrar una muestra de los datos"):
    st.write(car_data.head())

st.subheader("Visualizaciones")

hist_button = st.button("Construir histograma del odómetro")

if hist_button:
    st.write("Histograma de la columna `odometer`")
    fig_hist = px.histogram(
        car_data,
        x='odometer',
        nbins=30,
        title='Distribución del odómetro'
    )
    st.plotly_chart(fig_hist, use_container_width=True)

scatter_button = st.button("Construir gráfico de dispersión precio vs odómetro")

if scatter_button:
    st.write("Gráfico de dispersión entre `price` y `odometer`")
    fig_scatter = px.scatter(
        car_data,
        x='odometer',
        y='price',
        title='Relación entre precio y kilometraje',
        opacity=0.5
    )
    st.plotly_chart(fig_scatter, use_container_width=True)