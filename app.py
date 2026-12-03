import streamlit as st
import pandas as pd
import numpy as np
from datetime import date

st.set_page_config(page_title="SATE - Clasifica Estudios", page_icon="🎓", layout="wide")

st.markdown("""
<style>
.stApp { background: linear-gradient(180deg, #E8F8F5 0%, #FEF9E7 45%, #FDEDEC 100%); }
h1 { color:#1B5E20 !important; text-align:center; font-size:44px !important; }
.banner-azul { background:linear-gradient(135deg,#5DADE2,#2E86C1); color:white; padding:20px; border-radius:20px; text-align:center; font-size:28px; font-weight:bold; }
.banner-morado { background:linear-gradient(135deg,#BB8FCE,#8E44AD); color:white; padding:20px; border-radius:20px; text-align:center; font-size:28px; font-weight:bold; }
.banner-naranja { background:linear-gradient(135deg,#F5B041,#E67E22); color:white; padding:20px; border-radius:20px; text-align:center; font-size:28px; font-weight:bold; }
.banner-verde { background:linear-gradient(135deg,#58D68D,#27AE60); color:white; padding:20px; border-radius:20px; text-align:center; font-size:28px; font-weight:bold; }
.banner-robot { background:linear-gradient(135deg,#5DADE2,#1A5276); color:white; padding:22px; border-radius:20px; text-align:center; font-size:28px; font-weight:bold; }
.banner-materias { background:linear-gradient(135deg,#F1948A,#F9E79F,#82E0AA,#85C1E9); color:#1A5276; padding:20px; border-radius:20px; text-align:center; font-size:28px; font-weight:bold; }
.banner-llamada { background:linear-gradient(135deg,#F1948A,#C0392B); color:white; padding:20px; border-radius:20px; text-align:center; font-size:28px; font-weight:bold; }
.tarjeta-verde { background:linear-gradient(135deg,#2ECC71,#27AE60); color:white; padding:18px; border-radius:18px; text-align:center; font-size:20px; font-weight:bold; }
.tarjeta-amarilla { background:linear-gradient(135deg,#F9E79F,#F1C40F); color:#5D4037; padding:18px; border-radius:18px; text-align:center; font-size:20px; font-weight:bold; }
.tarjeta-roja { background:linear-gradient(135deg,#F1948A,#E74C3C); color:white; padding:18px; border-radius:18px; text-align:center; font-size:20px; font-weight:bold; }
.tarjeta-azul { background:linear-gradient(135deg,#5DADE2,#2E86C1); color:white; padding:18px; border-radius:18px; text-align:center; font-size:20px; font-weight:bold; }
.caja-roja { background:#FDEDEC; border:4px solid #E74C3C; padding:18px; border-radius:16px; }
.caja-amarilla { background:#FEF9E7; border:4px solid #F1C40F; padding:18px; border-radius:16px; }
.caja-verde { background:#EAFAF1; border:4px solid #2ECC71; padding:18px; border-radius:16px; }
.caja-asistente { background:#EBF5FB; border:4px solid #2E86C1; padding:18px; border-radius:16px; }
.caja-llamada { background:#FDEDEC; border:4px solid #C0392B; padding:16px; border-radius:16px; }
.caja-grupo { background:#F4ECF7; border:4px solid #8E44AD; padding:16px; border-radius:16px; }
</style>
""", unsafe_allow_html=True)

st.title("🎓 SATE - Clasifica Estudios 🎓")
st.markdown("<h3 style='text-align:center;'>🟢 😃 Bien &nbsp;|&nbsp; 🟡 😐 Regular &nbsp;|&nbsp; 🔴 😢 Mal</h3>", unsafe_allow_html=True)
st.markdown("### 🗺️ GUÍA: 📚 Salón | 👩‍🎓 Estudiante | 📋 Materias | 🎛️ Simulador | 📊 Lista | 📞 Llamadas | 🤖 Asistente")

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

st.markdown("<div class='banner-azul'>📚 1️⃣ ELIGE EL SALÓN 📚<br><span style='font-size:17px;'>🏫 Aquí eliges el semestre y el grupo</span></div>", unsafe_allow_html=True)
st.write("")
c1,c2=st.columns(2)
with c1: grado_sel=st.selectbox("📅 Semestre", ["Primero","Tercero","Quinto"], key="grado_sel")
with c2: grupo_sel=st.selectbox("🏫 Grupo", ["A","B","C","D"], key="grupo_sel")
salon_sel=f"{grado_sel} {grupo_sel}"
filtrados=datos[datos["salon"]==salon_sel].copy()
c_rojo=len(filtrados[filtrados["semaforo"]=="🔴 ROJO"]); c_ama=len(filtrados[filtrados["semaforo"]=="🟡 AMARILLO"]); c_ver=len(filtrados[filtrados["semaforo"]=="🟢 VERDE"])
k1,k2,k3,k4=st.columns(4)
with k1: st.markdown(f"<div class='tarjeta-azul'>📚 {salon_sel}<br>👥 20 alumnos</div>", unsafe_allow_html=True)
with k2: st.markdown(f"<div class='tarjeta-roja'>🔴 😢 ROJO - MAL<br>{c_rojo} alumnos</div>", unsafe_allow_html=True)
with k3: st.markdown(f"<div class='tarjeta-amarilla'>🟡 😐 AMARILLO - REGULAR<br>{c_ama} alumnos</div>", unsafe_allow_html=True)
with k4: st.markdown(f"<div class='tarjeta-verde'>🟢 😃 VERDE - BIEN<br>{c_ver} alumnos</div>", unsafe_allow_html=True)
st.write("")

st.markdown("<div class='banner-morado'>👩‍🎓 2️⃣ ELIGE AL ESTUDIANTE 👨‍🎓<br><span style='font-size:17px;'>🔍 Aquí eliges a quién quieres revisar - Fíjate en su matrícula</span></div>", unsafe_allow_html=True)
st.write("")
opciones_alumno = [f"{row['matricula']} | {row['nombre']} | {row['salon']}" for _, row in filtrados.iterrows()]
alumno_elegido = st.selectbox("🔍 Busca al alumno", opciones_alumno, key=f"alumno_{salon_sel}")
matricula_elegida = alumno_elegido.split(" | ")[0]
alumno = datos[datos["matricula"]==matricula_elegida].iloc[0]
mis_personales = llamadas_personales(alumno["matricula"])
mis_grupo = llamadas_grupo(alumno["salon"])

tab1,tab2,tab3,tab4,tab5=st.tabs(["📋 📚 DATOS + MATERIAS","🎛️ 🎮 SIMULADOR","📊 👥 LOS 20 DEL SALÓN","📞 ⚠️ LLAMADAS DE ATENCIÓN","🤖 💬 MINI ASISTENTE"])

with tab1:
    st.markdown("<div class='banner-materias'>📋 📚 DATOS ORIGINALES + MATERIAS A COLOR 📚 📋<br><span style='font-size:16px;'>🔒 NO se tocan | 🔴 Reprobada | 🟡 Regular | 🟢 Bien</span></div>", unsafe_allow_html=True)
    st.write(f"### 👩‍🎓 {alumno['nombre']} | 📚 {salon_sel} | 🪪 {alumno['matricula']} | ⭐ {alumno['calificacion']} | {alumno['semaforo']} | 📞 Personales: {len(mis_personales)} | 👥 Grupo: {len(mis_grupo)}")
    cols=st.columns(3)
    for idx, mat in enumerate(MATERIAS):
        nota=alumno[mat]; colr=color_materia(nota)
        clase="tarjeta-roja" if "ROJO" in colr else "tarjeta-amarilla" if "AMARILLO" in colr else "tarjeta-verde"
        cara="😢 🔴" if "ROJO" in colr else "😐 🟡" if "AMARILLO" in colr else "😃 🟢"
        with cols[idx%3]:
            st.markdown(f"<div class='{clase}'>{EMOJIS[mat]} {mat}<br>{cara}<br>Calificación: {nota}<br>{colr}</div>", unsafe_allow_html=True)
            st.write("")
    a1,a2,a3,a4=st.columns(4)
    a1.metric("⭐ Promedio Original", alumno["calificacion"]); a2.metric("✅ Asistencia Original", f"{alumno['asistencia']}%"); a3.metric("📝 Tareas Originales", f"{alumno['tareas']}%"); a4.metric("❌ Faltas Originales", alumno["faltas"])
    if "ROJO" in alumno["semaforo"]: st.markdown(f"<div class='caja-roja'><b>🔴 😢 EN GENERAL VA MAL</b><br>{alumno['recomendacion']}</div>", unsafe_allow_html=True)
    elif "AMARILLO" in alumno["semaforo"]: st.markdown(f"<div class='caja-amarilla'><b>🟡 😐 EN GENERAL VA REGULAR</b><br>{alumno['recomendacion']}</div>", unsafe_allow_html=True)
    else: st.markdown(f"<div class='caja-verde'><b>🟢 😃 EN GENERAL VA BIEN</b><br>{alumno['recomendacion']}</div>", unsafe_allow_html=True)
    st.write("")
    st.markdown("### 👤 📞 LLAMADAS PERSONALES - SOLO DE ESTE ALUMNO")
    if len(mis_personales)==0: st.success("✅ Este alumno NO tiene llamadas personales. ¡Muy bien! 🎉")
    else:
        for l in mis_personales:
            st.markdown(f"<div class='caja-llamada'>👤 PERSONAL 📞 <b>{l['fecha']} - {l['tipo']}</b> | 👩‍🏫 {l['quien']}<br>📝 {l['motivo']} | ✍️ {l['detalle']}<br>📌 {l['accion']}</div>", unsafe_allow_html=True)
            st.write("")
    st.markdown("### 👥 LLAMADAS DE GRUPO - PARA TODO SU SALÓN")
    if len(mis_grupo)==0: st.info("No hay llamadas para todo el grupo.")
    else:
        for l in mis_grupo:
            st.markdown(f"<div class='caja-grupo'>👥 GRUPO 📞 <b>{l['fecha']} - {l['tipo']}</b> | 👩‍🏫 {l['quien']}<br>📝 {l['motivo']} | ✍️ {l['detalle']}<br>📌 {l['accion']}</div>", unsafe_allow_html=True)
            st.write("")

with tab2:
    st.markdown("<div class='banner-naranja'>🎛️ 🎮 SIMULADOR - ¡A JUGAR A MOVER CALIFICACIONES! 🎮 🎛️<br><span style='font-size:16px;'>🖱️ Mueve las barritas. El original NO se borra.</span></div>", unsafe_allow_html=True)
    st.write("")
    nuevos={}
    cols2=st.columns(3)
    for idx, mat in enumerate(MATERIAS):
        with cols2[idx%3]:
            nuevos[mat]=st.slider(f"🎲 {EMOJIS[mat]} {mat}", 0.0, 10.0, float(alumno[mat]), 0.1, key=f"sim_{mat}_{alumno['matricula']}")
    asi_sim=st.slider("✅ Asistencia simulada %", 0, 100, int(alumno["asistencia"]), key=f"asi_{alumno['matricula']}")
    fal_sim=st.slider("❌ Faltas simuladas", 0, 30, int(alumno["faltas"]), key=f"fal_{alumno['matricula']}")
    prom_sim=round(sum(nuevos.values())/len(nuevos),1)
    color_sim=semaforo_general(prom_sim, asi_sim, fal_sim)
    st.markdown(f"### 🎯 Promedio Simulado: {prom_sim} | Resultado: {color_sim}")
    st.write(f"📊 Antes: Promedio {alumno['calificacion']} | Asistencia {alumno['asistencia']}% | Faltas {alumno['faltas']} ➡️ Ahora: {prom_sim} | {asi_sim}% | {fal_sim}")
    for mat, nota in nuevos.items(): st.write(f"{color_materia(nota)} {EMOJIS[mat]} {mat}: {nota}")
    if "ROJO" in color_sim:
        st.markdown(f"<div class='caja-roja'><b>🔴 😢 SE VA A ROJO - 🚨 MANDAR A DIRECCIÓN</b><br>1. 📄 Mandar reporte a Dirección / Tutoría<br>2. 📞 Llamar a papás<br>3. 📝 Plan urgente<br>4. 📅 Seguimiento semanal</div>", unsafe_allow_html=True)
        st.text_area("✉️ Mensaje listo para copiar y mandar a Dirección:", f"ALERTA DIRECCIÓN: {alumno['nombre']} - {salon_sel} - {alumno['matricula']} en ROJO. Promedio simulado: {prom_sim}, Asistencia: {asi_sim}%, Faltas: {fal_sim}. Se solicita intervención.", height=90)
    elif "AMARILLO" in color_sim:
        st.markdown(f"<div class='caja-amarilla'><b>🟡 😐 SE QUEDA EN AMARILLO - 👩‍🏫 LO MANEJA EL DOCENTE</b><br>1. 💬 Hablar con el alumno<br>2. 📚 Asesoría 30 min<br>3. ✍️ Compromiso de tareas y asistencia<br>4. ⏰ Revisar en 2 semanas, si no mejora pasa a ROJO</div>", unsafe_allow_html=True)
    else:
        st.markdown(f"<div class='caja-verde'><b>🟢 😃 SE QUEDA EN VERDE - 🎉 TODO BIEN</b><br>1. 👏 Felicitarlo<br>2. 🤝 Puede ayudar a compañeros<br>3. ✅ Seguimiento normal</div>", unsafe_allow_html=True)

with tab3:
    st.markdown("<div class='banner-verde'>📊 👥 LOS 20 DEL SALÓN 👥 📊<br><span style='font-size:16px;'>👀 Todos con sus colores por materia</span></div>", unsafe_allow_html=True)
    st.write("")
    filtro=st.selectbox("🎨 Filtrar por color", ["👀 Todos","🔴 ROJO","🟡 AMARILLO","🟢 VERDE"])
    mapa={"👀 Todos":None,"🔴 ROJO":"🔴 ROJO","🟡 AMARILLO":"🟡 AMARILLO","🟢 VERDE":"🟢 VERDE"}
    mostrar=filtrados if mapa[filtro] is None else filtrados[filtrados["semaforo"]==mapa[filtro]]
    def pintar(row):
        if "ROJO" in row["semaforo"]: c="background-color:#FADBD8"
        elif "AMARILLO" in row["semaforo"]: c="background-color:#FEF9E7"
        else: c="background-color:#D5F5E3"
        return [c]*len(row)
    mostrar2=mostrar.copy()
    mostrar2["👤 Llamadas Personales"] = mostrar2["matricula"].apply(lambda m: len(llamadas_personales(m)))
    st.dataframe(mostrar2[["matricula","nombre","salon","calificacion"]+MATERIAS+["asistencia","tareas","faltas","semaforo","👤 Llamadas Personales","recomendacion"]].style.apply(pintar, axis=1), use_container_width=True)
    st.write(f"🔴 En ROJO mandar a Dirección: {c_rojo} | 🟡 En AMARILLO maneja el docente: {c_ama} | 🟢 En VERDE todo bien: {c_ver}")

with tab4:
    st.markdown("<div class='banner-llamada'>📞 ⚠️ LLAMADAS DE ATENCIÓN ⚠️ 📞<br><span style='font-size:16px;'>Aquí se registra y se guarda directo en el archivo del estudiante</span></div>", unsafe_allow_html=True)
    st.write("")
    para_quien = st.radio("🎯 ¿Para quién es esta llamada?", ["👤 Personal - Solo para este alumno", "👥 Todo el Grupo - Para todo el salón"])
    para_valor = "👤 Personal" if "Personal" in para_quien else "👥 Todo el Grupo"
    if "Personal" in para_quien:
        st.success(f"👤 Se guardará SOLO en el archivo de: **{alumno['nombre']} - 🪪 {alumno['matricula']} - 📚 {salon_sel}**. A ningún otro alumno le va a aparecer.")
    else:
        st.info(f"👥 Se guardará para TODO el grupo **{salon_sel}**. Les va a aparecer a los 20 de ese salón, pero NO a otros salones.")
    col_f1, col_f2 = st.columns(2)
    with col_f1:
        fecha_llamada = st.date_input("📅 Fecha de la llamada", value=date.today())
        tipo_llamada = st.selectbox("⚠️ Tipo de llamada", ["📞 1ra Llamada - Leve", "📞📞 2da Llamada - Media", "🚨 3ra Llamada - Grave / A Dirección", "📞 Llamada a Papás / Tutor"])
    with col_f2:
        quien_llamada = st.selectbox("👩‍🏫 ¿Quién la pone?", ["Docente", "Tutoría", "Dirección", "Orientación"])
        motivo_llamada = st.selectbox("📝 Motivo", ["No entrega tareas", "Faltas sin justificar", "Mala conducta en clase", "No entra a clase", "Baja calificación", "Falta de respeto", "Uso de celular", "Otro motivo"])
    detalle_llamada = st.text_area("✍️ Escribe qué pasó (detalle):", placeholder="Ej: No entregó tareas de Matemáticas 3 veces...")
    accion_llamada = st.selectbox("📌 ¿Qué se va a hacer?", ["Hablar con el alumno", "Citar a papás", "Mandar a Dirección", "Compromiso firmado", "Seguimiento semanal"])
    if st.button("💾 GUARDAR LLAMADA EN SU ARCHIVO 📞", use_container_width=True):
        if not detalle_llamada.strip():
            st.warning("✍️ Escribe primero qué pasó para guardarla.")
        else:
            nueva = {"matricula": alumno["matricula"], "nombre": alumno["nombre"], "salon": salon_sel, "grado": alumno["grado"], "grupo": alumno["grupo"], "para": para_valor, "fecha": str(fecha_llamada), "tipo": tipo_llamada, "quien": quien_llamada, "motivo": motivo_llamada, "detalle": detalle_llamada, "accion": accion_llamada}
            st.session_state.llamadas.append(nueva)
            st.success(f"✅ ¡Guardada como {para_valor}!")
            st.rerun()
    st.divider()
    st.markdown(f"### 📂 Archivo de {alumno['nombre']} - 🪪 {alumno['matricula']} | 👤 Personales: {len(mis_personales)} | 👥 Grupo: {len(mis_grupo)}")
    for l in mis_personales:
        st.markdown(f"<div class='caja-llamada'>👤 PERSONAL 📞 {l['fecha']} - {l['tipo']} | {l['quien']}<br>📝 {l['motivo']} | ✍️ {l['detalle']}<br>📌 {l['accion']}</div>", unsafe_allow_html=True)
        st.write("")
    for l in mis_grupo:
        st.markdown(f"<div class='caja-grupo'>👥 GRUPO 📞 {l['fecha']} - {l['tipo']} | {l['quien']}<br>📝 {l['motivo']} | ✍️ {l['detalle']}<br>📌 {l['accion']}</div>", unsafe_allow_html=True)
        st.write("")
    if st.button("🗑️ Borrar TODAS las llamadas PERSONALES de este alumno"):
        st.session_state.llamadas = [l for l in st.session_state.llamadas if not (l["para"]=="👤 Personal" and l["matricula"]==alumno["matricula"])]
        st.success("Borradas las personales de este alumno.")
        st.rerun()
    st.divider()
    st.markdown("### 📞 Todas las llamadas guardadas")
    if len(st.session_state.llamadas)==0:
        st.info("Todavía no hay llamadas guardadas.")
    else:
        df_llamadas = pd.DataFrame(st.session_state.llamadas)
        st.dataframe(df_llamadas[["fecha","nombre","salon","matricula","para","tipo","quien","motivo","accion"]], use_container_width=True)
        st.download_button("⬇️ Descargar todas las llamadas en CSV", df_llamadas.to_csv(index=False).encode("utf-8"), "llamadas_de_atencion_sate.csv", "text/csv")

with tab5:
    st.markdown("<div class='banner-robot'>🤖 💬 MINI ASISTENTE SATE 💬 🤖<br><span style='font-size:16px;'>👋 ¡Hola! Soy tu robot ayudante. Pregúntame de cualquier alumno, salón, materia o sus llamadas</span></div>", unsafe_allow_html=True)
    st.write("")
    st.markdown("<div class='caja-asistente'><b>🤖💡 ¿Qué puedo hacer?</b><br>✅ 🔍 Buscar un alumno por su nombre<br>✅ 📚 Decirte de qué salón, semestre y grupo es<br>✅ 📋 Decirte cómo va en cada materia con su color<br>✅ 📞 Decirte cuántas llamadas personales y de grupo tiene</div>", unsafe_allow_html=True)
    st.write("**✍️ Ejemplos:** 👉 ¿Cómo va Ana de Primero A en Matemáticas? &nbsp;|&nbsp; 👉 ¿Cuántas llamadas tiene Luis de Tercero B? &nbsp;|&nbsp; 👉 ¿Quiénes están en rojo en Quinto D?")
    pregunta=st.text_input("💬 Escribe tu pregunta aquí:", placeholder="Ej: ¿Cuántas llamadas tiene Ana de Primero A?")
    if st.button("🤖 Preguntar al Mini Asistente"):
        if not pregunta.strip(): st.warning("🤖 Escríbeme una pregunta primero 😊")
        else:
            p=pregunta.lower()
            salon_encontrado=None
            for grado in ["primero","tercero","quinto"]:
                for grupo in ["a","b","c","d"]:
                    if f"{grado} {grupo}" in p: salon_encontrado=f"{grado.capitalize()} {grupo.upper()}"
            materia_encontrada=None
            for mat in MATERIAS:
                if mat.lower() in p: materia_encontrada=mat
            alumno_encontrado=None
            for _, row in datos.iterrows():
                if row["nombre"].split()[0].lower() in p:
                    if salon_encontrado is None or row["salon"]==salon_encontrado:
                        alumno_encontrado=row; break
            if alumno_encontrado is not None:
                a=alumno_encontrado
                ll_p = llamadas_personales(a["matricula"])
                ll_g = llamadas_grupo(a["salon"])
                st.success(f"🤖 **{a['nombre']}** es de **📚 {a['salon']}** (Semestre {a['grado']}, Grupo {a['grupo']}) - 🪪 {a['matricula']}")
                st.write(f"⭐ Promedio {a['calificacion']} | {a['semaforo']} | ✅ {a['asistencia']}% | 📝 {a['tareas']}% | ❌ {a['faltas']} faltas | 👤 {len(ll_p)} personales | 👥 {len(ll_g)} de grupo")
                if "llamada" in p:
                    if len(ll_p)==0: st.success("✅ No tiene llamadas personales.")
                    else:
                        st.warning(f"⚠️ Tiene {len(ll_p)} personal(es):")
                        for l in ll_p: st.write(f"- 👤 📞 {l['fecha']} - {l['tipo']} - {l['motivo']} - {l['detalle']}")
                    if len(ll_g)>0:
                        st.write("👥 De grupo:")
                        for l in ll_g: st.write(f"- 👥 📞 {l['fecha']} - {l['motivo']}")
                elif materia_encontrada:
                    nota=a[materia_encontrada]; colr=color_materia(nota)
                    if "ROJO" in colr: st.error(f"🔴 😢 En **{EMOJIS[materia_encontrada]} {materia_encontrada}** va MAL: **{nota}**")
                    elif "AMARILLO" in colr: st.warning(f"🟡 😐 En **{EMOJIS[materia_encontrada]} {materia_encontrada}** va REGULAR: **{nota}**")
                    else: st.success(f"🟢 😃 En **{EMOJIS[materia_encontrada]} {materia_encontrada}** va BIEN: **{nota}**")
                else:
                    st.write(f"💡 {a['recomendacion']}")
                    for mat in MATERIAS: st.write(f"{color_materia(a[mat])} {EMOJIS[mat]} {mat}: {a[mat]}")
            elif salon_encontrado is not None and ("rojo" in p or "amarillo" in p or "verde" in p):
                color_buscar="🔴 ROJO" if "rojo" in p else "🟡 AMARILLO" if "amarillo" in p else "🟢 VERDE"
                sub=datos[(datos["salon"]==salon_encontrado)&(datos["semaforo"]==color_buscar)]
                st.success(f"🤖 En **📚 {salon_encontrado}** hay **{len(sub)} en {color_buscar}**:")
                for _, r in sub.iterrows(): st.write(f"- 👩‍🎓 {r['nombre']} - ⭐ {r['calificacion']} - 🪪 {r['matricula']}")
            elif salon_encontrado is not None and "llamada" in p:
                subs=[l for l in st.session_state.llamadas if l["salon"]==salon_encontrado]
                st.success(f"🤖 En {salon_encontrado} hay {len(subs)} llamadas.")
                for l in subs: st.write(f"- {l['para']} - {l['nombre']} - {l['fecha']} - {l['motivo']}")
            else: st.info("🤖 Prueba: *¿Cuántas llamadas tiene Ana de Primero A?*")

st.divider()
st.markdown("<div class='banner-verde'>🏆 📊 RESUMEN DE LOS 12 SALONES 📊 🏆</div>", unsafe_allow_html=True)
st.write("")
resumen=datos.groupby(["salon","semaforo"]).size().unstack(fill_value=0)
for col in ["🔴 ROJO","🟡 AMARILLO","🟢 VERDE"]:
    if col not in resumen.columns: resumen[col]=0
st.dataframe(resumen[["🔴 ROJO","🟡 AMARILLO","🟢 VERDE"]], use_container_width=True)
st.caption("SATE | TODO TODO INTEGRADO | 12 Salones x 20 = 240 | 📚 Salón | 👩‍🎓 Estudiante | 📋 Materias | 🎛️ Simulador | 📊 Lista | 📞 Llamadas | 🤖 Asistente")
