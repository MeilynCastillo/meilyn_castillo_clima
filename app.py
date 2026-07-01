import streamlit as st
from api_client import obtener_clima

st.set_page_config(page_title="Clima API", page_icon=":sunny:", layout="wide")

st.title("Aplicación de Clima con API Open-Meteo")
st.write("Esta aplicación permite obtener datos de clima en tiempo real desde la API Open-Meteo.")

menu = st.sidebar.selectbox(
    "Seleccione una opción",
    [
        "Inicio",
        "Consultar clima actual"
    ]
)


if menu == "Inicio":
    st.header("Bienvenido a la aplicación de Clima / Meilyn Castillo")
    st.info("Seleccione una opción en el menú lateral para comenzar.")

elif menu == "Consultar clima actual":
    st.header("Consultar clima actual")
    ciudad = st.text_input("Ingrese el nombre de la ciudad (ej. Tegucigalpa)")
    lat = st.number_input("Latitud", value=14.0723)
    lon = st.number_input("Longitud", value=-87.1921)

    if st.button("Obtener clima"):
        clima = obtener_clima(lat, lon)
        if clima:
            st.success(f"Clima actual en {ciudad}:")
            st.metric("Temperatura (°C)", clima["temperature"])
            st.metric("Velocidad del viento (km/h)", clima["windspeed"])
            st.metric("Fecha/Hora", clima["time"])
        else:
            st.error("No se pudo obtener el clima.")
