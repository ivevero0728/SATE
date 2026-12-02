import streamlit as st
import pandas as pd
import numpy as np
import pickle

st.set_page_config(page_title="Clasifica Estudios", page_icon="🎓", layout="wide")
st.title("🎓 Clasifica Estudios")
st.caption("12 Salones | 200 alumnos | Con Machine Learning")

with open("modelo_riesgo.pkl", "rb") as f:
    modelo = pickle.load(f)

@st.cache_data
def crear_alumnos():
    np.random.seed(42)
    lista = []
    grados = ["Primero", "Tercero", "Quinto"]
    grupos = ["A", "B", "C", "D"]
    num = 1
    for grado in grados:
        for grupo in grupos:
            for i in range(1, 21):
                lista.append({
                    "nombre": f"Alumno {num}",
                    "grado": grado,
                    "grupo": grupo,
                    "calificacion": round(np.random.uniform(4, 10), 1),
                    "asistencia": int(np.random.randint(50, 101)),
                    "tareas": int(np.random.randint(40, 101)),
                    "faltas": int(np.random.randint(0, 15))
                })
                num += 1
    return pd.DataFrame(lista)

datos = crear_alumnos()
c1, c2 = st.columns(2)
with c1:
    grado_sel = st.selectbox("Grado", ["Primero", "Tercero", "Quinto"])
with c2:
    grupo_sel = st.selectbox("Grupo", ["A", "B", "C", "D"])

filtrados = datos[(datos["grado"] == grado_sel) & (datos["grupo"] == grupo_sel)]
st.info(f"{grado_sel} {grupo_sel} - Tiene {len(filtrados)} alumnos")

alumno_nombre = st.selectbox("Elige al alumno", filtrados["nombre"].tolist())
alumno = filtrados[filtrados["nombre"] == alumno_nombre].iloc[0]
st.write(f"Calificación: {alumno['calificacion']} | Asistencia: {alumno['asistencia']}% | Tareas: {alumno['tareas']}% | Faltas: {alumno['faltas']}")

if st.button("Clasificar con IA"):
    entrada = [[alumno["calificacion"], alumno["asistencia"], alumno["tareas"], alumno["faltas"]]]
    resultado = modelo.predict(entrada)[0]
    if resultado == 2:
        st.error("🔴 ROJO - RIESGO ALTO")
    elif resultado == 1:
        st.warning("🟡 AMARILLO - RIESGO MEDIO")
    else:
        st.success("🟢 VERDE - SIN RIESGO")

st.subheader(f"Todos los de {grado_sel} {grupo_sel}")
