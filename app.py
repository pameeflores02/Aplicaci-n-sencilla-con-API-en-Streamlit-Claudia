
import streamlit as st
import pandas as pd
from Api_client import ob_clima_api

st.set_page_config("Weather App")
st.header("WEATHER APP - CLAUDIA AGUILAR")

menu=st.sidebar.selectbox("Seleccione unao opcion",
                          ["Inicio",
                           "Consumir API",
                           "Clima en tiempo real",
                           ])

if menu=="Inicio":
    st.subheader("Inicio")
    st.write("Bienvenido a la aplicación de clima. Seleccione 'Consumir API' en el menú lateral para obtener los datos del clima actual.")

elif menu=="Consumir API":
    st.header("Consumir Api Publica")
    st.write("Esta sección consume la API pública de Open-Meteo para obtener datos del clima actual.")
    st.code("API_URL = 'https://api.open-meteo.com/v1/forecast?latitude=52.52&longitude=13.41&current=temperature_2m,wind_speed_10m&hourly=temperature_2m,relative_humidity_2m,wind_speed_10m'")
    
    
    if st.button("CONSUMIR API"):
        clima = ob_clima_api()
        if clima:
            st.write("Datos del clima obtenidos con éxito:")
            st.json(clima)
        else:
            st.error("Error al obtener los datos del clima. Por favor, inténtelo de nuevo más tarde.")
            
elif menu=="Clima en tiempo real":
    st.header("Clima en Tiempo Real")
    st.write("Datos meteorológicos actuales y pronóstico por horas para Berlín, Alemania.")
    
    if st.button("Obtener Clima Actual"):
        with st.spinner("Consultando API..."):
            clima = ob_clima_api()
            
        if clima and isinstance(clima, dict):
            # Datos actuales
            current = clima.get('current', {})
            temp_actual = current.get('temperature_2m', 'N/A')
            viento_actual = current.get('wind_speed_10m', 'N/A')
            
            # Métricas
            st.subheader("Condiciones Actuales")
            col1, col2 = st.columns(2)
            col1.metric("🌡️ Temperatura", f"{temp_actual}°C")
            col2.metric("💨 Velocidad del Viento", f"{viento_actual} km/h")
            
            # Datos horarios
            hourly = clima.get('hourly', {})
            if hourly:
                st.subheader("Pronóstico por Horas")
                
                # Crear DataFrame para el gráfico
                df = pd.DataFrame({
                    'Hora': hourly.get('time', []),
                    'Temperatura (°C)': hourly.get('temperature_2m', []),
                    'Humedad (%)': hourly.get('relative_humidity_2m', []),
                    'Viento (km/h)': hourly.get('wind_speed_10m', [])
                })
                
                # Gráfico de temperatura
                st.write("**Temperatura por horas:**")
                st.line_chart(df.set_index('Hora')['Temperatura (°C)'])
                
                # Tabla con datos
                st.write("**Datos detallados:**")
                st.dataframe(df, use_container_width=True)
        else:
            st.error("Error al obtener los datos del clima. Por favor, inténtelo de nuevo más tarde.")