import streamlit as st
import pandas as pd
import numpy as np
from datetime import date

st.set_page_config(page_title="SATE - Clasifica Estudios", page_icon="🎓", layout="wide")

# ===== ESTILO MÁS SERIO - MENOS COLORIDO =====
# Gris claro de fondo, azul oscuro para títulos, y rojo/amarillo/verde SOLO para el semáforo
st.markdown("""
<style>
.stApp { background-color: #F2F3F4; }
h1 { color:#1A2A3A !important; text-align:center; font-size:36px !important; }
h2, h3 { color:#1A2A3A !important; }
/* Banners por sección - colores sobrios, no chillones */
.banner { padding:14px; border-radius:10px; text-align:center; font-size:20px; font-weight:bold; color:white; margin-bottom:10px; }
.banner-salon { background-color:#2C3E50; }
.banner-estudiante { background-color:#4A4A6A; }
.banner-materias { background-color:#34495E; }
.banner-simulador { background-color:#5D6D7E; }
.banner-lista { background-color:#2C3E50; }
.banner-llamada { background-color:#6E2C2C; }
.banner-robot { background-color:#1A5276; }
.banner-resumen { background-color:#1A2A3A; }
/* Tarjetas del semáforo - ÚNICOS colores fuertes, y solo donde corresponde */
.tarjeta-verde { background-color:#27AE60; color:white; padding:14px; border-radius:10px; text-align:center; font-size:17px; font-weight:bold; }
.tarjeta-amarilla { background-color:#E6C200; color:#1A1A1A; padding:14px; border-radius:10px; text-align:center; font-size:17px; font-weight:bold; }
.tarjeta-roja { background-color:#C0392B; color:white; padding:14px; border-radius:10px; text-align:center; font-size:17px; font-weight:bold; }
.tarjeta-gris { background-color:white; color:#1A2A3A; padding:14px; border-radius:10px; text-align:center; font-size:17px; font-weight:bold; border:1px solid #D5D8DC; }
/* Cajas de resultado - solo borde de color, fondo blanco */
.caja-roja { background:white; border-left:6px solid #C0392B; padding:14px; border-radius:8px; }
.caja-amarilla { background:white; border-left:6px solid #E6C200; padding:14px; border-radius:8px; }
.caja-verde { background:white; border-left:6px solid #27AE60; padding:14px; border-radius:8px; }
.caja-gris { background:white; border:1px solid #D5D8DC; padding:14px; border-radius:8px; }
.caja-llamada { background:white; border-left:6px solid #C0392B; padding:12px; border-radius:8px; }
.caja-grupo { background:white; border-left:6px solid #6C3483; padding:12px; border-radius:8px; }
</style>
""", unsafe_allow_html=True)

st.title("🎓 SATE - Clasifica Estudios")
st.markdown("<p style='text-align:center; color:#5D6D7E;'>🟢 Bien &nbsp;|&nbsp; 🟡 Regular &nbsp;|&nbsp; 🔴 Mal &nbsp;&nbsp;—&nbsp;&nbsp; Rojo solo es mal, amarillo solo es regular, verde solo es bien</p>", unsafe_allow_html=True)
st.markdown("**Guía:** 📚 Salón | 👩‍🎓 Estudiante | 📋 Materias | 🎛️ Simulador | 📊 Lista | 📞 Llamadas | 🤖 Asistente")

MATERIAS = ["Matemáticas","Español","Historia","Ciencias","Inglés","Educación Física"]
EMOJIS = {"Matemáticas":"📐","Español":"📖","Historia":"🏛️","Ciencias":"🔬","Inglés":"🇬🇧","Educación Física":"⚽"}

def color_materia(c):
    if c < 6: return "🔴 ROJO"
    elif c < 7.5: return "🟡 AMARILLO"
    else: return "🟢 VERDE"
def semaforo_general(c,a,f):
    if c < 6 or a < 60 or f >= 10: return "🔴 ROJO"
    elif c < 7.5 or a < 75: return "🟡 AMARILLO"
    else: return "🟢 VERDE"
def recomendacion(color):
    if color=="🔴 ROJO": return "🚨 MANDAR A DIRECCIÓN | Llamar a papás, tutoría, plan urgente, seguimiento semanal"
    elif color=="🟡 AMARILLO": return "🟡 LO MANEJA EL DOCENTE | Asesoría 30 min, compromiso. Si en 2 semanas no mejora, pasa a ROJO"
    else: return "🟢 TODO BIEN | Felicitarlo, puede ayudar a compañeros"

if "llamadas" not in st.session_state:
    st.session_state.llamadas = []

def llamadas_personales(matricula):
    return [l for l in st.session_state.llamadas if l["para"]=="👤 Personal" and l["matricula"]==matricula]
def llamadas_grupo(salon):
    return [l for l in st.session_state.llamadas if l["para"]=="👥 Todo el Grupo" and l["salon"]==salon]

def normalizar(texto):
    texto = texto.lower()
    for a,b in [("á","a"),("é","e"),("í","i"),("ó","o"),("ú","u"),("ñ","n")]:
        texto = texto.replace(a,b)
    return texto

def buscar_salon_en_pregunta(p):
    p_n = normalizar(p)
    for grado in ["primero","tercero","quinto"]:
        for grupo in ["a","b","c","d"]:
            if f"{grado} {grupo}" in p_n or f"{grado} grupo {grupo}" in p_n:
                return f"{grado.capitalize()} {grupo.upper()}"
    return None

@st.cache_data
def crear_datos():
    np.random.seed(42)
    lista=[]
    salones=[("Primero","A"),("Primero","B"),("Primero","C"),("Primero","D"),("Tercero","A"),("Tercero","B"),("Tercero","C"),("Tercero","D"),("Quinto","A"),("Quinto","B"),("Quinto","C"),("Quinto","D")]
    nombres=["Ana","Luis","Maria","Carlos","Sofia","Diego","Valeria","Juan","Camila","Pedro","Lucia","Miguel","Daniela","Jorge","Fernanda","Alejandro","Paola","Ricardo","Andrea","Gabriela"]
    apellidos=["Garcia","Lopez","Martinez","Hernandez","Gonzalez","Perez","Rodriguez","Sanchez","Ramirez","Torres"]
    for grado,grupo in salones:
        for i in range(1,21):
            asist=int(np.random.randint(50,101)); tareas=int(np.random.randint(40,101)); faltas=int(np.random.randint(0,15))
            fila={"matricula":f"{grado[:3].upper()}-{grupo}-{i:02d}","nombre":f"{nombres[i-1]} {apellidos[np.random.randint(0,10)]}","grado":grado,"grupo":grupo,"salon":f"{grado} {grupo}","asistencia":asist,"tareas":tareas,"faltas":faltas}
            notas=[]
            for mat in MATERIAS:
                c=round(np.random.uniform(4.0,10.0),1); fila[mat]=c; notas.append(c)
            fila["calificacion"]=round(sum(notas)/len(notas),1)
            lista.append(fila)
    return pd.DataFrame(lista)

datos=crear_datos()
datos["semaforo"]=datos.apply(lambda r: semaforo_general(r["calificacion"],r["asistencia"],r["faltas"]),axis=1)
datos["recomendacion"]=datos["semaforo"].apply(recomendacion)

# ===== 1. SALÓN 📚 =====
st.markdown("<div class='banner banner-salon'>📚 1. ELIGE EL SALÓN</div>", unsafe_allow_html=True)
c1,c2=st.columns(2)
with c1: grado_sel=st.selectbox("📅 Semestre", ["Primero","Tercero","Quinto"], key="grado_sel")
with c2: grupo_sel=st.selectbox("🏫 Grupo", ["A","B","C","D"], key="grupo_sel")
salon_sel=f"{grado_sel} {grupo_sel}"
filtrados=datos[datos["salon"]==salon_sel].copy()
c_rojo=len(filtrados[filtrados["semaforo"]=="🔴 ROJO"]); c_ama=len(filtrados[filtrados["semaforo"]=="🟡 AMARILLO"]); c_ver=len(filtrados[filtrados["semaforo"]=="🟢 VERDE"])
k1,k2,k3,k4=st.columns(4)
with k1: st.markdown(f"<div class='tarjeta-gris'>📚 {salon_sel}<br>👥 20 alumnos</div>", unsafe_allow_html=True)
with k2: st.markdown(f"<div class='tarjeta-roja'>🔴 ROJO - MAL<br>{c_rojo} alumnos</div>", unsafe_allow_html=True)
with k3: st.markdown(f"<div class='tarjeta-amarilla'>🟡 AMARILLO - REGULAR<br>{c_ama} alumnos</div>", unsafe_allow_html=True)
with k4: st.markdown(f"<div class='tarjeta-verde'>🟢 VERDE - BIEN<br>{c_ver} alumnos</div>", unsafe_allow_html=True)
st.write("")

# ===== 2. ESTUDIANTE 👩‍🎓 =====
st.markdown("<div class='banner banner-estudiante'>👩‍🎓 2. ELIGE AL ESTUDIANTE</div>", unsafe_allow_html=True)
opciones_alumno = [f"{row['matricula']} | {row['nombre']} | {row['salon']}" for _, row in filtrados.iterrows()]
alumno_elegido = st.selectbox("🔍 Busca al alumno - Fíjate en su matrícula", opciones_alumno, key=f"alumno_{salon_sel}")
matricula_elegida = alumno_elegido.split(" | ")[0]
alumno = datos[datos["matricula"]==matricula_elegida].iloc[0]
mis_personales = llamadas_personales(alumno["matricula"])
mis_grupo = llamadas_grupo(alumno["salon"])

tab1,tab2,tab3,tab4,tab5=st.tabs(["📋 Materias","🎛️ Simulador","📊 Los 20 del salón","📞 Llamadas de atención","🤖 Mini Asistente"])

# ===== TAB 1: MATERIAS =====
with tab1:
    st.markdown("<div class='banner banner-materias'>📋 Materias - Datos originales</div>", unsafe_allow_html=True)
    st.write(f"**👩‍🎓 {alumno['nombre']}** | 📚 {salon_sel} | 🪪 {alumno['matricula']} | ⭐ Promedio {alumno['calificacion']} | {alumno['semaforo']} | 📞 Personales: {len(mis_personales)} | 👥 Grupo: {len(mis_grupo)}")
    st.caption("Cada materia tiene su color según su calificación. Rojo = reprobada, amarillo = regular, verde = bien.")
    cols=st.columns(3)
    for idx, mat in enumerate(MATERIAS):
        nota=alumno[mat]; colr=color_materia(nota)
        clase="tarjeta-roja" if "ROJO" in colr else "tarjeta-amarilla" if "AMARILLO" in colr else "tarjeta-verde"
        with cols[idx%3]:
            st.markdown(f"<div class='{clase}'>{EMOJIS[mat]} {mat}<br>{nota}<br>{colr}</div>", unsafe_allow_html=True)
            st.write("")
    a1,a2,a3,a4=st.columns(4)
    a1.metric("⭐ Promedio", alumno["calificacion"]); a2.metric("✅ Asistencia", f"{alumno['asistencia']}%"); a3.metric("📝 Tareas", f"{alumno['tareas']}%"); a4.metric("❌ Faltas", alumno["faltas"])
    if "ROJO" in alumno["semaforo"]: st.markdown(f"<div class='caja-roja'><b>🔴 EN GENERAL VA MAL</b><br>{alumno['recomendacion']}</div>", unsafe_allow_html=True)
    elif "AMARILLO" in alumno["semaforo"]: st.markdown(f"<div class='caja-amarilla'><b>🟡 EN GENERAL VA REGULAR</b><br>{alumno['recomendacion']}</div>", unsafe_allow_html=True)
    else: st.markdown(f"<div class='caja-verde'><b>🟢 EN GENERAL VA BIEN</b><br>{alumno['recomendacion']}</div>", unsafe_allow_html=True)
    st.write("")
    st.markdown("**👤 Llamadas personales - Solo de este alumno**")
    if len(mis_personales)==0: st.success("✅ Sin llamadas personales.")
    else:
        for l in mis_personales:
            st.markdown(f"<div class='caja-llamada'>👤 PERSONAL - {l['fecha']} - {l['tipo']} | {l['quien']}<br>📝 {l['motivo']} | ✍️ {l['detalle']}<br>📌 {l['accion']}</div>", unsafe_allow_html=True)
            st.write("")
    st.markdown("**👥 Llamadas de grupo - Para todo su salón**")
    if len(mis_grupo)==0: st.info("No hay llamadas para todo el grupo.")
    else:
        for l in mis_grupo:
            st.markdown(f"<div class='caja-grupo'>👥 GRUPO - {l['fecha']} - {l['tipo']} | {l['quien']}<br>📝 {l['motivo']} | ✍️ {l['detalle']}<br>📌 {l['accion']}</div>", unsafe_allow_html=True)
            st.write("")

# ===== TAB 2: SIMULADOR =====
with tab2:
    st.markdown("<div class='banner banner-simulador'>🎛️ Simulador - Mueve las calificaciones</div>", unsafe_allow_html=True)
    st.caption("Esto es solo una prueba. El dato original NO se borra.")
    nuevos={}
    cols2=st.columns(3)
    for idx, mat in enumerate(MATERIAS):
        with cols2[idx%3]:
            nuevos[mat]=st.slider(f"{EMOJIS[mat]} {mat}", 0.0, 10.0, float(alumno[mat]), 0.1, key=f"sim_{mat}_{alumno['matricula']}")
    asi_sim=st.slider("✅ Asistencia simulada %", 0, 100, int(alumno["asistencia"]), key=f"asi_{alumno['matricula']}")
    fal_sim=st.slider("❌ Faltas simuladas", 0, 30, int(alumno["faltas"]), key=f"fal_{alumno['matricula']}")
    prom_sim=round(sum(nuevos.values())/len(nuevos),1)
    color_sim=semaforo_general(prom_sim, asi_sim, fal_sim)
    st.markdown(f"**Promedio simulado: {prom_sim} | Resultado: {color_sim}**")
    for mat, nota in nuevos.items(): st.write(f"{color_materia(nota)} {EMOJIS[mat]} {mat}: {nota}")
    if "ROJO" in color_sim:
        st.markdown(f"<div class='caja-roja'><b>🔴 SE VA A ROJO - MANDAR A DIRECCIÓN</b><br>1. Mandar reporte a Dirección / Tutoría<br>2. Llamar a papás<br>3. Plan urgente<br>4. Seguimiento semanal</div>", unsafe_allow_html=True)
        st.text_area("✉️ Mensaje para Dirección:", f"ALERTA DIRECCIÓN: {alumno['nombre']} - {salon_sel} - {alumno['matricula']} en ROJO. Promedio: {prom_sim}, Asistencia: {asi_sim}%, Faltas: {fal_sim}.", height=80)
    elif "AMARILLO" in color_sim:
        st.markdown(f"<div class='caja-amarilla'><b>🟡 SE QUEDA EN AMARILLO - LO MANEJA EL DOCENTE</b><br>1. Hablar con el alumno<br>2. Asesoría 30 min<br>3. Compromiso de tareas y asistencia<br>4. Revisar en 2 semanas</div>", unsafe_allow_html=True)
    else:
        st.markdown(f"<div class='caja-verde'><b>🟢 SE QUEDA EN VERDE - TODO BIEN</b><br>1. Felicitarlo<br>2. Puede ayudar a compañeros<br>3. Seguimiento normal</div>", unsafe_allow_html=True)

# ===== TAB 3: LOS 20 =====
with tab3:
    st.markdown("<div class='banner banner-lista'>📊 Los 20 del salón</div>", unsafe_allow_html=True)
    filtro=st.selectbox("🎨 Filtrar por color", ["👀 Todos","🔴 ROJO","🟡 AMARILLO","🟢 VERDE"])
    mapa={"👀 Todos":None,"🔴 ROJO":"🔴 ROJO","🟡 AMARILLO":"🟡 AMARILLO","🟢 VERDE":"🟢 VERDE"}
    mostrar=filtrados if mapa[filtro] is None else filtrados[filtrados["semaforo"]==mapa[filtro]]
    # Tabla en blanco, el color solo va en la columna del semáforo, no en toda la fila
    st.dataframe(mostrar[["matricula","nombre","salon","calificacion"]+MATERIAS+["asistencia","tareas","faltas","semaforo","recomendacion"]], use_container_width=True)
    st.write(f"🔴 ROJO: {c_rojo} | 🟡 AMARILLO: {c_ama} | 🟢 VERDE: {c_ver}")

# ===== TAB 4: LLAMADAS =====
with tab4:
    st.markdown("<div class='banner banner-llamada'>📞 Llamadas de atención</div>", unsafe_allow_html=True)
    para_quien = st.radio("🎯 ¿Para quién es?", ["👤 Personal - Solo para este alumno", "👥 Todo el Grupo - Para todo el salón"])
    para_valor = "👤 Personal" if "Personal" in para_quien else "👥 Todo el Grupo"
    if "Personal" in para_quien:
        st.success(f"👤 Se guardará SOLO en: **{alumno['nombre']} - 🪪 {alumno['matricula']} - 📚 {salon_sel}**")
    else:
        st.info(f"👥 Se guardará para TODO el grupo **{salon_sel}**")
    col_f1, col_f2 = st.columns(2)
    with col_f1:
        fecha_llamada = st.date_input("📅 Fecha", value=date.today())
        tipo_llamada = st.selectbox("⚠️ Tipo", ["📞 1ra Llamada - Leve", "📞📞 2da Llamada - Media", "🚨 3ra Llamada - Grave / A Dirección", "📞 Llamada a Papás / Tutor"])
    with col_f2:
        quien_llamada = st.selectbox("👩‍🏫 ¿Quién la pone?", ["Docente", "Tutoría", "Dirección", "Orientación"])
        motivo_llamada = st.selectbox("📝 Motivo", ["No entrega tareas", "Faltas sin justificar", "Mala conducta en clase", "No entra a clase", "Baja calificación", "Falta de respeto", "Uso de celular", "Otro motivo"])
    detalle_llamada = st.text_area("✍️ Escribe qué pasó:", placeholder="Ej: No entregó tareas...")
    accion_llamada = st.selectbox("📌 ¿Qué se va a hacer?", ["Hablar con el alumno", "Citar a papás", "Mandar a Dirección", "Compromiso firmado", "Seguimiento semanal"])
    if st.button("💾 GUARDAR LLAMADA EN SU ARCHIVO", use_container_width=True):
        if not detalle_llamada.strip(): st.warning("✍️ Escribe primero qué pasó.")
        else:
            nueva = {"matricula": alumno["matricula"], "nombre": alumno["nombre"], "salon": salon_sel, "grado": alumno["grado"], "grupo": alumno["grupo"], "para": para_valor, "fecha": str(fecha_llamada), "tipo": tipo_llamada, "quien": quien_llamada, "motivo": motivo_llamada, "detalle": detalle_llamada, "accion": accion_llamada}
            st.session_state.llamadas.append(nueva)
            st.success(f"✅ ¡Guardada como {para_valor}!")
            st.rerun()
    st.divider()
    st.markdown(f"**📂 Archivo de {alumno['nombre']} - 🪪 {alumno['matricula']} | 👤 {len(mis_personales)} | 👥 {len(mis_grupo)}**")
    for l in mis_personales:
        st.markdown(f"<div class='caja-llamada'>👤 PERSONAL - {l['fecha']} - {l['tipo']} | {l['quien']}<br>📝 {l['motivo']} | ✍️ {l['detalle']}<br>📌 {l['accion']}</div>", unsafe_allow_html=True)
        st.write("")
    for l in mis_grupo:
        st.markdown(f"<div class='caja-grupo'>👥 GRUPO - {l['fecha']} - {l['tipo']} | {l['quien']}<br>📝 {l['motivo']} | ✍️ {l['detalle']}<br>📌 {l['accion']}</div>", unsafe_allow_html=True)
        st.write("")
    if st.button("🗑️ Borrar llamadas PERSONALES de este alumno"):
        st.session_state.llamadas = [l for l in st.session_state.llamadas if not (l["para"]=="👤 Personal" and l["matricula"]==alumno["matricula"])]
        st.success("Borradas.")
        st.rerun()
    if len(st.session_state.llamadas)>0:
        df_llamadas = pd.DataFrame(st.session_state.llamadas)
        st.download_button("⬇️ Descargar todas las llamadas en CSV", df_llamadas.to_csv(index=False).encode("utf-8"), "llamadas_de_atencion_sate.csv", "text/csv")

# ===== TAB 5: ASISTENTE CORREGIDO =====
with tab5:
    st.markdown("<div class='banner banner-robot'>🤖 Mini Asistente SATE</div>", unsafe_allow_html=True)
    st.markdown("<div class='caja-gris'><b>¿Cómo preguntar para que no se confunda?</b><br>Escribe <b>NOMBRE + APELLIDO + SALÓN</b><br>Ejemplo: <b>¿Cómo va Gabriel Hernandez de Primero D en Matemáticas?</b><br>El asistente busca en TODOS los salones, no importa en cuál estés arriba.</div>", unsafe_allow_html=True)
    st.write("")
    st.markdown("**🔍 O elige aquí al alumno exacto:**")
    opciones_todos = [f"{row['matricula']} | {row['nombre']} | {row['salon']}" for _, row in datos.sort_values(["salon","nombre"]).iterrows()]
    asistente_elegido = st.selectbox("Elige por matrícula", opciones_todos, key="asistente_elegido_todos", index=None, placeholder="Busca por nombre o matrícula...")
    if asistente_elegido:
        mat_asist = asistente_elegido.split(" | ")[0]
        a_sel = datos[datos["matricula"]==mat_asist].iloc[0]
        st.success(f"🤖 Elegiste a: **{a_sel['nombre']} - 🪪 {a_sel['matricula']} - 📚 {a_sel['salon']}**")
        st.write(f"⭐ {a_sel['calificacion']} | {a_sel['semaforo']} | ✅ {a_sel['asistencia']}% | 📝 {a_sel['tareas']}% | ❌ {a_sel['faltas']} faltas")
        for mat in MATERIAS: st.write(f"{color_materia(a_sel[mat])} {EMOJIS[mat]} {mat}: {a_sel[mat]}")
    st.divider()
    st.markdown("**💬 O pregúntale escribiendo:**")
    pregunta=st.text_input("Escribe tu pregunta:", placeholder="Ej: ¿Cómo va Gabriel Hernandez de Primero D en Matemáticas?", key="pregunta_asistente")
    if st.button("🤖 Preguntar al Mini Asistente"):
        if not pregunta.strip(): st.warning("Escríbeme una pregunta primero.")
        else:
            p_n = normalizar(pregunta)
            salon_encontrado = buscar_salon_en_pregunta(pregunta)
            materia_encontrada = None
            for mat in MATERIAS:
                if normalizar(mat) in p_n: materia_encontrada = mat
            candidatos = []
            for _, row in datos.iterrows():
                nombre_n = normalizar(row["nombre"])
                if nombre_n in p_n: candidatos.append(row)
            if salon_encontrado is not None and len(candidatos)>0:
                filtrados_cand = [r for r in candidatos if r["salon"]==salon_encontrado]
                if len(filtrados_cand)>0: candidatos = filtrados_cand
            if len(candidatos)==0:
                for _, row in datos.iterrows():
                    primer = normalizar(row["nombre"]).split()[0]
                    if primer in p_n and primer not in ["como","quien","cuantos","cuantas"] and len(primer)>2:
                        candidatos.append(row)
            if len(candidatos)==1:
                a = candidatos[0]
                ll_p = llamadas_personales(a["matricula"]); ll_g = llamadas_grupo(a["salon"])
                st.success(f"🤖 **{a['nombre']}** - 🪪 {a['matricula']} - 📚 **{a['salon']}** (Semestre {a['grado']}, Grupo {a['grupo']})")
                st.write(f"⭐ {a['calificacion']} | {a['semaforo']} | ✅ {a['asistencia']}% | 📝 {a['tareas']}% | ❌ {a['faltas']} | 👤 {len(ll_p)} personales | 👥 {len(ll_g)} de grupo")
                if "llamada" in p_n:
                    if len(ll_p)==0: st.success("✅ No tiene llamadas personales.")
                    else:
                        for l in ll_p: st.write(f"- 👤 {l['fecha']} - {l['motivo']} - {l['detalle']}")
                elif materia_encontrada:
                    nota=a[materia_encontrada]; colr=color_materia(nota)
                    st.write(f"{colr} En **{EMOJIS[materia_encontrada]} {materia_encontrada}**: **{nota}**")
                else:
                    st.write(f"💡 {a['recomendacion']}")
                    for mat in MATERIAS: st.write(f"{color_materia(a[mat])} {EMOJIS[mat]} {mat}: {a[mat]}")
            elif len(candidatos)>1:
                st.warning(f"🤖 Hay {len(candidatos)} con ese nombre. ¿Cuál es? Fíjate en su matrícula:")
                for r in candidatos: st.write(f"- **{r['nombre']}** - 🪪 {r['matricula']} - 📚 **{r['salon']}** - ⭐ {r['calificacion']} - {r['semaforo']}")
                st.info("Vuelve a preguntar con el salón: *¿Cómo va Gabriel Hernandez de Primero D?*")
            elif salon_encontrado is not None and ("rojo" in p_n or "amarillo" in p_n or "verde" in p_n):
                color_buscar="🔴 ROJO" if "rojo" in p_n else "🟡 AMARILLO" if "amarillo" in p_n else "🟢 VERDE"
                sub=datos[(datos["salon"]==salon_encontrado)&(datos["semaforo"]==color_buscar)]
                st.success(f"🤖 En **{salon_encontrado}** hay **{len(sub)} en {color_buscar}**")
                for _, r in sub.iterrows(): st.write(f"- {r['nombre']} - ⭐ {r['calificacion']} - 🪪 {r['matricula']}")
            else: st.info("Prueba: *¿Cómo va Gabriel Hernandez de Primero D en Matemáticas?*")

st.divider()
st.markdown("<div class='banner banner-resumen'>🏆 Resumen de los 12 salones</div>", unsafe_allow_html=True)
resumen=datos.groupby(["salon","semaforo"]).size().unstack(fill_value=0)
for col in ["🔴 ROJO","🟡 AMARILLO","🟢 VERDE"]:
    if col not in resumen.columns: resumen[col]=0
st.dataframe(resumen[["🔴 ROJO","🟡 AMARILLO","🟢 VERDE"]], use_container_width=True)
st.caption("SATE | Versión menos colorida | 12 Salones x 20 = 240")
