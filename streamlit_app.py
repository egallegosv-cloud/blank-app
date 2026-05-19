import streamlit as st
import pandas as pd

st.set_page_config(page_title="Transparencia 6to B", layout="wide")

# CAMBIA ESTOS LINKS
url_ingresos = "https://docs.google.com/spreadsheets/d/e/2PACX-1vTvFJUdUKbBgjqqP8YeYaM3m0mlWk286auFtWsny3Q0EVlpwD_Vt12OeVym6ub-pcihgsEhhxrhQJM_/pub?gid=0&single=true&output=csv"
url_gastos = "https://docs.google.com/spreadsheets/d/e/2PACX-1vTvFJUdUKbBgjqqP8YeYaM3m0mlWk286auFtWsny3Q0EVlpwD_Vt12OeVym6ub-pcihgsEhhxrhQJM_/pub?gid=1472636708&single=true&output=csv"

meses = ["may", "jun", "jul", "ago", "sep", "oct", "nov", "dic", "ene", "feb"]

# Leer datos
df_ingresos = pd.read_csv(url_ingresos)
df_gastos = pd.read_csv(url_gastos)

# Limpiar columnas
df_ingresos.columns = df_ingresos.columns.str.strip().str.lower()
df_gastos.columns = df_gastos.columns.str.strip().str.lower()

# Convertir meses a números
for mes in meses:
    if mes in df_ingresos.columns:
        df_ingresos[mes] = pd.to_numeric(df_ingresos[mes], errors="coerce").fillna(0)

    if mes in df_gastos.columns:
        df_gastos[mes] = pd.to_numeric(df_gastos[mes], errors="coerce").fillna(0)

# Quitar fila de TOTAL si existe
df_ingresos_limpio = df_ingresos[
    ~df_ingresos["nombres"].astype(str).str.lower().str.contains("total")
]

# Calcular ingresos por mes
ingresos_por_mes = df_ingresos_limpio[meses].sum()

# Calcular gastos por mes
gastos_por_mes = df_gastos[meses].sum()

# Balance mensual
balance = pd.DataFrame({
    "Mes": meses,
    "Ingresos": ingresos_por_mes.values,
    "Gastos": gastos_por_mes.values
})

balance["Saldo"] = balance["Ingresos"] - balance["Gastos"]

total_ingresos = balance["Ingresos"].sum()
total_gastos = balance["Gastos"].sum()
saldo_total = total_ingresos - total_gastos

# TÍTULO
st.title("📊 Transparencia Financiera - 9no B")
st.write("Control transparente de ingresos, egresos y saldo disponible.")

# PESTAÑAS
tab1, tab2, tab3 = st.tabs([
    "📉 Balance de Caja",
    "👨‍👩‍👧 Consulta por Estudiante",
    "📋 Detalle de Gastos"
])

# =========================
# PESTAÑA 1: BALANCE
# =========================
with tab1:
    st.subheader("Balance general de caja")

    col1, col2, col3 = st.columns(3)

    col1.metric("🟢 Total de Ingresos", f"${total_ingresos:.2f}")
    col2.metric("🔴 Total de Gastos", f"${total_gastos:.2f}")
    col3.metric("🔵 Saldo Disponible", f"${saldo_total:.2f}")

    st.subheader("Ingresos, gastos y saldo por mes")
    st.bar_chart(balance.set_index("Mes"))

    st.subheader("Tabla de balance mensual")
    st.dataframe(balance, use_container_width=True)

# =========================
# PESTAÑA 2: CONSULTA POR ESTUDIANTE
# =========================
with tab2:
    st.subheader("Consulta de aportes por estudiante")

    nombre_columna = "nombres"

    estudiante = st.selectbox(
        "Selecciona el nombre del estudiante:",
        df_ingresos[nombre_columna].dropna().unique()
    )

    datos_estudiante = df_ingresos[df_ingresos[nombre_columna] == estudiante]

    total_aportado = datos_estudiante[meses].sum(axis=1).values[0]

    st.metric("Total aportado hasta el momento", f"${total_aportado:.2f}")

    st.subheader("Detalle mensual del aporte")

    detalle_estudiante = pd.DataFrame({
        "Mes": meses,
        "Aporte": datos_estudiante[meses].values[0]
    })

    st.dataframe(detalle_estudiante, use_container_width=True)
    st.bar_chart(detalle_estudiante.set_index("Mes"))

# =========================
# PESTAÑA 3: DETALLE DE GASTOS
# =========================
with tab3:
    st.subheader("Detalle de gastos registrados")

    st.dataframe(df_gastos, use_container_width=True)

    st.subheader("Gastos por mes")

    gastos_tabla = pd.DataFrame({
        "Mes": meses,
        "Gastos": gastos_por_mes.values
    })

    st.dataframe(gastos_tabla, use_container_width=True)
    st.bar_chart(gastos_tabla.set_index("Mes"))

st.info("Reporte presentado para garantizar transparencia en el manejo de ingresos y egresos del curso.")