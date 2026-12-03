import streamlit as st
import pandas as pd
import random

st.set_page_config(page_title="SATE", page_icon="🎓")
st.title("SATE - Sistema de Alerta Temprana Escolar")
st.write("**Ivette Avila Flores y Veronica Isabel Sanchez Vazquez**")
st.write("Ayuda a los maestros a detectar a tiempo a los alumnos en riesgo")

# ===== MEMORIA =====
if "muro" not in st.session_state:
    st.session_state.muro = [
        {"nombre": "Profe Juan", "emoji": "Tengo una idea", "mensaje": "Vamos a hacer un club de Matematicas para los alumnos en rojo"},
        {"nombre": "Mama de Sofia", "emoji": "Quiero felicitar", "mensaje": "Sofia ya entrega todas sus tareas, felicidades!"},
        {"nombre": "Ivette", "emoji": "Feliz", "mensaje": "Nuestra app SATE ya esta funcionando, esperamos que les ayude!"},
    ]
if "reportes" not in st.session_state:
    st.session_state.reportes = [
        {"alumno": "Maria Gonzalez", "fecha": "02/12/2026", "tipo": "Hablar con papas", "texto": "Hable con su mama, va a repasar Matematicas 20 min al dia."},
        {"alumno": "Jose Perez", "fecha": "02/12/2026", "tipo": "Felicitacion", "texto": "Jose mejoro mucho, ya entrega todas sus tareas."},
    ]
if "chat" not in st.session_state:
    st.session_state.chat = [
        {"quien": "Asistente", "texto": "Hola! Soy el Asistente SATE. Preguntame por un alumno, por los de rojo, por la materia mas dificil, o por un consejo."}
    ]

# ===== DATOS =====
nombres = ["Maria Gonzalez", "Jose Perez", "Ana Lopez", "Luis Martinez", "Sofia Hernandez",
"Carlos Garcia", "Valentina Rodriguez", "Diego Sanchez", "Camila Ramirez", "Miguel Torres",
"Lucia Fernandez", "Alejandro Diaz", "Daniela Morales", "Fernando Ruiz", "Paola Jimenez",
"Juan Herrera", "Andrea Mendoza", "Pablo Castro", "Elena Ortiz", "Ricardo Nunez"]
materias = ["Matematicas", "Espanol", "Ciencias", "Historia", "Ingles"]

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
        consejo = f"Repasar {materia_baja} 20 min al dia y hablar con sus papas"
        riesgo = "ROJO - RIESGO ALTO"
    elif promedio < 7.5:
        motivo = f"Va regular, le cuesta {materia_baja}"
        consejo = f"Practicar mas {materia_baja}, va bien en {materia_alta}"
        riesgo = "AMARILLO - CUIDADO"
    else:
        motivo = f"Va muy bien, su mejor materia es {materia_alta}"
        consejo = "Felicitarlo y seguir motivandolo"
        riesgo = "VERDE - VA BIEN"
    fila = {"Nombre": nombre, "Promedio": promedio, "Faltas": faltas,
            "Asistencia %": asistencia, "Tareas %": tareas, "Participacion": participacion,
            "Materia mas baja": materia_baja, "Materia mas alta": materia_alta,
            "Por que va asi": motivo, "Consejo": consejo, "Riesgo": riesgo}
    for m in materias:
        fila[m] = califs[m]
    return fila

if "datos_fijos" not in st.session_state:
    st.session_state.datos_fijos = [crear_alumno(n) for n in nombres]
df_fijo = pd.DataFrame(st.session_state.datos_fijos)
rojos = len(df_fijo[df_fijo["Riesgo"].str.contains("ROJO")])
amarillos = len(df_fijo[df_fijo["Riesgo"].str.contains("AMARILLO")])
verdes = len(df_fijo[df_fijo["Riesgo"].str.contains("VERDE")])

# ===== FUNCION DEL ASISTENTE - AQUI ESTA LA MAGIA =====
def responder_asistente(pregunta):
    p = pregunta.lower()
    # 1. Buscar un alumno por nombre
    for nombre in nombres:
        primer_nombre = nombre.split()[0].lower()
        if primer_nombre in p or nombre.lower() in p:
            info = df_fijo[df_fijo["Nombre"] == nombre].iloc[0]
            return f"**{nombre}** va asi: Promedio {info['Promedio']}, Faltas {info['Faltas']}, Tareas {info['Tareas %']}%, Riesgo: {info['Riesgo']}. Su materia mas baja es {info['Materia mas baja']} y la mas alta es {info['Materia mas alta']}. Por que? {info['Por que va asi']}. Consejo: {info['Consejo']}"
    # 2. Cuantos en rojo / amarillo / verde
    if "rojo" in p or "riesgo" in p or "urgente" in p or "apoyo" in p:
        lista = df_fijo[df_fijo["Riesgo"].str.contains("ROJO")]["Nombre"].tolist()
        return f"Hay **{rojos}** alumnos en ROJO. Son: {', '.join(lista)}. Ellos necesitan apoyo urgente, hablar con sus papas y repaso."
    if "amarillo" in p or "cuidado" in p:
        lista = df_fijo[df_fijo["Riesgo"].str.contains("AMARILLO")]["Nombre"].tolist()
        return f"Hay **{amarillos}** en AMARILLO. Son: {', '.join(lista)}. Van regular, hay que ayudarlos antes de que bajen a rojo."
    if "verde" in p or "bien" in p or "mejores" in p or "felicitar" in p:
        lista = df_fijo[df_fijo["Riesgo"].str.contains("VERDE")]["Nombre"].tolist()
        return f"Hay **{verdes}** en VERDE, van muy bien. Son: {', '.join(lista)}. Hay que felicitarlos!"
    # 3. Materia mas dificil
    if "materia" in p or "dificil" in p or "cuesta" in p or "peor" in p:
        proms = {m: round(df_fijo[m].mean(), 1) for m in materias}
        peor = min(proms, key=proms.get)
        mejor = max(proms, key=proms.get)
        return f"La materia que mas les cuesta es **{peor}** con promedio {proms[peor]}. La que mejor les va es **{mejor}** con {proms[mejor]}. Te sugiero hacer un club de {peor}."
    # 4. Faltas / asistencia
    if "falta" in p or "asistencia" in p or "viene" in p:
        top = df_fijo.sort_values("Faltas", ascending=False).head(3)
        txt = ", ".join([f"{r['Nombre']} con {r['Faltas']} faltas" for _, r in top.iterrows()])
        return f"Los que mas faltan son: {txt}. Habla con sus papas para ver por que faltan tanto."
    # 5. Tareas
    if "tarea" in p or "entrega" in p:
        top = df_fijo.sort_values("Tareas %").head(3)
        txt = ", ".join([f"{r['Nombre']} entrega solo {r['Tareas %']}%" for _, r in top.iterrows()])
        return f"Los que menos entregan tareas son: {txt}. Puedes ponerles un recordatorio o una tabla de tareas."
    # 6. Resumen / promedio general
    if "resumen" in p or "general" in p or "grupo" in p or "clase" in p:
        prom = round(df_fijo["Promedio"].mean(), 1)
        return f"Resumen del grupo: Promedio general **{prom}**. Tenemos {rojos} en Rojo, {amarillos} en Amarillo y {verdes} en Verde. En general el grupo va regular, hay que reforzar."
    # 7. Consejo
    if "consejo" in p or "que hago" in p or "ayudar" in p or "que hacemos" in p:
        return "Mi consejo: 1) Haz un club de Matematicas para los de rojo. 2) Felicita a los de verde para motivarlos. 3) Habla 5 min con los papas de los que faltan mucho. 4) Pon tareas cortas todos los dias."
    # 8. Saludo
    if "hola" in p or "quien eres" in p or "como te llamas" in p:
        return "Hola! Soy el Asistente SATE, te ayudo a entender como va tu grupo. Preguntame por un alumno, por los de rojo, o por un consejo."
    return "No entendi muy bien. Puedes preguntarme asi: 'Como va Maria?', 'Quienes estan en rojo?', 'Cual es la materia mas dificil?', 'Quien falta mucho?', 'Dame un consejo', 'Dame un resumen'."

# ===== 5 PESTANAS =====
tab1, tab2, tab3, tab4, tab5 = st.tabs(["SIMULADOR", "DATOS REALES", "REPORTES", "MURO", "ASISTENTE SATE"])

with tab1:
    st.header("Simulador - Aqui SI puedes mover todo")
    nombre_sim = st.selectbox("Elige un estudiante para simular", nombres)
    st.write(f"Simulando a: **{nombre_sim}**")
    cal_sim = st.slider("Calificacion promedio", 5.0, 10.0, 7.0)
    faltas_sim = st.slider("Faltas", 0, 10, 2)
    tareas_sim = st.slider("Tareas entregadas %", 0, 100, 80)
    participacion_sim = st.selectbox("Participacion", ["Baja", "Media", "Alta"])
    if st.button("Clasificar con IA"):
        if cal_sim < 6 or faltas_sim >= 6:
            st.error("ROJO - RIESGO ALTO")
            st.write(f"Por que? Tiene {cal_sim} y {faltas_sim} faltas. Tareas {tareas_sim}%. Participacion {participacion_sim}. Consejo: Repaso urgente y hablar con papas.")
        elif cal_sim < 7.5:
            st.warning("AMARILLO - CUIDADO")
            st.write(f"Por que? Va regular, calificacion {cal_sim}. Consejo: Practicar 20 min al dia.")
        else:
            st.success("VERDE - VA BIEN")
            st.write("Por que? Buena calificacion y pocas faltas. Consejo: Felicitarlo.")

with tab2:
    st.header("Datos Reales - NO se pueden mover")
    st.warning("Estos datos son solo para ver.")
    grado_se = st.selectbox("Grado", ["Primero", "Tercero", "Quinto"])
    grupo_se = st.selectbox("Grupo", ["A", "B", "C", "D"])
    st.subheader(f"Todos los de {grado_se} {grupo_se} - 20 estudiantes")
    c1, c2, c3 = st.columns(3)
    c1.metric("En riesgo", rojos)
    c2.metric("Cuidado", amarillos)
    c3.metric("Van bien", verdes)
    st.dataframe(df_fijo, use_container_width=True)
    st.divider()
    st.subheader("Ver detalle completo de un estudiante")
    alumno = st.selectbox("Elige un estudiante", df_fijo["Nombre"])
    info = df_fijo[df_fijo["Nombre"] == alumno].iloc[0]
    if "ROJO" in info["Riesgo"]:
        st.error(f"{info['Nombre']} - {info['Riesgo']}")
    elif "AMARILLO" in info["Riesgo"]:
        st.warning(f"{info['Nombre']} - {info['Riesgo']}")
    else:
        st.success(f"{info['Nombre']} - {info['Riesgo']}")
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Promedio", info["Promedio"])
    col2.metric("Faltas", info["Faltas"])
    col3.metric("Asistencia", f"{info['Asistencia %']}%")
    col4.metric("Tareas", f"{info['Tareas %']}%")
    st.write(f"**Participacion:** {info['Participacion']}")
    st.write(f"**Materia donde va mejor:** {info['Materia mas alta']}")
    st.write(f"**Materia donde va peor:** {info['Materia mas baja']}")
    st.write(f"**Por que va asi?** {info['Por que va asi']}")
    st.write(f"**Consejo:** {info['Consejo']}")
    for m in materias:
        st.write(f"- {m}: **{info[m]}**")

with tab3:
    st.header("Reportes del Maestro")
    alumno_rep = st.selectbox("De que estudiante es el reporte?", nombres)
    fecha = st.date_input("Fecha del reporte")
    tipo = st.selectbox("Tipo de reporte", ["Buena conducta", "Baja calificacion", "Muchas faltas", "Hablar con papas", "Felicitacion", "Otro"])
    reporte = st.text_area("Escribe tu reporte aqui", placeholder="Ej: Hable con la mama de Maria...")
    if st.button("Guardar reporte"):
        if reporte:
            st.session_state.reportes.append({"alumno": alumno_rep, "fecha": str(fecha), "tipo": tipo, "texto": reporte})
            st.success(f"Reporte guardado para {alumno_rep}")
        else:
            st.warning("Escribe algo primero")
    st.divider()
    st.subheader(f"Todos los reportes guardados ({len(st.session_state.reportes)})")
    for r in st.session_state.reportes:
        st.warning(f"**{r['alumno']} - {r['tipo']} - {r['fecha']}**\n\n{r['texto']}")

with tab4:
    st.header("Muro de Interaccion")
    tu_nombre = st.text_input("Tu nombre", placeholder="Ej: Profe Juan / Maria")
    tu_mensaje = st.text_area("Que quieres decir?", placeholder="Ej: Hoy Maria mejoro mucho...")
    emoji = st.selectbox("Como te sientes?", ["Feliz", "Preocupado", "Tengo una idea", "Quiero felicitar", "Necesito ayuda"])
    if st.button("Publicar en el muro"):
        if tu_nombre and tu_mensaje:
            st.session_state.muro.append({"nombre": tu_nombre, "mensaje": tu_mensaje, "emoji": emoji})
            st.success("Publicado!")
        else:
            st.warning("Pon tu nombre y tu mensaje")
    st.divider()
    st.subheader(f"Todos los mensajes ({len(st.session_state.muro)})")
    for m in st.session_state.muro:
        st.info(f"**{m['nombre']}** - {m['emoji']}\n\n{m['mensaje']}")

# ===== TAB 5 - ASISTENTE MEJORADO =====
with tab5:
    st.header("Asistente SATE Virtual")
    st.write("Preguntame lo que quieras del grupo. Te entiende aunque escribas con tus palabras.")

    st.subheader("1. Preguntas rapidas - picale a una")
    colA, colB = st.columns(2)
    with colA:
        if st.button("Quienes estan en rojo?"):
            st.session_state.chat.append({"quien": "Tu", "texto": "Quienes estan en rojo?"})
            st.session_state.chat.append({"quien": "Asistente", "texto": responder_asistente("quienes estan en rojo")})
        if st.button("Cual es la materia mas dificil?"):
            st.session_state.chat.append({"quien": "Tu", "texto": "Cual es la materia mas dificil?"})
            st.session_state.chat.append({"quien": "Asistente", "texto": responder_asistente("materia mas dificil")})
        if st.button("Quien falta mucho?"):
            st.session_state.chat.append({"quien": "Tu", "texto": "Quien falta mucho?"})
            st.session_state.chat.append({"quien": "Asistente", "texto": responder_asistente("quien falta mucho")})
        if st.button("Dame un consejo"):
            st.session_state.chat.append({"quien": "Tu", "texto": "Dame un consejo"})
            st.session_state.chat.append({"quien": "Asistente", "texto": responder_asistente("dame un consejo")})
    with colB:
        if st.button("Quienes van muy bien?"):
            st.session_state.chat.append({"quien": "Tu", "texto": "Quienes van muy bien?"})
            st.session_state.chat.append({"quien": "Asistente", "texto": responder_asistente("quienes van bien")})
        if st.button("Quien no entrega tareas?"):
            st.session_state.chat.append({"quien": "Tu", "texto": "Quien no entrega tareas?"})
            st.session_state.chat.append({"quien": "Asistente", "texto": responder_asistente("quien no entrega tareas")})
        if st.button("Dame un resumen del grupo"):
            st.session_state.chat.append({"quien": "Tu", "texto": "Dame un resumen del grupo"})
            st.session_state.chat.append({"quien": "Asistente", "texto": responder_asistente("resumen del grupo")})
        if st.button("Como va Maria?"):
            st.session_state.chat.append({"quien": "Tu", "texto": "Como va Maria?"})
            st.session_state.chat.append({"quien": "Asistente", "texto": responder_asistente("como va Maria")})

    st.divider()
    st.subheader("2. Escribeme tu pregunta - como en WhatsApp")
    st.write("Ej: Como va Jose? / Quienes estan en amarillo? / Que materia les cuesta?")
    pregunta_libre = st.text_input("Escribe aqui tu pregunta", placeholder="Ej: Como va Sofia?")
    if st.button("Enviar pregunta"):
        if pregunta_libre:
            st.session_state.chat.append({"quien": "Tu", "texto": pregunta_libre})
            respuesta = responder_asistente(pregunta_libre)
            st.session_state.chat.append({"quien": "Asistente", "texto": respuesta})
        else:
            st.warning("Escribe una pregunta primero")

    if st.button("Borrar chat"):
        st.session_state.chat = [{"quien": "Asistente", "texto": "Hola! Soy el Asistente SATE. Preguntame por un alumno o por el grupo."}]

    st.divider()
    st.subheader("Chat con el Asistente")
    for m in st.session_state.chat:
        if m["quien"] == "Tu":
            st.info(f"**Tu:** {m['texto']}")
        else:
            st.success(f"**Asistente SATE:** {m['texto']}")
