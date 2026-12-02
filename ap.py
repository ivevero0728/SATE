import streamlit as st
import pandas as pd
import random

st.title("SATE - Sistema de Alerta Temprana Escolar")
st.write("**Ivette Ávila Flores y Verónica Isabel Sánchez Vázquez**")

nombres = ["María González", "José Pérez", "Ana López", "Luis Martínez", "Sofía Hernández",
"Carlos García", "Valentina Rodríguez", "Diego Sánchez", "Camila Ramírez", "Miguel Torres",
"Lucía Fernández", "Alejandro Díaz", "Daniela Morales", "Fernando Ruiz", "Paola Jiménez",
"Juan Herrera", "Andrea Mendoza", "Pablo Castro", "Elena Ortiz", "Ricardo Núñez"]

materias = ["Matemáticas", "Español", "Ciencias", "Historia", "Inglés"]

# Función para crear datos
def crear_alumno(nombre):
    califs = {m: round(random.uniform(5, 10), 1) for m in materias}
    promedio = round(sum(califs.values()) / len(califs), 1)
    faltas = random.randint(0, 10)
    asistencia = 100 - (faltas * 3)
    tareas = random.randint(50, 100)
    participacion = random.choice(["Baja", "Media", "Alta"])
    materia_baja = min(califs, key=califs.get)
    materia_alta = max(califs, key=califs.get)
    if promedio < 6 or faltas >= 6:
        motivo = f"Va mal por {materia_baja} y {faltas} faltas"
        consejo = f"Repasar {materia_baja} 20 min al día y hablar con sus papás"
        riesgo = "🔴 ROJO - RIESGO ALTO"
    elif promedio < 7.5:
        motivo = f"Va regular, le cuesta {materia_baja}"
        consejo = f"Practicar más {materia_baja}"
        riesgo = "🟡 AMARILLO - CUIDADO"
    else:
        motivo = f"Va muy bien, su mejor materia es {materia_alta}"
        consejo = "Felicitarlo y seguir motivándolo"
        riesgo = "🟢 VERDE - VA BIEN"
    fila = {"Nombre": nombre, "Promedio": promedio, "Faltas": faltas, "Asistencia %": asistencia,
            "Tareas %": tareas, "Participación": participacion, "Materia más baja": materia_baja,
            "Materia más alta": materia_alta, "Por qué va así": motivo, "Consejo": consejo, "Riesgo": riesgo}
    for m in materias:
        fila[m] = califs[m]
    return fila

# Datos que NO se mueven - datos oficiales
datos_fijos = [crear_alumno(n) for n in nombres]
df_fijo = pd.DataFrame(datos_fijos)

# 4 PESTAÑAS
tab1, tab2, tab3, tab4 = st.tabs(["🎮 SIMULADOR", "📊 DATOS REALES - NO SE MUEVEN", "📝 REPORTES DEL MAESTRO", "💬 MURO DE INTERACCIÓN"])

# ===== TAB 1 - SIMULADOR =====
with tab1:
    st.header("🎮 Simulador - Aquí SÍ puedes mover todo")
    st.write("Mueve las barritas y mira qué pasa con el alumno. ¡Es para practicar!")
    
    nombre_sim = st.selectbox("Elige un estudiante para simular", nombres)
    st.write(f"Simulando a: **{nombre_sim}**")
    
    cal_sim = st.slider("Calificación promedio", 5.0, 10.0, 7.0)
    faltas_sim = st.slider("Faltas", 0, 10, 2)
    tareas_sim = st.slider("Tareas entregadas %", 0, 100, 80)
    participacion_sim = st.selectbox("Participación", ["Baja", "Media", "Alta"])
    
    if st.button("Clasificar con IA"):
        if cal_sim < 6 or faltas_sim >= 6:
            st.error("🔴 ROJO - RIESGO ALTO")
            st.write(f"**¿Por qué?** Porque tiene calificación {cal_sim} y {faltas_sim} faltas")
            st.write("**Consejo:** Necesita repaso urgente y hablar con sus papás")
        elif cal_sim < 7.5:
            st.warning("🟡 AMARILLO - CUIDADO")
            st.write(f"**¿Por qué?** Va regular, calificación {cal_sim}")
            st.write("**Consejo:** Practicar 20 min al día")
        else:
            st.success("🟢 VERDE - VA BIEN")
            st.write("**¿Por qué?** Tiene buena calificación y pocas faltas")
            st.write("**Consejo:** Felicitarlo y seguir así")
