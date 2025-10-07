
import streamlit as st
import pandas as pd
import numpy as np
import datetime

# --- CONFIGURACIÓN DE LA PÁGINA ---
st.set_page_config(
    page_title="Dashboard de Ventas",
    page_icon="📊",
    layout="wide"
)

# --- FUNCIÓN PARA CREAR DATOS DE EJEMPLO ---
@st.cache_data
def load_data():
    fechas = pd.date_range(start="2023-01-01", end="2023-12-31")
    data = pd.DataFrame({
        "Fecha": np.random.choice(fechas, 500),
        "Categoria": np.random.choice(["Electrónica", "Ropa", "Hogar", "Libros"], 500),
        "Producto": np.random.choice(["Laptop", "Camiseta", "Silla", "Novela", "Teléfono", "Pantalón", "Mesa", "Ciencia Ficción"], 500),
        "Cantidad": np.random.randint(1, 10, 500),
        "Precio_Unitario": np.round(np.random.uniform(10.0, 500.0, 500), 2)
    })
    data["Total_Venta"] = data["Cantidad"] * data["Precio_Unitario"]
    data["Mes"] = data["Fecha"].dt.to_period("M").astype(str)
    return data

# --- CARGAR LOS DATOS ---
datos = load_data()

# --- TÍTULO Y DESCRIPCIÓN ---
st.title("📊 Dashboard de Ventas (con Entorno Virtual)")
st.markdown("Este dashboard se está ejecutando usando las librerías de un entorno virtual aislado.")
st.markdown("---")

# --- BARRA LATERAL CON FILTROS ---
st.sidebar.header("Filtros")
categorias = ["Todas"] + sorted(datos["Categoria"].unique())
categoria_seleccionada = st.sidebar.selectbox("Selecciona una Categoría:", options=categorias)

# --- FILTRADO DE DATOS ---
datos_filtrados = datos if categoria_seleccionada == "Todas" else datos[datos["Categoria"] == categoria_seleccionada]

# --- MÉTRICAS PRINCIPALES (KPIs) ---
st.header("Métricas Clave")
col1, col2 = st.columns(2)
with col1:
    st.metric("💰 Total de Ventas", f"${datos_filtrados['Total_Venta'].sum():,.2f}")
with col2:
    st.metric("📦 Número de Pedidos", f"{len(datos_filtrados)}")

st.markdown("---")

# --- GRÁFICOS ---
st.header("Visualizaciones")
st.subheader("Ventas Totales por Mes")
ventas_por_mes = datos_filtrados.groupby("Mes")["Total_Venta"].sum().reset_index()
st.line_chart(ventas_por_mes, x="Mes", y="Total_Venta")

st.subheader("Ventas por Categoría")
st.bar_chart(datos_filtrados.groupby("Categoria")["Total_Venta"].sum().sort_values(ascending=False))

st.markdown("---")

# --- TABLA DE DATOS ---
st.header("Datos Detallados")
st.dataframe(datos_filtrados.reset_index(drop=True))
