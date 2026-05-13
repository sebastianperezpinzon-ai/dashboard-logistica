import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------------------------------------------------
# CONFIGURACIÓN DE LA PÁGINA
# ---------------------------------------------------------
st.set_page_config(layout="wide", page_title="Dashboard Logística Académica Bogotá")

st.markdown("""
<style>
    .main-header {
        font-size: 36px;
        color: #2E5A88; /* Azul Institucional */
        text-align: center;
        font-weight: bold;
        margin-bottom: 20px;
    }
    .metric-card {
        background-color: #f0f2f6;
        border-radius: 10px;
        padding: 15px;
        border: 1px solid #d1d8e0;
    }
</style>
""", unsafe_allow_html=True)

st.markdown('<p class="main-header">Supervisión de Operaciones - Logística & Audiovisuales</p>', unsafe_allow_html=True)

# ---------------------------------------------------------
# EXTRACCIÓN DE DATOS DE IMÁGENES (HARDCODED)
# ---------------------------------------------------------

# Nota para el investigador/desarrollador: Los totales entre imágenes
# presentan discrepancias operativas normales (1470, 1469, 1364).
# Usaremos los datos tal cual aparecen en cada tabla visualizada.

# -- Datos de Imagen 0: Registro OTs (Estado) --
total_ots_operativas = 1470 # Gran Total según resumen operacional

data_estado = {
    'Estado': ['Finalizadas', 'Cancelado', 'En proceso'],
    'Cantidad': [1457, 5, 8],
    'Porcentaje': [99.1, 0.3, 0.5]
}
df_estado = pd.DataFrame(data_estado)

# -- Datos de Imagen 1: Clasificación OTs (Tipo Tarea) --
data_clasificacion = {
    'Clasificación': ['VIDEO', 'AUDIO', 'CAMARA', 'SOPORTE AV', 'INFRAESTRUCTURA', 'MOBILIARIO', 'PREVENTIVO'],
    'Cantidad': [1090, 246, 17, 15, 41, 14, 46],
    'Porcentaje': [74.2, 16.7, 1.2, 1.0, 2.8, 1.0, 3.1]
}
df_clasificacion = pd.DataFrame(data_clasificacion)
# Ordenamos descendente para mejor visualización
df_clasificacion = df_clasificacion.sort_values(by='Cantidad', ascending=False)

# -- Datos de Imagen 2: Estadísticas por Técnico (Desempeño) --
# Nota: Usamos nombres cortos para los gráficos, pero mantenemos los datos.
data_tecnico = {
    'Técnico (Abrev)': ['L. LOTTA PAREJA', 'B. RODRIGUEZ C.', 'J. ROA CALVO', 'H. DAZA PINZON'],
    'Cantidad': [465, 477, 126, 296],
    'Porcentaje': [34.1, 35.0, 9.2, 21.7]
}
df_tecnico = pd.DataFrame(data_tecnico)


# ---------------------------------------------------------
# FILA 1: MÉTRICAS Y DESEMPEÑO POR TÉCNICO
# ---------------------------------------------------------
col1_1, col1_2 = st.columns([1, 2])

with col1_1:
    st.subheader("Métrica Global")
    with st.container():
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric(label="Total OTs Operativas (Snapshot)", value=f"{total_ots_operativas:,}")
        
        # Calculamos cumplimiento global basándonos en la Imagen 0
        finalizadas = df_estado[df_estado['Estado'] == 'Finalizadas']['Cantidad'].values[0]
        porcentaje_cumplimiento = (finalizadas / total_ots_operativas) * 100
        
        st.metric(label="Índice de Cumplimiento", value=f"{porcentaje_cumplimiento:.1f}%", help="Porcentaje de tareas Finalizadas vs Total OTs")
        st.markdown('</div>', unsafe_allow_html=True)
        st.caption("Datos extraídos visualmente de capturas de pantalla proporcionadas.")

with col1_2:
    st.subheader("Desempeño por Técnico (%)")
    # Gráfico de barras para el desempeño técnico (porcentaje de participación)
    fig_tech = px.bar(df_tecnico, 
                      x='Técnico (Abrev)', 
                      y='Porcentaje', 
                      title="Participación de Técnicos en el Total de Asignaciones",
                      text='Porcentaje',
                      color='Técnico (Abrev)',
                      labels={'Porcentaje': '% de Participación'}
                      )
    fig_tech.update_traces(texttemplate='%{text:.1f}%', textposition='outside')
    st.plotly_chart(fig_tech, use_container_width=True)


# ---------------------------------------------------------
# FILA 2: ESTADO DE LA OPERACIÓN Y CLASIFICACIÓN
# ---------------------------------------------------------
st.markdown("---")
col2_1, col2_2 = st.columns([1.5, 2])

with col2_1:
    st.subheader("Estado de la Operación")
    # Gráfico de pastel para los estados (Basado en Imagen 0)
    fig_estado = px.pie(df_estado, 
                        values='Cantidad', 
                        names='Estado', 
                        title="Distribución Operacional de OTs",
                        hole=0.4, # Gráfico tipo dona
                        color_discrete_sequence=['#2E8B57', '#DC143C', '#FFD700'] # Verde, Rojo, Amarillo
                        )
    # Mejoramos la leyenda para mostrar porcentajes
    fig_estado.update_traces(textinfo='percent+label')
    st.plotly_chart(fig_estado, use_container_width=True)

with col2_2:
    st.subheader("Clasificación OTs (Volumen por Tipo)")
    # Gráfico de barras horizontal para categorías (Basado en Imagen 1)
    fig_class = px.bar(df_clasificacion, 
                       x='Cantidad', 
                       y='Clasificación', 
                       orientation='h',
                       title="Volumen de Tareas por Clasificación de Equipos",
                       text='Cantidad',
                       color='Clasificación'
                       )
    st.plotly_chart(fig_class, use_container_width=True)

# ---------------------------------------------------------
# PIE DE PÁGINA
# ---------------------------------------------------------
st.markdown("---")
st.caption("Institución de Educación Superior - Sede Bogotá | Gema de IA Académica")