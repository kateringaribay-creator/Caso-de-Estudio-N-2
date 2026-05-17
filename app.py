import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# =========================
# 🧠 POO - CLASE ANALIZADOR
# =========================
class DataAnalyzer:
    def __init__(self, df):
        self.df = df

    def numeric_vars(self):
        return self.df.select_dtypes(include=np.number).columns.tolist()

    def categorical_vars(self):
        return self.df.select_dtypes(include="object").columns.tolist()

    def missing_values(self):
        return self.df.isnull().sum()

    def describe(self):
        return self.df.describe()


# =========================
# CONFIGURACIÓN APP
# =========================
st.set_page_config(page_title="Telco Churn EDA", layout="wide")

st.sidebar.title("📊 Menú")
menu = st.sidebar.radio("Ir a:", ["Home", "Carga de datos", "EDA", "Conclusiones"])


df = None

# =========================
# HOME
# =========================
if menu == "Home":
    st.title("📌 Proyecto EDA - Telco Customer Churn")

    st.write("""
    Esta aplicación realiza un Análisis Exploratorio de Datos (EDA)
    para identificar patrones asociados a la fuga de clientes (Churn).
    """)

    st.subheader("👤 Datos del autor")
    st.write("Nombre: KATERIN DELFINA GARIBAY FERNANDEZ")
    st.write("Curso: Python for Analytics")
    st.write("Año: 2026")

    st.subheader("🛠 Tecnologías")
    st.write("Python, Pandas, Streamlit, Matplotlib, Seaborn")


# =========================
# CARGA DE DATOS
# =========================
elif menu == "Carga de datos":

    st.title("📂 Carga del dataset")

    file = st.file_uploader("Sube el archivo CSV (TelcoCustomerChurn.csv)", type="csv")

    if file is not None:
        df = pd.read_csv(file)
        st.session_state["df"] = df

        st.success("Dataset cargado correctamente ✅")

        st.write("📌 Vista previa:")
        st.dataframe(df.head())

        st.write("📐 Dimensiones:")
        st.write(df.shape)

    else:
        st.info("Sube el archivo para comenzar")


# =========================
# EDA
# =========================
elif menu == "EDA":

    st.title("📊 Análisis Exploratorio de Datos")

    if "df" not in st.session_state:
        st.warning("Primero carga el dataset ⚠️")

    else:
        df = st.session_state["df"]
        analyzer = DataAnalyzer(df)

        tab1, tab2, tab3, tab4, tab5 = st.tabs([
            "Info general",
            "Variables",
            "Estadísticas",
            "Missing values",
            "Análisis Churn"
        ])

        # =========================
        # ÍTEM 1
        # =========================
        with tab1:
            st.subheader("Información general")

            buffer = df.info(buf=None)
            st.text(df.info())

            st.write(df.dtypes)
            st.write(df.isnull().sum())

        # =========================
        # ÍTEM 2
        # =========================
        with tab2:
            st.subheader("Clasificación de variables")

            st.write("🔢 Numéricas:", analyzer.numeric_vars())
            st.write("🔤 Categóricas:", analyzer.categorical_vars())

        # =========================
        # ÍTEM 3
        # =========================
        with tab3:
            st.subheader("Estadísticas descriptivas")
            st.dataframe(df.describe())

        # =========================
        # ÍTEM 4
        # =========================
        with tab4:
            st.subheader("Valores faltantes")

            miss = df.isnull().sum()
            st.bar_chart(miss)

        # =========================
        # ÍTEM 5 - 10 (EDA PRINCIPAL)
        # =========================
        with tab5:
            st.subheader("Análisis de Churn")

            # 🔥 ITEM 9: filtro dinámico
            col = st.selectbox("Selecciona una variable", df.columns)

            st.write("📊 Distribución:")
            st.bar_chart(df[col].value_counts())

            # 🔥 ITEM 7: num vs churn
            if "MonthlyCharges" in df.columns and "Churn" in df.columns:
                st.write("📌 MonthlyCharges vs Churn")

                fig, ax = plt.subplots()
                sns.boxplot(data=df, x="Churn", y="MonthlyCharges", ax=ax)
                st.pyplot(fig)

            # 🔥 ITEM 8: categórico vs churn
            if "Contract" in df.columns:
                st.write("📌 Contract vs Churn")

                fig, ax = plt.subplots()
                sns.countplot(data=df, x="Contract", hue="Churn", ax=ax)
                plt.xticks(rotation=45)
                st.pyplot(fig)


# =========================
# CONCLUSIONES
# =========================
elif menu == "Conclusiones":

    st.title("📌 Conclusiones")

    st.write("""
    1. Los clientes con contratos mensuales presentan mayor churn.
    2. A mayor cargo mensual, mayor probabilidad de fuga.
    3. Menor tiempo de permanencia está asociado a abandono.
    4. El tipo de servicio influye en la retención del cliente.
    5. El churn puede reducirse mejorando soporte y contratos largos.
    """)