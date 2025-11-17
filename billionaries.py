import streamlit as st
import pandas as pd
import plotly.express as px

# 1. Configuración de la página (modo ancho)
st.set_page_config(layout="wide")

# 2. Función de carga de datos (con caché)
@st.cache_data
def load_data(filepath):
    """
    Carga el dataset desde un archivo CSV.
    Realiza una limpieza básica si es necesario.
    """
    df = pd.read_csv(filepath)
    
    # Limpieza menor (eliminar filas donde la edad es nula para el promedio)
    # Hacemos una copia para evitar advertencias de SettingWithCopyWarning
    df_cleaned = df.copy()
    df_cleaned['age'] = pd.to_numeric(df_cleaned['age'], errors='coerce')
    
    # La columna 'finalWorth' parece estar en Millones de USD (ej: 211000 = 211B)
    # Convertimos a valor numérico real para los cálculos.
    df_cleaned['finalWorth_USD'] = df_cleaned['finalWorth'] * 1_000_000
    
    return df_cleaned

# --- Carga de Datos ---
# Asegúrate de que el archivo CSV esté en la misma carpeta que dashboard.py
# o proporciona la ruta completa.
DATA_FILE = "Billionaires Statistics Dataset.csv"
df = load_data(DATA_FILE)


# 3. Título Principal
st.title("📊 Dashboard de Estadísticas de Multimillonarios")
st.markdown("---")

# 4. Métricas Destacadas (KPIs)
st.header("Métricas Clave Globales")

# Calcular métricas
total_billionaires = len(df)
total_wealth = df['finalWorth_USD'].sum()
avg_wealth = df['finalWorth_USD'].mean()
avg_age = df['age'].dropna().mean()

# Formatear valores para mostrar
total_wealth_str = f"${total_wealth / 1_000_000_000_000:.2f} T"  # Trillones
avg_wealth_str = f"${avg_wealth / 1_000_000_000:.2f} B"     # Billones
avg_age_str = f"{avg_age:.1f} años"

# Mostrar métricas en columnas
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric(label="Total de Multimillonarios", value=total_billionaires)
with col2:
    st.metric(label="Riqueza Total Combinada (USD)", value=total_wealth_str)
with col3:
    st.metric(label="Riqueza Promedio (USD)", value=avg_wealth_str)
with col4:
    st.metric(label="Edad Promedio", value=avg_age_str)

st.markdown("---")

# 5. Gráficos
st.header("Análisis de Riqueza")

# Preparar datos para gráficos (Top 10)
# Usamos 'finalWorth' (los millones) para los ejes, ya que es más fácil de leer
top_10_countries = df.groupby('country')['finalWorth'].sum().nlargest(10).reset_index()
top_10_industries = df.groupby('industries')['finalWorth'].sum().nlargest(10).reset_index()
top_10_sources = df.groupby('source')['finalWorth'].sum().nlargest(10).reset_index()

# Organizar gráficos en 2 columnas
col_graf1, col_graf2 = st.columns(2)

with col_graf1:
    ### Gráfico 1: Riqueza por País (Top 10)
    fig1 = px.bar(
        top_10_countries,
        x='country',
        y='finalWorth',
        title='Top 10 Países por Riqueza Total',
        labels={'country': 'País', 'finalWorth': 'Riqueza (en Millones USD)'},
        color='country'
    )
    fig1.update_layout(xaxis_title="País", yaxis_title="Riqueza (Millones USD)")
    st.plotly_chart(fig1, use_container_width=True)

    ### Gráfico 3: Riqueza por Fuente (Top 10)
    fig3 = px.bar(
        top_10_sources,
        x='source',
        y='finalWorth',
        title='Top 10 Fuentes de Riqueza',
        labels={'source': 'Fuente', 'finalWorth': 'Riqueza (en Millones USD)'},
        color='source'
    )
    fig3.update_layout(xaxis_title="Fuente de Riqueza", yaxis_title="Riqueza (Millones USD)")
    st.plotly_chart(fig3, use_container_width=True)

with col_graf2:
    ### Gráfico 2: Riqueza por Industria (Top 10)
    fig2 = px.pie(
        top_10_industries,
        names='industries',
        values='finalWorth',
        title='Top 10 Industrias por Riqueza Total',
        labels={'industries': 'Industria', 'finalWorth': 'Riqueza (en Millones USD)'}
    )
    fig2.update_traces(textposition='inside', textinfo='percent+label')
    st.plotly_chart(fig2, use_container_width=True)

    ### Gráfico 4: Distribución de Edades
    fig4 = px.histogram(
        df.dropna(subset=['age']),
        x='age',
        nbins=40,
        title='Distribución de Edades de Multimillonarios',
        labels={'age': 'Edad', 'count': 'Cantidad'}
    )
    fig4.update_layout(xaxis_title="Edad", yaxis_title="Cantidad de Multimillonarios")
    st.plotly_chart(fig4, use_container_width=True)


st.markdown("---")

# 6. Tabla Final
st.header("Ranking Detallado de Multimillonarios")

# Seleccionar las primeras 12 columnas (índices 0 a 11)
cols_to_show = df.columns[0:12].tolist()

# Mover 'finalWorth' al final
if 'finalWorth' in cols_to_show:
    cols_to_show.remove('finalWorth')
    cols_to_show.append('finalWorth')

# Crear y ordenar el DataFrame para la tabla
df_table = df[cols_to_show].sort_values('finalWorth', ascending=False)

# Mostrar la tabla
st.dataframe(df_table)