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
        return "background-color: #ffcccc; color: red; font-weight: bold"
    elif "AMARILLO" in str(val):
        return "background-color: #fff3b0; color: #b58900; font-weight: bold"
    else:
        return "background-color: #c8f7c5; color: green; font-weight: bold"

# ===== 5 PESTAÑAS =====
tab1, tab2, tab3, tab4, tab5 = st.tabs(["🎮 SIMULADOR", "📊 DATOS REALES", "📝 REPORTES", "💬 MURO", "🤖 ASISTENTE SATE"])

# ===== TAB 1 - SIMULADOR =====
with tab1:
    st.header("🎮 Simulador - Aquí SÍ puedes mover todo")
    st.write("Mueve las barritas y mira qué pasa. Es para practicar sin dañar los datos reales.")
    nombre_sim = st.selectbox("Elige un estudiante para simular", nombres)
    st.write(f"Simulando a: **{nombre_sim}**")
    cal_sim = st.slider("Calificación promedio", 5.0, 10.0, 7.0)
    faltas_sim = st.slider("Faltas", 0, 10, 2)
    tareas_sim = st.slider("Tareas entregadas %", 0, 100, 80)
    participacion_sim = st.selectbox("Participación", ["Baja", "Media", "Alta"])
    if st.button("Clasificar con IA"):
        if cal_sim < 6 or faltas_sim >= 6:
            st.error("🔴 ROJO - RIESGO ALTO")
            st.write(f"**¿Por qué va mal?** Porque tiene calificación {cal_sim} y {faltas_sim} faltas.")
            st.write(f"**Tareas:** Entrega solo el {tareas_sim}%")
            st.write(f"**Participación:** {participacion_sim}")
            st.write("**💡 Consejo:** Necesita repaso urgente y hablar con sus papás.")
        elif cal_sim < 7.5:
            st.warning("🟡 AMARILLO - CUIDADO")
            st.write(f"**¿Por qué?** Va regular, calificación {cal_sim}")
            st.write("**💡 Consejo:** Practicar 20 min al día.")
        else:
            st.success("🟢 VERDE - VA BIEN")
            st.write("**¿Por qué?** Tiene buena calificación y pocas faltas.")
            st.write("**💡 Consejo:** Felicitarlo y seguir así.")

# ===== TAB 2 - DATOS REALES =====
with tab2:
    st.header("📊 Datos Reales - NO se pueden mover")
    st.warning("⚠️ Estos datos son solo para ver. Nadie los puede cambiar aquí.")
    grado_se = st.selectbox("Grado", ["Primero", "Tercero", "Quinto"])
    grupo_se = st.selectbox("Grupo", ["A", "B", "C", "D"])
    st.subheader(f"Todos los de {grado_se} {grupo_se} - 20 estudiantes")
    rojos = len(df_fijo[df_fijo["Riesgo"].str.contains("ROJO")])
    amarillos = len(df_fijo[df_fijo["Riesgo"].str.contains("AMARILLO")])
    verdes = len(df_fijo[df_fijo["Riesgo"].str.contains("VERDE")])
    c1, c2, c3 = st.columns(3)
    c1.metric("🔴 En riesgo", rojos)
    c2.metric("🟡 Cuidado", amarillos)
    c3.metric("🟢 Van bien", verdes)
    st.dataframe(df_fijo.style.map(pintar, subset=["Riesgo"]), use_container_width=True)
    st.divider()
    st.subheader("🔍 Ver detalle completo de un estudiante")
    alumno = st.selectbox("Elige un estudiante", df_fijo["Nombre"])
    info = df_fijo[df_fijo["Nombre"] == alumno].iloc[0]
    if "ROJO" in info["Riesgo"]:
        st.error(f"## {info['Nombre']} - {info['Riesgo']}")
    elif "AMARILLO" in info["Riesgo"]:
        st.warning(f"## {info['Nombre']} - {info['Riesgo']}")
    else:
        st.success(f"## {info['Nombre']} - {info['Riesgo']}")
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Promedio", info["Promedio"])
    col2.metric("Faltas", info["Faltas"])
    col3.metric("Asistencia", f"{info['Asistencia %']}%")
    col4.metric("Tareas", f"{info['Tareas %']}%")
    st.write(f"**📌 Participación:** {info['Participación']}")
    st.write(f"**📌 Materia donde va mejor:** {info['Materia más alta']}")
    st.write(f"**📌 Materia donde va peor:** {info['Materia más baja']}")
    st.write(f"**📌 ¿Por qué va así?** {info['Por qué va así']}")
    st.write(f"**💡 Consejo para ayudarlo:** {info['Consejo']}")
    st.write("**📚 Calificaciones por materia:**")
    for m in materias:
        nota = info[m]
        emoji = "🔴 Necesita ayuda" if nota < 6 else "🟡 Puede mejorar" if nota < 7.5 else "🟢 Va bien"
        st.write(f"- {m}: **{nota} {emoji}**")

# ===== TAB 3 - REPORTES =====
with tab3:
    st.header("📝 Reportes del Maestro")
    st.write("Aquí el maestro escribe lo que pasó con el alumno. Ya no se borra mientras uses la página.")
    alumno_rep = st.selectbox("¿De qué estudiante es el reporte?", nombres)
    fecha = st.date_input("Fecha del reporte")
    tipo = st.selectbox("Tipo de reporte", ["Buena conducta", "Baja calificación", "Muchas faltas", "Hablar con papás", "Felicitación", "Otro"])
    reporte = st.text_area("Escribe tu reporte aquí", placeholder="Ej: Hablé con la mamá de María, va a repasar Matemáticas en casa...")
    if st.button("Guardar reporte"):
        if reporte:
            st.session_state.reportes.append({"alumno": alumno_rep, "fecha": str(fecha), "tipo": tipo, "texto": reporte})
            st.success(f"✅ Reporte guardado para {alumno_rep}")
        else:
            st.warning("Escribe algo primero para guardarlo")
    st.divider()
    st.subheader(f"📌 Todos los reportes guardados ({len(st.session_state.reportes)})")
    if len(st.session_state.reportes) == 0:
        st.info("Aún no hay reportes. Escribe el primero arriba.")
    else:
        for r in st.session_state.reportes:
            st.warning(f"**{r['alumno']} - {r['tipo']} - {r['fecha']}**

{r['texto']}")

# ===== TAB 4 - MURO =====
with tab4:
    st.header("💬 Muro de Interacción")
    st.write("Aquí todos pueden dejar un mensaje, una idea o una duda. ¡Como un Facebook de la escuela!")
    tu_nombre = st.text_input("Tu nombre", placeholder="Ej: Profe Juan / María")
    tu_mensaje = st.text_area("¿Qué quieres decir?", placeholder="Ej: Hoy María mejoró mucho en Matemáticas...")
    emoji = st.selectbox("¿Cómo te sientes?", ["😊 Feliz", "😟 Preocupado", "💡 Tengo una idea", "❤️ Quiero felicitar", "🙏 Necesito ayuda"])
    if st.button("Publicar en el muro"):
        if tu_nombre and tu_mensaje:
            st.session_state.muro.append({"nombre": tu_nombre, "mensaje": tu_mensaje, "emoji": emoji})
            st.success("✅ ¡Publicado!")
        else:
            st.warning("Pon tu nombre y tu mensaje")
    st.divider()
    st.subheader(f"📌 Todos los mensajes ({len(st.session_state.muro)})")
    for m in st.session_state.muro:
        st.info(f"**{m['nombre']}** - {m['emoji']}

{m['mensaje']}")

# ===== TAB 5 - ASISTENTE SATE =====
with tab5:
    st.header("🤖 Asistente SATE Virtual")
    st.write("¡Hola! Soy tu asistente de apoyo escolar. Hazme preguntas rápidas sobre el grupo o un alumno.")
    preguntas_comunes = [
        "¿Cuántos alumnos hay en riesgo alto?",
        "¿Qué alumnos requieren apoyo urgente?",
        "Dame un resumen general del grupo",
        "¿Qué consejo le damos al grupo en general?"
    ]
    seleccion_preg = st.selectbox("Selecciona una pregunta para el asistente:", preguntas_comunes)
    if st.button("Preguntar al Asistente"):
        if seleccion_preg == "¿Cuántos alumnos hay en riesgo alto?":
            st.write(f"🤖 **Asistente SATE:** Actualmente hay **{rojos}** alumnos en semáforo rojo (Riesgo Alto). Debemos actuar pronto con ellos.")
        elif seleccion_preg == "¿Qué alumnos requieren apoyo urgente?":
            alumnos_rojos = df_fijo[df_fijo['Riesgo'].str.contains('ROJO')]['Nombre'].tolist()
            st.write(f"🤖 **Asistente SATE:** Los estudiantes en rojo que requieren atención prioritaria son: **{', '.join(alumnos_rojos)}**.")
        elif seleccion_preg == "Dame un resumen general del grupo":
            promedio_grupo = round(df_fijo['Promedio'].mean(), 1)
            st.write(f"🤖 **Asistente SATE:** El promedio general de la clase es de **{promedio_grupo}**. Tenemos {rojos} alumnos en Rojo, {amarillos} en Amarillo y {verdes} en Verde.")
        elif seleccion_preg == "¿Qué consejo le damos al grupo en general?":
            st.write("🤖 **Asistente SATE:** Te sugiero reforzar el área de matemáticas o español, realizar círculos de lectura semanales y agendar entrevistas breves con los padres de los alumnos con más de 5 faltas.")
