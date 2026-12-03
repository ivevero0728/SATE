import streamlit as st
import pandas as pd
import numpy as np
from datetime import date

st.set_page_config(page_title="SATE - Clasifica Estudios", page_icon="🎓", layout="wide")

st.markdown("""
<style>
.stApp { background-color: #F2F3F4; }
h1 { color:#1A2A3A !important; text-align:center; font-size:36px !important; }
h2, h3 { color:#1A2A3A !important; }
.banner { padding:14px; border-radius:10px; text-align:center; font-size:20px; font-weight:bold; color:white; margin-bottom:10px; }
.banner-salon { background-color:#2C3E50; }
.banner-estudiante { background-color:#4A4A6A; }
.banner-materias { background-color:#34495E; }
.banner-simulador { background-color:#5D6D7E; }
.banner-lista { background-color:#2C3E50; }
.banner-llamada { background-color:#6E2C2C; }
.banner-resumen { background-color:#1A2A3A; }
.banner-robot { background:linear-gradient(135deg,#2E86C1,#8E44AD); color:white; padding:18px; border-radius:14px; text-align:center; font-size:22px; font-weight:bold; }
.banner-similares { background:linear-gradient(135deg,#17A589,#2E86C1); color:white; padding:14px; border-radius:12px; text-align:center; font-size:20px; font-weight:bold; }
.caja-asistente { background:linear-gradient(180deg,#EBF5FB,#F4ECF7); border:2px solid #8E44AD; padding:14px; border-radius:12px; }
.ficha-asistente { background:white; border:2px solid #2E86C1; border-radius:14px; padding:16px; }
.ficha-similar { background:white; border:2px solid #17A589; border-radius:14px; padding:16px; }
.chip { display:inline-block; padding:4px 10px; border-radius:20px; font-weight:bold; font-size:13px; color:white; margin:2px; }
.chip-azul { background:#2E86C1; }
.chip-morado { background:#8E44AD; }
.chip-verde { background:#17A589; }
.chip-gris { background:#5D6D7E; }
.tarjeta-verde { background-color:#27AE60; color:white; padding:14px; border-radius:10px; text-align:center; font-size:17px; font-weight:bold; }
.tarjeta-amarilla { background-color:#E6C200; color:#1A1A1A; padding:14px; border-radius:10px; text-align:center; font-size:17px; font-weight:bold; }
.tarjeta-roja { background-color:#C0392B; color:white; padding:14px; border-radius:10px; text-align:center; font-size:17px; font-weight:bold; }
.tarjeta-gris { background-color:white; color:#1A2A3A; padding:14px; border-radius:10px; text-align:center; font-size:17px; font-weight:bold; border:1px solid #D5D8DC; }
.caja-roja { background:white; border-left:6px solid #C0392B; padding:14px; border-radius:8px; }
.caja-amarilla { background:white; border-left:6px solid #E6C200; padding:14px; border-radius:8px; }
.caja-verde { background:white; border-left:6px solid #27AE60; padding:14px; border-radius:8px; }
.caja-gris { background:white; border:1px solid #D5D8DC; padding:14px; border-radius:8px; }
.caja-llamada { background:white; border-left:6px solid #C0392B; padding:12px; border-radius:8px; }
.caja-grupo { background:white; border-left:6px solid #6C3483; padding:12px; border-radius:8px; }
</style>
""", unsafe_allow_html=True)

st.title("🎓 SATE - Clasifica Estudios")
st.markdown("<p style='text-align:center; color:#5D6D7E;'>🟢 Bien &nbsp;|&nbsp; 🟡 Regular &nbsp;|&nbsp; 🔴 Mal</p>", unsafe_allow_html=True)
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

# ===== 👥 SOLO PARA EL ASISTENTE: BUSCA ESTUDIANTES SIMILARES =====
def buscar_similares(alumno_ref, datos_todos, max_n=8):
    candidatos = datos_todos[datos_todos["matricula"] != alumno_ref["matricula"]].copy()
    def puntaje(row):
        pts = 0
        motivo = []
        if row["semaforo"] == alumno_ref["semaforo"]:
            pts += 30; motivo.append(f"Mismo color {row['semaforo']}")
        if abs(row["calificacion"] - alumno_ref["calificacion"]) <= 0.7:
            pts += 25; motivo.append(f"Promedio parecido {row['calificacion']}")
        if row["salon"] == alumno_ref["salon"]:
            pts += 20; motivo.append(f"Mismo salón {row['salon']}")
        if row["nombre"].split()[0] == alumno_ref["nombre"].split()[0]:
            pts += 20; motivo.append(f"Mismo nombre {row['nombre'].split()[0]}")
        if row["nombre"].split()[-1] == alumno_ref["nombre"].split()[-1]:
            pts += 15; motivo.append(f"Mismo apellido {row['nombre'].split()[-1]}")
        if abs(row["asistencia"] - alumno_ref["asistencia"]) <= 10:
            pts += 10; motivo.append("Asistencia parecida")
        return pts, " • ".join(motivo)
    candidatos["pts"], candidatos["porque"] = zip(*candidatos.apply(puntaje, axis=1))
    candidatos = candidatos[candidatos["pts"] >= 25].sort_values(["pts","calificacion"], ascending=False)
    return candidatos.head(max_n)

def mostrar_ficha_completa(a):
    ll_p = llamadas_personales(a["matricula"]); ll_g = llamadas_grupo(a["salon"])
    st.markdown(f"<div class='ficha-similar'><h3>👩‍🎓 {a['nombre']}</h3><span class='chip chip-azul'>📚 {a['salon']}</span> <span class='chip chip-morado'>🪪 {a['matricula']}</span> <span class='chip chip-verde'>Semestre {a['grado']} - Grupo {a['grupo']}</span><br><br>⭐ Promedio <b>{a['calificacion']}</b> &nbsp;|&nbsp; {a['semaforo']} &nbsp;|&nbsp; ✅ {a['asistencia']}% &nbsp;|&nbsp; 📝 {a['tareas']}% &nbsp;|&nbsp; ❌ {a['faltas']} faltas &nbsp;|&nbsp; 📞 {len(ll_p)} personales</div>", unsafe_allow_html=True)
    st.write("")
    cols = st.columns(3)
    for idx, mat in enumerate(MATERIAS):
        nota=a[mat]; colr=color_materia(nota)
        clase="tarjeta-roja" if "ROJO" in colr else "tarjeta-amarilla" if "AMARILLO" in colr else "tarjeta-verde"
        with cols[idx%3]:
            st.markdown(f"<div class='{clase}'>{EMOJIS[mat]} {mat}<br>{nota}<br>{colr}</div>", unsafe_allow_html=True)
            st.write("")
    st.write(f"💡 **Recomendación:** {a['recomendacion']}")
    if len(ll_p)>0:
        st.warning(f"📞 Tiene {len(ll_p)} llamada(s) personal(es):")
        for l in ll_p: st.write(f"- {l['fecha']} - {l['tipo']} - {l['motivo']} - {l['detalle']}")
    else:
        st.success("✅ Sin llamadas personales.")
    if len(ll_g)>0:
        st.info(f"👥 Tiene {len(ll_g)} llamada(s) de grupo de {a['salon']}.")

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

st.markdown("<div class='banner banner-estudiante'>👩‍🎓 2. ELIGE AL ESTUDIANTE</div>", unsafe_allow_html=True)
opciones_alumno = [f"{row['matricula']} | {row['nombre']} | {row['salon']}" for _, row in filtrados.iterrows()]
alumno_elegido = st.selectbox("🔍 Busca al alumno - Fíjate en su matrícula", opciones_alumno, key=f"alumno_{salon_sel}")
matricula_elegida = alumno_elegido.split(" | ")[0]
alumno = datos[datos["matricula"]==matricula_elegida].iloc[0]
mis_personales = llamadas_personales(alumno["matricula"])
mis_grupo = llamadas_grupo(alumno["salon"])

# ===== SOLO 5 PESTAÑAS, SIN SIMILARES AFUERA =====
tab1,tab2,tab3,tab4,tab5=st.tabs(["📋 Materias","🎛️ Simulador","📊 Los 20 del salón","📞 Llamadas","🤖 Mini Asistente"])

with tab1:
    st.markdown("<div class='banner banner-materias'>📋 Materias - Datos originales</div>", unsafe_allow_html=True)
    st.write(f"**👩‍🎓 {alumno['nombre']}** | 📚 {salon_sel} | 🪪 {alumno['matricula']} | ⭐ {alumno['calificacion']} | {alumno['semaforo']} | 📞 {len(mis_personales)} personales | 👥 {len(mis_grupo)} de grupo")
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
    st.markdown("**👤 Llamadas personales**")
    if len(mis_personales)==0: st.success("✅ Sin llamadas personales.")
    else:
        for l in mis_personales:
            st.markdown(f"<div class='caja-llamada'>👤 PERSONAL - {l['fecha']} - {l['tipo']} | {l['quien']}<br>📝 {l['motivo']} | ✍️ {l['detalle']}<br>📌 {l['accion']}</div>", unsafe_allow_html=True)
            st.write("")
    st.markdown("**👥 Llamadas de grupo**")
    if len(mis_grupo)==0: st.info("No hay llamadas para todo el grupo.")
    else:
        for l in mis_grupo:
            st.markdown(f"<div class='caja-grupo'>👥 GRUPO - {l['fecha']} - {l['tipo']} | {l['quien']}<br>📝 {l['motivo']} | ✍️ {l['detalle']}<br>📌 {l['accion']}</div>", unsafe_allow_html=True)
            st.write("")

with tab2:
    st.markdown("<div class='banner banner-simulador'>🎛️ Simulador</div>", unsafe_allow_html=True)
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
        st.markdown(f"<div class='caja-roja'><b>🔴 SE VA A ROJO - MANDAR A DIRECCIÓN</b></div>", unsafe_allow_html=True)
        st.text_area("✉️ Mensaje para Dirección:", f"ALERTA: {alumno['nombre']} - {salon_sel} - {alumno['matricula']} en ROJO. Promedio: {prom_sim}, Asistencia: {asi_sim}%, Faltas: {fal_sim}.", height=80)
    elif "AMARILLO" in color_sim:
        st.markdown(f"<div class='caja-amarilla'><b>🟡 SE QUEDA EN AMARILLO - LO MANEJA EL DOCENTE</b></div>", unsafe_allow_html=True)
    else:
        st.markdown(f"<div class='caja-verde'><b>🟢 SE QUEDA EN VERDE - TODO BIEN</b></div>", unsafe_allow_html=True)

with tab3:
    st.markdown("<div class='banner banner-lista'>📊 Los 20 del salón</div>", unsafe_allow_html=True)
    filtro=st.selectbox("🎨 Filtrar por color", ["👀 Todos","🔴 ROJO","🟡 AMARILLO","🟢 VERDE"])
    mapa={"👀 Todos":None,"🔴 ROJO":"🔴 ROJO","🟡 AMARILLO":"🟡 AMARILLO","🟢 VERDE":"🟢 VERDE"}
    mostrar=filtrados if mapa[filtro] is None else filtrados[filtrados["semaforo"]==mapa[filtro]]
    st.dataframe(mostrar[["matricula","nombre","salon","calificacion"]+MATERIAS+["asistencia","tareas","faltas","semaforo","recomendacion"]], use_container_width=True)

with tab4:
    st.markdown("<div class='banner banner-llamada'>📞 Llamadas de atención</div>", unsafe_allow_html=True)
    para_quien = st.radio("🎯 ¿Para quién es?", ["👤 Personal - Solo para este alumno", "👥 Todo el Grupo - Para todo el salón"])
    para_valor = "👤 Personal" if "Personal" in para_quien else "👥 Todo el Grupo"
    if "Personal" in para_quien: st.success(f"👤 Se guardará SOLO en: **{alumno['nombre']} - 🪪 {alumno['matricula']} - 📚 {salon_sel}**")
    else: st.info(f"👥 Se guardará para TODO el grupo **{salon_sel}**")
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
    if len(st.session_state.llamadas)>0:
        df_llamadas = pd.DataFrame(st.session_state.llamadas)
        st.download_button("⬇️ Descargar todas las llamadas en CSV", df_llamadas.to_csv(index=False).encode("utf-8"), "llamadas_de_atencion_sate.csv", "text/csv")

# ===== 🤖 MINI ASISTENTE - AQUÍ SÍ VA LA FUNCIÓN DE SIMILARES, SOLO AQUÍ =====
with tab5:
    st.markdown("<div class='banner-robot'>🤖 💬 MINI ASISTENTE SATE 💬 🤖<br><span style='font-size:15px;'>Buscador de los 240 estudiantes + Similares</span></div>", unsafe_allow_html=True)
    st.write("")
    st.markdown("<div class='caja-asistente'><b>🤖 ¿Qué hace?</b><br>🔍 Busca por nombre, matrícula o salón &nbsp;|&nbsp; 🎨 Filtra por salón y color<br>👥 <b>Abajo te muestra Estudiantes Similares</b> - Eliges uno y te da toda su información</div>", unsafe_allow_html=True)
    st.write("")
    col_b1, col_b2, col_b3 = st.columns([2,1,1])
    with col_b1: texto_buscar = st.text_input("🔍 Escribe nombre, apellido o matrícula:", placeholder="Ej: Gabriel, Hernandez, PRI-D-05...", key="buscador_todos")
    with col_b2: filtro_salon_asist = st.selectbox("📚 Salón", ["Todos los salones"] + sorted(datos["salon"].unique().tolist()), key="filtro_salon_asist")
    with col_b3: filtro_color_asist = st.selectbox("🎨 Color", ["Todos los colores","🔴 ROJO","🟡 AMARILLO","🟢 VERDE"], key="filtro_color_asist")
    resultado = datos.copy()
    if filtro_salon_asist != "Todos los salones": resultado = resultado[resultado["salon"]==filtro_salon_asist]
    if filtro_color_asist != "Todos los colores": resultado = resultado[resultado["semaforo"]==filtro_color_asist]
    if texto_buscar.strip():
        tb = normalizar(texto_buscar.strip())
        resultado = resultado[resultado.apply(lambda r: tb in normalizar(r["nombre"]) or tb in normalizar(r["matricula"]) or tb in normalizar(r["salon"]), axis=1)]
    st.write(f"**Encontrados: {len(resultado)}** - Elige uno para ver su ficha + sus similares 👇")
    opciones_resultado = [f"{row['matricula']} | {row['nombre']} | {row['salon']} | {row['semaforo']} | ⭐ {row['calificacion']}" for _, row in resultado.sort_values(["salon","nombre"]).iterrows()]
    elegido_asist = st.selectbox("👩‍🎓 Elige a uno:", opciones_resultado, key="elegido_asist", index=None, placeholder="Selecciona un estudiante...")
    if elegido_asist:
        mat_e = elegido_asist.split(" | ")[0]
        a = datos[datos["matricula"]==mat_e].iloc[0]
        mostrar_ficha_completa(a)
        # 👥 SIMILARES - SOLO EN EL ASISTENTE
        st.divider()
        st.markdown("<div class='banner-similares'>👥 Estudiantes Similares a este</div>", unsafe_allow_html=True)
        st.caption("Se parece si tiene: mismo color, promedio parecido, mismo salón, mismo nombre o apellido, o asistencia parecida.")
        sim_asist = buscar_similares(a, datos)
        if len(sim_asist)==0:
            st.info("No hay similares.")
        else:
            op_sim_asist = [f"{r['matricula']} | {r['nombre']} | {r['salon']} | {r['semaforo']} | ⭐ {r['calificacion']} | ¿Por qué? {r['porque']}" for _, r in sim_asist.iterrows()]
            sel_sim_asist = st.selectbox("👥 Elige un similar para ver TODA su información:", op_sim_asist, key="similar_asist", index=None, placeholder="Selecciona un similar...")
            if sel_sim_asist:
                mat_s = sel_sim_asist.split(" | ")[0]
                a_s = datos[datos["matricula"]==mat_s].iloc[0]
                st.write(f"**👉 Elegiste a {a_s['nombre']}** - Se parece porque: {sim_asist[sim_asist['matricula']==mat_s].iloc[0]['porque']}")
                mostrar_ficha_completa(a_s)
    st.divider()
    st.markdown("### 💬 O pregúntale escribiendo")
    pregunta=st.text_input("💬 Escribe tu pregunta:", placeholder="Ej: ¿Cómo va Gabriel Hernandez de Primero D en Matemáticas?", key="pregunta_asistente")
    if st.button("🤖 Preguntar al Mini Asistente", use_container_width=True):
        if not pregunta.strip(): st.warning("Escríbeme una pregunta primero.")
        else:
            p_n = normalizar(pregunta)
            salon_encontrado = buscar_salon_en_pregunta(pregunta)
            materia_encontrada = None
            for mat in MATERIAS:
                if normalizar(mat) in p_n: materia_encontrada = mat
            candidatos = []
            for _, row in datos.iterrows():
                if normalizar(row["nombre"]) in p_n: candidatos.append(row)
            if salon_encontrado is not None and len(candidatos)>0:
                fc = [r for r in candidatos if r["salon"]==salon_encontrado]
                if len(fc)>0: candidatos = fc
            if len(candidatos)==0:
                for _, row in datos.iterrows():
                    primer = normalizar(row["nombre"]).split()[0]
                    if primer in p_n and primer not in ["como","quien","cuantos","cuantas"] and len(primer)>2: candidatos.append(row)
            if len(candidatos)==1:
                a = candidatos[0]
                ll_p = llamadas_personales(a["matricula"])
                st.markdown(f"<div class='ficha-asistente'>🤖 <b>{a['nombre']}</b> - 🪪 {a['matricula']} - 📚 <b>{a['salon']}</b><br>⭐ {a['calificacion']} | {a['semaforo']} | ✅ {a['asistencia']}% | 📝 {a['tareas']}% | ❌ {a['faltas']} | 📞 {len(ll_p)} personales</div>", unsafe_allow_html=True)
                if "llamada" in p_n:
                    if len(ll_p)==0: st.success("✅ No tiene llamadas personales.")
                    else:
                        for l in ll_p: st.write(f"- 👤 {l['fecha']} - {l['motivo']} - {l['detalle']}")
                elif materia_encontrada:
                    nota=a[materia_encontrada]; st.write(f"{color_materia(nota)} En **{EMOJIS[materia_encontrada]} {materia_encontrada}**: **{nota}**")
                else:
                    st.write(f"💡 {a['recomendacion']}")
                    for mat in MATERIAS: st.write(f"{color_materia(a[mat])} {EMOJIS[mat]} {mat}: {a[mat]}")
                # 👥 TAMBIÉN SIMILARES CUANDO PREGUNTAS ESCRIBIENDO
                st.divider()
                st.markdown("<div class='banner-similares'>👥 Estudiantes Similares a este</div>", unsafe_allow_html=True)
                sim_preg = buscar_similares(a, datos)
                op_sim_preg = [f"{r['matricula']} | {r['nombre']} | {r['salon']} | {r['semaforo']} | ⭐ {r['calificacion']} | ¿Por qué? {r['porque']}" for _, r in sim_preg.iterrows()]
                sel_sim_preg = st.selectbox("👥 Elige un similar:", op_sim_preg, key="similar_pregunta", index=None, placeholder="Selecciona un similar...")
                if sel_sim_preg:
                    mat_sp = sel_sim_preg.split(" | ")[0]
                    a_sp = datos[datos["matricula"]==mat_sp].iloc[0]
                    mostrar_ficha_completa(a_sp)
            elif len(candidatos)>1:
                st.warning(f"🤖 Hay {len(candidatos)} con ese nombre. ¿Cuál es?")
                for r in candidatos: st.write(f"- **{r['nombre']}** - 🪪 {r['matricula']} - 📚 **{r['salon']}** - ⭐ {r['calificacion']} - {r['semaforo']}")
                st.info("Escribe con el salón: *¿Cómo va Gabriel Hernandez de Primero D?*")
            else: st.info("Prueba: *¿Cómo va Gabriel Hernandez de Primero D en Matemáticas?*")

st.divider()
st.markdown("<div class='banner banner-resumen'>🏆 Resumen de los 12 salones</div>", unsafe_allow_html=True)
resumen=datos.groupby(["salon","semaforo"]).size().unstack(fill_value=0)
for col in ["🔴 ROJO","🟡 AMARILLO","🟢 VERDE"]:
    if col not in resumen.columns: resumen[col]=0
st.dataframe(resumen[["🔴 ROJO","🟡 AMARILLO","🟢 VERDE"]], use_container_width=True)
st.caption("SATE | Similares SOLO en el Asistente | 12 Salones x 20 = 240")
