import streamlit as st
import pandas as pd
import random

# ===== CONFIGURACIÓN =====
st.set_page_config(page_title="SATE", page_icon="🎓")
st.title("SATE - Sistema de Alerta Temprana Escolar")
st.write("**Ivette Ávila Flores y Verónica Isabel Sánchez Vázquez**")
st.write("Escuela: Ayuda a los maestros a detectar a tiempo a los alumnos en riesgo")

# ===== MEMORIA PARA QUE NO SE BORRE =====
if "muro" not in st.session_state:
    st.session_state.muro = [
        {"nombre": "Profe Juan", "emoji": "💡 Tengo una idea", "mensaje": "Vamos a hacer un club de Matemáticas para los alumnos en rojo"},
        {"nombre": "Mamá de Sofía", "emoji": "❤️ Quiero felicitar", "mensaje": "Sofía ya entrega todas sus tareas, ¡felicidades!"},
        {"nombre": "Ivette", "emoji": "😊 Feliz", "mensaje": "Nuestra app SATE ya está funcionando, ¡esperamos que les ayude!"},
    ]

if "reportes" not in st.session_state:
    st.session_state.reportes = [
        {"alumno": "María González", "fecha": "02/12/2026", "tipo": "Hablar con papás", "texto": "Hablé con su mamá, va a repasar Matemáticas 20 min al día."},
        {"alumno": "José Pérez", "fecha": "02/12/2026", "tipo": "Felicitación", "texto": "José mejoró mucho, ya entrega todas sus tareas."},
    ]

# ===== DATOS =====
nombres = ["María González", "José Pérez", "Ana López", "Luis Martínez", "Sofía Hernández",
"Carlos García", "Valentina Rodríguez", "Diego Sánchez", "Camila Ramírez", "Miguel Torres",
"Lucía Fernández", "Alejandro Díaz", "Daniela Morales", "Fernando Ruiz", "Paola Jiménez",
"Juan Herrera", "Andrea Mendoza", "Pablo Castro", "Elena Ortiz", "Ricardo Núñez"]

materias = ["Matemáticas", "Español", "Ciencias", "Historia", "Inglés"]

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
        motivo = f"Va mal por {materia_baja} y tiene {faltas} faltas"
        consejo = f"Repasar {materia_baja} 20 min al día y hablar con sus papás"
        riesgo = "🔴 ROJO - RIESGO ALTO"
    elif promedio < 7.5:
        motivo = f"Va regular, le cuesta {materia_baja}"
        consejo = f"Practicar más {materia_baja}, va bien en {materia_alta}"
        riesgo = "🟡 AMARILLO - CUIDADO"
    else:
        motivo = f"Va muy bien, su mejor materia es {materia_alta}"
        consejo = "Felicitarlo y seguir motivándolo"
        riesgo = "🟢 VERDE - VA BIEN"

    fila = {"Nombre": nombre, "Promedio": promedio, "Faltas": faltas,
            "Asistencia %": asistencia, "Tareas %": tareas, "Participación": participacion,
            "Materia más baja": materia_baja, "Materia más alta": materia_alta,
            "Por qué va así": motivo, "Consejo": consejo, "Riesgo": riesgo}
    for m in materias:
        fila[m] = califs[m]
    return fila

if "datos_fijos" not in st.session_state:
    st.session_state.datos_fijos = [crear_alumno(n) for n in nombres]

df_fijo = pd.DataFrame(st.session_state.datos_fijos)

def pintar(val):
    if "ROJO" in str(val):
        return "background
