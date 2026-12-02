import streamlit as st

from analisis import contar_preferencias


st.title("DataVoz")
st.caption("Demostración con encuestas sintéticas")

region = st.selectbox("Región", ["Metropolitana", "Biobío", "Valparaíso"])
tramo = st.selectbox("Tramo de edad", ["25–29", "40–44"])

resultados = contar_preferencias(region, tramo)

if resultados:
    filas = [
        {"Preferencia": preferencia, "Respuestas": total}
        for preferencia, total in resultados
    ]
    st.bar_chart(filas, x="Preferencia", y="Respuestas")
    st.table(filas)
else:
    st.info("No hay respuestas para la región y el tramo seleccionados.")
