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
nombres
