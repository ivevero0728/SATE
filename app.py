import streamlit as st
import pandas as pd
import numpy as np
from datetime import date

st.set_page_config(page_title="SATE - Clasifica Estudios", page_icon="🎓", layout="wide")

# ===== 🎨 TODA LA PÁGINA CON MEJOR CALIDAD DE COLOR =====
st.markdown("""
<style>
.stApp { background: linear-gradient(180deg, #EEF2F7 0%, #FDFEFE 60%, #FEF9E7 100%); }
h1 { color:#1B2A4A !important; text-align:center; font-size:38px !important; font-weight:800 !important; }
h2, h3 { color:#1B2A4A !important; }
.banner { padding:16px; border-radius:14px; text-align:center; font-size:20px; font-weight:700; color:white; margin-bottom:12px; box-shadow:0 4px 12px rgba(0,0,0,0.12); }
.banner-salon { background:linear-gradient(135deg,#2E86C1,#1A5276); }
.banner-estudiante { background:linear-gradient(135deg,#8E44AD,#6C3483); }
.banner-materias { background:linear-gradient(135deg,#17A589,#148F77); }
.banner-simulador { background:linear-gradient(135deg,#F39C12,#E67E22); }
.banner-lista { background:linear-gradient(135deg,#2C3E50,#1A2A3A); }
.banner-llamada { background:linear-gradient(135deg,#E74C3C,#922B21); }
.banner-resumen { background:linear-gradient(135deg,#1B2A4A,#2E86C1); }
.banner-reporte { background:linear-gradient(135deg,#1A5276,#17A589,#F39C12); }
.banner-robot { background:linear-gradient(135deg,#FF6B6B,#FFA502,#2ED573,#1E90FF,#8E44AD); color:white; padding:20px; border-radius:18px; text-align:center; font-size:26px; font-weight:800; box-shadow:0 6px 18px rgba(0,0,0,0.2); }
.caja-asistente { background:linear-gradient(180deg,#FFF9C4,#FDEBD0,#EBF5FB,#F4ECF7); border:2px solid #8E44AD; padding:16px; border-radius:16px; }
.ficha-asistente { background:white; border:2px solid #2E86C1; border-radius:16px; padding:16px; box-shadow:0 4px 12px rgba(0,0,0,0.08); }
.ficha-divertida { background:linear-gradient(135deg,#FEF9E7,#FDEBD0); border:2px dashed #F39C12; border-radius:14px; padding:14px; }
.caja-reporte { background:white; border:2px solid #1A5276; border-radius:16px; padding:18px; }
.chip { display:inline-block; padding:4px 10px; border-radius:20px; font-weight:700; font-size:13px; color:white; margin:2px; }
.chip-azul { background:#2E86C1; } .chip-morado { background:#8E44AD; } .chip-verde { background:#17A589; } .chip-rosa { background:#E84393; } .chip-naranja { background:#E67E22; } .chip-gris { background:#5D6D7E; }
.tarjeta-verde { background:linear-gradient(135deg,#2ECC71,#27AE60); color:white; padding:14px; border-radius:12px; text-align:center; font-size:17px; font-weight:700; box-shadow:0 3px 8px rgba(0,0,0,0.1); }
.tarjeta-amarilla { background:linear-gradient(135deg,#F9E79F,#F1C40F); color:#1A1A1A; padding:14px; border-radius:12px; text-align:center; font-size:17px; font-weight:700; box-shadow:0 3px 8px rgba(0,0,0,0.1); }
.tarjeta-roja { background:linear-gradient(135deg,#EC7063,#C0392B); color:white; padding:14px; border-radius:12px; text-align:center; font-size:17px; font-weight:700; box-shadow:0 3px 8px rgba(0,0,0,0.1); }
.tarjeta-gris { background:white; color:#1B2A4A; padding:14px; border-radius:12px; text-align:center; font-size:17px; font-weight:700; border:1px solid #D5D8DC; box-shadow:0 3px 8px rgba(0,0,0,0.06); }
.caja-roja { background:white; border-left:6px solid #C0392B; padding:14px; border-radius:10px; box-shadow:0 2px 8px rgba(0,0,0,0.06); }
.caja-amarilla { background:white; border-left:6px solid #F1C40F; padding:14px; border-radius:10px; box-shadow:0 2px 8px rgba(0,0,0,0.06); }
.caja-verde { background:white; border-left:6px solid #27AE60; padding:14px; border-radius:10px; box-shadow:0 2px 8px rgba(0,0,0,0.06); }
.caja-llamada { background:white; border-left:6px solid #C0392B; padding:12px; border-radius:10px; }
.caja-grupo { background:white; border-left:6px solid #8E44AD; padding:12px; border-radius:10px; }
div.stButton > button { border-radius:12px !important; font-weight:700 !important; }
</style>
""", unsafe_allow_html=True)

st.title("🎓 SATE - Clasifica Estudios")
st.markdown("<p style='text-align:center; color:#5D6D7E; font-size:16px;'>🟢 Bien &nbsp;|&nbsp; 🟡 Regular &nbsp;|&nbsp; 🔴 Mal</p>", unsafe_allow_html=True)
st.markdown("**Guía:** 📚 Salón | 👩‍🎓 Estudiante | 📋 Materias | 🎛️ Simulador | 📊 Lista | 📞 Llamadas | 🤖 Asistente | 📄 Reporte")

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
if "pregunta_auto" not in st.session_state:
    st.session_state.pregunta_auto = ""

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
            if f"{grado} {grupo}" in p_n or f"{grado} grupo {grupo}" in p_n or f"{grado}{grupo}" in p_n.replace(" ",""):
                return f"{grado.capitalize()} {grupo.upper()}"
    return None
def mostrar_ficha(a):
    ll_p = llamadas_personales(a["matricula"]); ll_g = llamadas_grupo(a["salon"])
    st.markdown(f"<div class='ficha-asistente'><h3>👩‍🎓 {a['nombre']}</h3><span class='chip chip-azul'>📚 {a['salon']}</span> <span class='chip chip-morado'>🪪 {a['matricula']}</span> <span class='chip chip-verde'>Semestre {a['grado']} - Grupo {a['grupo']}</span><br><br>⭐ Promedio <b>{a['calificacion']}</b> &nbsp;|&nbsp; {a['semaforo']} &nbsp;|&nbsp; ✅ {a['asistencia']}% &nbsp;|&nbsp; 📝 {a['tareas']}% &nbsp;|&nbsp; ❌ {a['faltas']} faltas &nbsp;|&nbsp; 📞 {len(ll_p)} personales</div>", unsafe_allow_html=True)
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
    else: st.success("✅ Sin llamadas personales.")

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

tab1,tab2,tab3,tab4,tab5,tab6=st.tabs(["📋 Materias","🎛️ Simulador","📊 Los 20 del salón","📞 Llamadas","🤖 Mini Asistente","📄 Reporte Grupal o Individual"])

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

# ===== 🤖 MINI ASISTENTE - BOTONES QUE SÍ CONTESTAN SOLOS =====
with tab5:
    st.markdown("<div class='banner-robot'>🌈 🤖 💬 MINI ASISTENTE SATE 💬 🤖 🌈<br><span style='font-size:16px;'>✨ Pregúntame lo que quieras - Para grandes y pequeños ✨</span></div>", unsafe_allow_html=True)
    st.write("")
    st.markdown("<div class='caja-asistente'><b>🌟 ¡Hola! Soy tu asistente SATE</b><br>💬 Pregúntame <b>lo que quieras</b> sobre alumnos, salones, materias, llamadas, consejos... <b>¡Sin limitaciones!</b><br>👇 Dale clic a una pregunta y <b>te contesto solito</b>. También puedes pedirme el reporte en la pestaña 📄 Reporte.</div>", unsafe_allow_html=True)
    st.write("")
    t_rojo = len(datos[datos["semaforo"]=="🔴 ROJO"]); t_ama = len(datos[datos["semaforo"]=="🟡 AMARILLO"]); t_ver = len(datos[datos["semaforo"]=="🟢 VERDE"])
    cc1,cc2,cc3,cc4 = st.columns(4)
    with cc1: st.markdown(f"<div style='background:linear-gradient(135deg,#2E86C1,#8E44AD); color:white; padding:12px; border-radius:14px; text-align:center; font-weight:700;'>🎓 240<br>Estudiantes</div>", unsafe_allow_html=True)
    with cc2: st.markdown(f"<div style='background:linear-gradient(135deg,#EC7063,#C0392B); color:white; padding:12px; border-radius:14px; text-align:center; font-weight:700;'>🔴 {t_rojo}<br>En ROJO</div>", unsafe_allow_html=True)
    with cc3: st.markdown(f"<div style='background:linear-gradient(135deg,#F9E79F,#F1C40F); color:#1A1A1A; padding:12px; border-radius:14px; text-align:center; font-weight:700;'>🟡 {t_ama}<br>En AMARILLO</div>", unsafe_allow_html=True)
    with cc4: st.markdown(f"<div style='background:linear-gradient(135deg,#2ECC71,#27AE60); color:white; padding:12px; border-radius:14px; text-align:center; font-weight:700;'>🟢 {t_ver}<br>En VERDE</div>", unsafe_allow_html=True)
    st.write("")
    st.markdown("### 💡 Dale clic a una pregunta y te contesto solito 👇")
    preguntas_lista = [
        "¿Cómo va Gabriel Hernandez de Primero D en Matemáticas?",
        "¿Quién es el mejor de Quinto A?",
        "¿Quiénes están en rojo en Primero A?",
        "¿Cómo va el salón Tercero B en general?",
        "¿Cuántas llamadas tiene Ana de Primero A?",
        "Compara Ana de Primero A con Luis de Primero B",
        "¿Quién es el que va peor de toda la escuela?",
        "¿Qué materia va peor en Primero D?",
        "¿Qué consejo le das a un alumno en rojo?",
        "¿Quién falta mucho en Quinto C?",
        "¿Quiénes van en verde en Tercero A?",
        "Dame el reporte individual de Gabriel Hernandez de Primero D",
    ]
    for fila in range(0, len(preguntas_lista), 3):
        cols_btn = st.columns(3)
        for j in range(3):
            idx = fila + j
            if idx < len(preguntas_lista):
                with cols_btn[j]:
                    if st.button(preguntas_lista[idx], key=f"btn_preg_{idx}", use_container_width=True):
                        st.session_state.pregunta_auto = preguntas_lista[idx]
    st.write("")
    st.markdown("### ✍️ O escribe lo que quieras")
    pregunta_escrita = st.text_input("Escribe tu pregunta aquí:", placeholder="Ej: ¿Cómo va Gabriel Hernandez de Primero D? ¿Dame el reporte grupal de Primero A?", key="pregunta_escrita")
    boton_preguntar = st.button("🌈 🤖 Preguntar al Mini Asistente", use_container_width=True)
    pregunta_a_responder = ""
    if st.session_state.pregunta_auto:
        pregunta_a_responder = st.session_state.pregunta_auto
    elif boton_preguntar and pregunta_escrita.strip():
        pregunta_a_responder = pregunta_escrita
    if pregunta_a_responder:
        st.markdown(f"**🤖 Pregunta:** {pregunta_a_responder}")
        p = pregunta_a_responder; p_n = normalizar(p)
        salon_encontrado = buscar_salon_en_pregunta(p)
        materia_encontrada = None
        for mat in MATERIAS:
            if normalizar(mat) in p_n: materia_encontrada = mat
        # --- 📄 Si pide REPORTE, lo da aquí mismo ---
        if "reporte" in p_n:
            if salon_encontrado is not None and "individual" not in p_n and "grupal" in p_n or ("reporte" in p_n and salon_encontrado is not None and "grupal" in p_n):
                sub = datos[datos["salon"]==salon_encontrado]
                st.success(f"📄 REPORTE GRUPAL - {salon_encontrado} - Fecha: {date.today()}")
                st.write(f"Promedio del grupo: {round(sub['calificacion'].mean(),2)} | 🔴 {len(sub[sub['semaforo']=='🔴 ROJO'])} | 🟡 {len(sub[sub['semaforo']=='🟡 AMARILLO'])} | 🟢 {len(sub[sub['semaforo']=='🟢 VERDE'])}")
                st.dataframe(sub[["matricula","nombre","calificacion","semaforo","asistencia","faltas"]], use_container_width=True)
            else:
                # Reporte individual si menciona alumno
                alumnos_rep = [r for _, r in datos.iterrows() if normalizar(r["nombre"]) in p_n and (salon_encontrado is None or r["salon"]==salon_encontrado)]
                if len(alumnos_rep)>=1:
                    a_rep = alumnos_rep[0]
                    st.success(f"📄 REPORTE INDIVIDUAL - {a_rep['nombre']} - {a_rep['salon']} - Fecha: {date.today()}")
                    mostrar_ficha(a_rep)
                elif salon_encontrado is not None:
                    sub = datos[datos["salon"]==salon_encontrado]
                    st.success(f"📄 REPORTE GRUPAL - {salon_encontrado}")
                    st.dataframe(sub[["matricula","nombre","calificacion","semaforo"]], use_container_width=True)
                else:
                    st.info("Dime de quién: *Dame el reporte individual de Gabriel Hernandez de Primero D* o *Dame el reporte grupal de Primero A*")
        else:
            alumnos_mencionados = []
            for _, row in datos.iterrows():
                if normalizar(row["nombre"]) in p_n:
                    if salon_encontrado is None or row["salon"]==salon_encontrado:
                        alumnos_mencionados.append(row)
            if "compar" in p_n or " vs " in p_n:
                alumnos_mencionados = []
                for _, row in datos.iterrows():
                    if normalizar(row["nombre"]) in p_n: alumnos_mencionados.append(row)
                vistos={}; unicos=[]
                for r in alumnos_mencionados:
                    if r["nombre"] not in vistos: vistos[r["nombre"]]=r; unicos.append(r)
                alumnos_mencionados = unicos
            if len(alumnos_mencionados)>=2 and ("compar" in p_n or " vs " in p_n or " y " in p_n):
                st.markdown("<div class='ficha-divertida'><b>⚖️ ¡Comparación!</b></div>", unsafe_allow_html=True)
                for a in alumnos_mencionados[:2]:
                    st.write(f"**{a['nombre']}** - 🪪 {a['matricula']} - 📚 **{a['salon']}** - ⭐ {a['calificacion']} - {a['semaforo']}")
                mejor = max(alumnos_mencionados[:2], key=lambda x: x["calificacion"])
                st.success(f"🏆 Va mejor: **{mejor['nombre']} de {mejor['salon']}**")
            elif len(alumnos_mencionados)==1:
                a = alumnos_mencionados[0]
                ll_p = llamadas_personales(a["matricula"])
                st.markdown(f"<div class='ficha-asistente'>🤖 ✅ <b>¡Encontrado! Este es el correcto</b><br><b>{a['nombre']}</b> - 🪪 {a['matricula']} - 📚 <b>{a['salon']}</b><br>⭐ {a['calificacion']} | {a['semaforo']} | ✅ {a['asistencia']}% | 📝 {a['tareas']}% | ❌ {a['faltas']} | 📞 {len(ll_p)} personales</div>", unsafe_allow_html=True)
                if "llamada" in p_n:
                    if len(ll_p)==0: st.success("✅ No tiene llamadas personales.")
                    else:
                        for l in ll_p: st.write(f"- 👤 {l['fecha']} - {l['tipo']} - {l['motivo']} - {l['detalle']}")
                elif materia_encontrada:
                    nota=a[materia_encontrada]; st.write(f"{color_materia(nota)} En **{EMOJIS[materia_encontrada]} {materia_encontrada}**: **{nota}**")
                else:
                    st.write(f"💡 {a['recomendacion']}")
                    for mat in MATERIAS: st.write(f"{color_materia(a[mat])} {EMOJIS[mat]} {mat}: {a[mat]}")
            elif salon_encontrado is not None:
                sub = datos[datos["salon"]==salon_encontrado]
                if "rojo" in p_n or "amarillo" in p_n or "verde" in p_n:
                    color_buscar="🔴 ROJO" if "rojo" in p_n else "🟡 AMARILLO" if "amarillo" in p_n else "🟢 VERDE"
                    sub2=sub[sub["semaforo"]==color_buscar]
                    st.success(f"🤖 En **{salon_encontrado}** hay **{len(sub2)} en {color_buscar}**:")
                    for _, r in sub2.iterrows(): st.write(f"- {r['nombre']} - ⭐ {r['calificacion']} - 🪪 {r['matricula']}")
                elif "mejor" in p_n:
                    mejor = sub.loc[sub["calificacion"].idxmax()]
                    st.success(f"🏆 El mejor de **{salon_encontrado}** es **{mejor['nombre']}** - ⭐ {mejor['calificacion']}")
                elif "peor" in p_n:
                    peor = sub.loc[sub["calificacion"].idxmin()]
                    st.warning(f"😢 El más bajo en **{salon_encontrado}** es **{peor['nombre']}** - ⭐ {peor['calificacion']}")
                elif "falta" in p_n:
                    sub_f = sub.sort_values("faltas", ascending=False).head(5)
                    for _, r in sub_f.iterrows(): st.write(f"- {r['nombre']} - ❌ {r['faltas']} faltas")
                else:
                    prom = round(sub["calificacion"].mean(),2)
                    st.success(f"🤖 **{salon_encontrado}**: ⭐ Promedio {prom} | 🔴 {len(sub[sub['semaforo']=='🔴 ROJO'])} | 🟡 {len(sub[sub['semaforo']=='🟡 AMARILLO'])} | 🟢 {len(sub[sub['semaforo']=='🟢 VERDE'])}")
            elif "cuantos" in p_n:
                if "rojo" in p_n: st.success(f"🔴 Hay **{t_rojo} en ROJO**")
                elif "amarillo" in p_n: st.success(f"🟡 Hay **{t_ama} en AMARILLO**")
                elif "verde" in p_n: st.success(f"🟢 Hay **{t_ver} en VERDE**")
                else: st.success("🎓 Hay **240 estudiantes** en 12 salones")
            elif "consejo" in p_n or "mejorar" in p_n:
                st.markdown("<div class='ficha-divertida'><b>💡 Consejos:</b><br>1. 📚 Estudia 30 min al día<br>2. 📝 Entrega tareas<br>3. ✅ No faltes<br>¡Tú puedes! 💪</div>", unsafe_allow_html=True)
            elif "hola" in p_n:
                st.success("🤖 ¡Hola! 👋 Soy tu asistente SATE 🌈")
            else:
                st.markdown("<div class='ficha-divertida'><b>🤖 ¡Te entiendo!</b><br>Prueba: <i>¿Cómo va Gabriel Hernandez de Primero D?</i> o <i>Dame el reporte grupal de Primero A</i></div>", unsafe_allow_html=True)
        if st.button("🧹 Limpiar pregunta", key="limpiar_preg"):
            st.session_state.pregunta_auto = ""
            st.rerun()

# ===== 📄 REPORTE GRUPAL O INDIVIDUAL =====
with tab6:
    st.markdown("<div class='banner banner-reporte'>📄 Reporte Grupal o Individual<br><span style='font-size:15px;'>Para papás, Dirección o Tutoría - Se puede copiar y descargar</span></div>", unsafe_allow_html=True)
    st.write("")
    tipo_reporte = st.radio("🎯 ¿Qué reporte quieres?", ["👤 Individual - Solo un alumno", "👥 Grupal - Todo un salón"], horizontal=True)
    if "Individual" in tipo_reporte:
        st.markdown("### 👤 Reporte Individual")
        st.caption("Elige al alumno. Te da su reporte completo con materias, asistencia, faltas, llamadas y recomendación.")
        # Buscador para reporte individual - busca en los 240
        bus_rep = st.text_input("🔍 Busca por nombre o matrícula para el reporte:", placeholder="Ej: Gabriel Hernandez...", key="bus_rep_ind")
        datos_rep = datos.copy()
        if bus_rep.strip():
            tb = normalizar(bus_rep.strip())
            datos_rep = datos_rep[datos_rep.apply(lambda r: tb in normalizar(r["nombre"]) or tb in normalizar(r["matricula"]), axis=1)]
        op_rep = [f"{r['matricula']} | {r['nombre']} | {r['salon']} | {r['semaforo']} | ⭐ {r['calificacion']}" for _, r in datos_rep.sort_values(["salon","nombre"]).iterrows()]
        sel_rep = st.selectbox("👩‍🎓 Elige al alumno para su reporte:", op_rep, key="sel_rep_ind", index=None, placeholder="Selecciona...")
        if sel_rep:
            mat_rep = sel_rep.split(" | ")[0]
            a_rep = datos[datos["matricula"]==mat_rep].iloc[0]
            ll_p_rep = llamadas_personales(a_rep["matricula"]); ll_g_rep = llamadas_grupo(a_rep["salon"])
            # Texto del reporte
            texto_ind = f"""REPORTE INDIVIDUAL - SATE
Fecha: {date.today()}
Alumno: {a_rep['nombre']}
Matrícula: {a_rep['matricula']}
Salón: {a_rep['salon']} - Semestre {a_rep['grado']} - Grupo {a_rep['grupo']}
Promedio: {a_rep['calificacion']} - {a_rep['semaforo']}
Asistencia: {a_rep['asistencia']}% - Tareas: {a_rep['tareas']}% - Faltas: {a_rep['faltas']}
Materias:
"""
            for mat in MATERIAS:
                texto_ind += f"- {mat}: {a_rep[mat]} - {color_materia(a_rep[mat])}\n"
            texto_ind += f"Recomendación: {a_rep['recomendacion']}\nLlamadas personales: {len(ll_p_rep)}\n"
            for l in ll_p_rep:
                texto_ind += f"- {l['fecha']} - {l['tipo']} - {l['motivo']} - {l['detalle']}\n"
            st.markdown(f"<div class='caja-reporte'><h3>📄 REPORTE INDIVIDUAL</h3><b>Fecha:</b> {date.today()}<br><b>Alumno:</b> {a_rep['nombre']}<br><b>Matrícula:</b> {a_rep['matricula']}<br><b>Salón:</b> {a_rep['salon']} - Semestre {a_rep['grado']} - Grupo {a_rep['grupo']}<br><b>Promedio:</b> {a_rep['calificacion']} - {a_rep['semaforo']}<br><b>Asistencia:</b> {a_rep['asistencia']}% | <b>Tareas:</b> {a_rep['tareas']}% | <b>Faltas:</b> {a_rep['faltas']}<br><b>Recomendación:</b> {a_rep['recomendacion']}</div>", unsafe_allow_html=True)
            st.write("")
            mostrar_ficha(a_rep)
            st.text_area("📋 Copia este reporte:", texto_ind, height=280)
            st.download_button("⬇️ Descargar Reporte Individual (TXT)", texto_ind.encode("utf-8"), f"reporte_individual_{a_rep['matricula']}.txt", "text/plain", use_container_width=True)
            st.download_button("⬇️ Descargar Reporte Individual (CSV)", datos[datos["matricula"]==mat_rep].to_csv(index=False).encode("utf-8"), f"reporte_individual_{a_rep['matricula']}.csv", "text/csv", use_container_width=True)
    else:
        st.markdown("### 👥 Reporte Grupal")
        st.caption("Elige un salón. Te da el reporte de todo el grupo.")
        col_r1, col_r2 = st.columns(2)
        with col_r1: grado_rep = st.selectbox("📅 Semestre para reporte grupal", ["Primero","Tercero","Quinto"], key="grado_rep")
        with col_r2: grupo_rep = st.selectbox("🏫 Grupo para reporte grupal", ["A","B","C","D"], key="grupo_rep")
        salon_rep = f"{grado_rep} {grupo_rep}"
        sub_rep = datos[datos["salon"]==salon_rep]
        prom_rep = round(sub_rep["calificacion"].mean(),2)
        r_rep = len(sub_rep[sub_rep["semaforo"]=="🔴 ROJO"]); am_rep = len(sub_rep[sub_rep["semaforo"]=="🟡 AMARILLO"]); v_rep = len(sub_rep[sub_rep["semaforo"]=="🟢 VERDE"])
        mejor_rep = sub_rep.loc[sub_rep["calificacion"].idxmax()]; peor_rep = sub_rep.loc[sub_rep["calificacion"].idxmin()]
        proms_rep = {m: round(sub_rep[m].mean(),2) for m in MATERIAS}
        peor_mat_rep = min(proms_rep, key=proms_rep.get)
        llamadas_grupo_rep = [l for l in st.session_state.llamadas if l["salon"]==salon_rep]
        texto_grup = f"""REPORTE GRUPAL - SATE
Fecha: {date.today()}
Salón: {salon_rep} - {grado_rep} - Grupo {grupo_rep}
Total alumnos: 20
Promedio del grupo: {prom_rep}
En ROJO: {r_rep} | En AMARILLO: {am_rep} | En VERDE: {v_rep}
Asistencia promedio: {round(sub_rep['asistencia'].mean(),1)}% - Faltas promedio: {round(sub_rep['faltas'].mean(),1)}
Mejor alumno: {mejor_rep['nombre']} - {mejor_rep['matricula']} - {mejor_rep['calificacion']}
Alumno más bajo: {peor_rep['nombre']} - {peor_rep['matricula']} - {peor_rep['calificacion']}
Materia más baja del grupo: {peor_mat_rep} - {proms_rep[peor_mat_rep]}
Promedio por materia:
"""
        for m,v in proms_rep.items(): texto_grup += f"- {m}: {v}\n"
        texto_grup += "Lista de alumnos:\n"
        for _, r in sub_rep.sort_values("calificacion", ascending=False).iterrows():
            texto_grup += f"- {r['nombre']} - {r['matricula']} - {r['calificacion']} - {r['semaforo']} - Asistencia {r['asistencia']}% - Faltas {r['faltas']}\n"
        texto_grup += f"Llamadas del grupo: {len(llamadas_grupo_rep)}\n"
        st.markdown(f"<div class='caja-reporte'><h3>📄 REPORTE GRUPAL - {salon_rep}</h3><b>Fecha:</b> {date.today()} | <b>Total:</b> 20 alumnos<br><b>Promedio del grupo:</b> {prom_rep}<br>🔴 {r_rep} en ROJO | 🟡 {am_rep} en AMARILLO | 🟢 {v_rep} en VERDE<br><b>Asistencia promedio:</b> {round(sub_rep['asistencia'].mean(),1)}% | <b>Faltas promedio:</b> {round(sub_rep['faltas'].mean(),1)}<br><b>🏆 Mejor:</b> {mejor_rep['nombre']} - {mejor_rep['calificacion']}<br><b>😢 Más bajo:</b> {peor_rep['nombre']} - {peor_rep['calificacion']}<br><b>📐 Materia más baja:</b> {EMOJIS[peor_mat_rep]} {peor_mat_rep} - {proms_rep[peor_mat_rep]}<br><b>📞 Llamadas del grupo:</b> {len(llamadas_grupo_rep)}</div>", unsafe_allow_html=True)
        st.write("")
        c_g1,c_g2,c_g3 = st.columns(3)
        with c_g1: st.markdown(f"<div class='tarjeta-roja'>🔴 ROJO<br>{r_rep} alumnos</div>", unsafe_allow_html=True)
        with c_g2: st.markdown(f"<div class='tarjeta-amarilla'>🟡 AMARILLO<br>{am_rep} alumnos</div>", unsafe_allow_html=True)
        with c_g3: st.markdown(f"<div class='tarjeta-verde'>🟢 VERDE<br>{v_rep} alumnos</div>", unsafe_allow_html=True)
        st.write("")
        st.markdown("**📊 Promedio por materia del grupo:**")
        for m,v in proms_rep.items(): st.write(f"{color_materia(v)} {EMOJIS[m]} {m}: {v}")
        st.markdown("**👥 Lista del grupo ordenada de mejor a más bajo:**")
        st.dataframe(sub_rep.sort_values("calificacion", ascending=False)[["matricula","nombre","calificacion","semaforo","asistencia","tareas","faltas"]], use_container_width=True)
        st.text_area("📋 Copia este reporte grupal:", texto_grup, height=280)
        st.download_button("⬇️ Descargar Reporte Grupal (TXT)", texto_grup.encode("utf-8"), f"reporte_grupal_{salon_rep.replace(' ','_')}.txt", "text/plain", use_container_width=True)
        st.download_button("⬇️ Descargar Reporte Grupal (CSV)", sub_rep.to_csv(index=False).encode("utf-8"), f"reporte_grupal_{salon_rep.replace(' ','_')}.csv", "text/csv", use_container_width=True)

st.divider()
st.markdown("<div class='banner banner-resumen'>🏆 Resumen de los 12 salones</div>", unsafe_allow_html=True)
resumen=datos.groupby(["salon","semaforo"]).size().unstack(fill_value=0)
for col in ["🔴 ROJO","🟡 AMARILLO","🟢 VERDE"]:
    if col not in resumen.columns: resumen[col]=0
st.dataframe(resumen[["🔴 ROJO","🟡 AMARILLO","🟢 VERDE"]], use_container_width=True)
st.caption("SATE | Con Reporte Grupal o Individual | Botones que sí contestan solos | 12 Salones x 20 = 240")
