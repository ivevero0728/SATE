import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="SATE - Clasifica Estudios", page_icon="🎓", layout="wide")

# =========================================================
# 🎨 TEMA CON TODO EL COLOR + SÍMBOLOS
# =========================================================
st.markdown("""
<style>
.stApp { background: linear-gradient(180deg, #E8F8F5 0%, #FEF9E7 45%, #FDEDEC 100%); }
h1 { color:#1B5E20 !important; text-align:center; font-size:44px !important; }
.banner-azul { background:linear-gradient(135deg,#5DADE2,#2E86C1); color:white; padding:20px; border-radius:20px; text-align:center; font-size:28px; font-weight:bold; box-shadow:0 4px 12px rgba(0,0,0,0.2); }
.banner-morado { background:linear-gradient(135deg,#BB8FCE,#8E44AD); color:white; padding:20px; border-radius:20px; text-align:center; font-size:28px; font-weight:bold; box-shadow:0 4px 12px rgba(0,0,0,0.2); }
.banner-naranja { background:linear-gradient(135deg,#F5B041,#E67E22); color:white; padding:20px; border-radius:20px; text-align:center; font-size:28px; font-weight:bold; box-shadow:0 4px 12px rgba(0,0,0,0.2); }
.banner-verde { background:linear-gradient(135deg,#58D68D,#27AE60); color:white; padding:20px; border-radius:20px; text-align:center; font-size:28px; font-weight:bold; box-shadow:0 4px 12px rgba(0,0,0,0.2); }
.banner-robot { background:linear-gradient(135deg,#5DADE2,#1A5276); color:white; padding:22px; border-radius:20px; text-align:center; font-size:28px; font-weight:bold; box-shadow:0 4px 12px rgba(0,0,0,0.2); }
.banner-materias { background:linear-gradient(135deg,#F1948A,#F9E79F,#82E0AA,#85C1E9); color:#1A5276; padding:20px; border-radius:20px; text-align:center; font-size:28px; font-weight:bold; box-shadow:0 4px 12px rgba(0,0,0,0.2); }
.tarjeta-verde { background:linear-gradient(135deg,#2ECC71,#27AE60); color:white; padding:18px; border-radius:18px; text-align:center; font-size:20px; font-weight:bold; box-shadow:0 4px 10px rgba(0,0,0,0.25); }
.tarjeta-amarilla { background:linear-gradient(135deg,#F9E79F,#F1C40F); color:#5D4037; padding:18px; border-radius:18px; text-align:center; font-size:20px; font-weight:bold; box-shadow:0 4px 10px rgba(0,0,0,0.25); }
.tarjeta-roja { background:linear-gradient(135deg,#F1948A,#E74C3C); color:white; padding:18px; border-radius:18px; text-align:center; font-size:20px; font-weight:bold; box-shadow:0 4px 10px rgba(0,0,0,0.25); }
.tarjeta-azul { background:linear-gradient(135deg,#5DADE2,#2E86C1); color:white; padding:18px; border-radius:18px; text-align:center; font-size:20px; font-weight:bold; box-shadow:0 4px 10px rgba(0,0,0,0.25); }
.caja-roja { background:#FDEDEC; border:4px solid #E74C3C; padding:18px; border-radius:16px; }
.caja-amarilla { background:#FEF9E7; border:4px solid #F1C40F; padding:18px; border-radius:16px; }
.caja-verde { background:#EAFAF1; border:4px solid #2ECC71; padding:18px; border-radius:16px; }
.caja-asistente { background:#EBF5FB; border:4px solid #2E86C1; padding:18px; border-radius:16px; }
</style>
""", unsafe_allow_html=True)

st.title("🎓 SATE - Clasifica Estudios 🎓")
st.markdown("<h3 style='text-align:center;'>🟢 😃 Bien &nbsp;|&nbsp; 🟡 😐 Regular &nbsp;|&nbsp; 🔴 😢 Mal</h3>", unsafe_allow_html=True)
st.markdown("### 🗺️ GUÍA RÁPIDA PARA QUE NO TE PIERDAS: &nbsp; 📚 Salón &nbsp;|&nbsp; 👩‍🎓 Estudiante &nbsp;|&nbsp; 📋 Materias &nbsp;|&nbsp; 🎛️ Simulador &nbsp;|&nbsp; 📊 Lista &nbsp;|&nbsp; 🤖 Asistente")

# =========================================================
# 📚 MATERIAS + FUNCIONES DE COLOR
# =========================================================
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
    elif color=="🟡 AMARILLO": return "🟡 LO MANEJA EL DOCENTE | Asesoría 30 min, compromiso de asistencia y tareas. Si en 2 semanas no mejora, pasa a ROJO"
    else: return "🟢 TODO BIEN | Felicitarlo, puede ayudar a compañeros, seguimiento normal"

# =========================================================
# 👥 ESTUDIANTES INTEGRADOS: 12 SALONES x 20 ALUMNOS = 240
# =========================================================
@st.cache_data
def crear_datos():
    np.random.seed(42)
    lista=[]
    salones=[("Primero","A"),("Primero","B"),("Primero","C"),("Primero","D"),
             ("Tercero","A"),("Tercero","B"),("Tercero","C"),("Tercero","D"),
             ("Quinto","A"),("Quinto","B"),("Quinto","C"),("Quinto","D")]
    nombres=["Ana","Luis","Maria","Carlos","Sofia","Diego","Valeria","Juan","Camila","Pedro","Lucia","Miguel","Daniela","Jorge","Fernanda","Alejandro","Paola","Ricardo","Andrea","Gabriela"]
    apellidos=["Garcia","Lopez","Martinez","Hernandez","Gonzalez","Perez","Rodriguez","Sanchez","Ramirez","Torres"]
    for grado,grupo in salones:
        for i in range(1,21):
            asist=int(np.random.randint(50,101)); tareas=int(np.random.randint(40,101)); faltas=int(np.random.randint(0,15))
            fila={"matricula":f"{grado[:3].upper()}-{grupo}-{i:02d}",
                  "nombre":f"{nombres[i-1]} {apellidos[np.random.randint(0,10)]}",
                  "grado":grado,"grupo":grupo,"salon":f"{grado} {grupo}",
                  "asistencia":asist,"tareas":tareas,"faltas":faltas}
            notas=[]
            for mat in MATERIAS:
                c=round(np.random.uniform(4.0,10.0),1); fila[mat]=c; notas.append(c)
            fila["calificacion"]=round(sum(notas)/len(notas),1)
            lista.append(fila)
    return pd.DataFrame(lista)

datos=crear_datos()
datos["semaforo"]=datos.apply(lambda r: semaforo_general(r["calificacion"],r["asistencia"],r["faltas"]),axis=1)
datos["recomendacion"]=datos["semaforo"].apply(recomendacion)

# =========================================================
# 📚 SECCIÓN 1: SALÓN
# =========================================================
st.markdown("<div class='banner-azul'>📚 1️⃣ ELIGE EL SALÓN 📚<br><span style='font-size:17px;'>🏫 Aquí eliges el semestre y el grupo</span></div>", unsafe_allow_html=True)
st.write("")
c1,c2=st.columns(2)
with c1: grado_sel=st.selectbox("📅 Semestre", ["Primero","Tercero","Quinto"])
with c2: grupo_sel=st.selectbox("🏫 Grupo", ["A","B","C","D"])
salon_sel=f"{grado_sel} {grupo_sel}"
filtrados=datos[datos["salon"]==salon_sel].copy()
c_rojo=len(filtrados[filtrados["semaforo"]=="🔴 ROJO"]); c_ama=len(filtrados[filtrados["semaforo"]=="🟡 AMARILLO"]); c_ver=len(filtrados[filtrados["semaforo"]=="🟢 VERDE"])
k1,k2,k3,k4=st.columns(4)
with k1: st.markdown(f"<div class='tarjeta-azul'>📚 {salon_sel}<br>👥 20 alumnos</div>", unsafe_allow_html=True)
with k2: st.markdown(f"<div class='tarjeta-roja'>🔴 😢 ROJO - MAL<br>{c_rojo} alumnos</div>", unsafe_allow_html=True)
with k3: st.markdown(f"<div class='tarjeta-amarilla'>🟡 😐 AMARILLO - REGULAR<br>{c_ama} alumnos</div>", unsafe_allow_html=True)
with k4: st.markdown(f"<div class='tarjeta-verde'>🟢 😃 VERDE - BIEN<br>{c_ver} alumnos</div>", unsafe_allow_html=True)
st.write("")

# =========================================================
# 👩‍🎓 SECCIÓN 2: ESTUDIANTE
# =========================================================
st.markdown("<div class='banner-morado'>👩‍🎓 2️⃣ ELIGE AL ESTUDIANTE 👨‍🎓<br><span style='font-size:17px;'>🔍 Aquí eliges a quién quieres revisar</span></div>", unsafe_allow_html=True)
st.write("")
alumno_nombre=st.selectbox("🔍 Busca al alumno", filtrados["nombre"].tolist())
alumno=filtrados[filtrados["nombre"]==alumno_nombre].iloc[0]

tab1,tab2,tab3,tab4=st.tabs(["📋 📚 DATOS ORIGINALES + MATERIAS","🎛️ 🎮 SIMULADOR","📊 👥 LOS 20 DEL SALÓN","🤖 💬 MINI ASISTENTE"])

# =========================================================
# 📋 SECCIÓN 3: DATOS ORIGINALES + MATERIAS A COLOR
# =========================================================
with tab1:
    st.markdown("<div class='banner-materias'>📋 📚 DATOS ORIGINALES + MATERIAS A COLOR 📚 📋<br><span style='font-size:16px;'>🔒 Estos datos NO se tocan, son tu respaldo real &nbsp;|&nbsp; 🔴 Reprobada &nbsp;|&nbsp; 🟡 Regular &nbsp;|&nbsp; 🟢 Bien</span></div>", unsafe_allow_html=True)
    st.write(f"### 👩‍🎓 {alumno['nombre']} &nbsp;|&nbsp; 📚 {salon_sel} &nbsp;|&nbsp; 🪪 {alumno['matricula']} &nbsp;|&nbsp; ⭐ Promedio Original {alumno['calificacion']} &nbsp;|&nbsp; {alumno['semaforo']}")
    cols=st.columns(3)
    for idx, mat in enumerate(MATERIAS):
        nota=alumno[mat]; colr=color_materia(nota)
        clase="tarjeta-roja" if "ROJO" in colr else "tarjeta-amarilla" if "AMARILLO" in colr else "tarjeta-verde"
        cara="😢 🔴" if "ROJO" in colr else "😐 🟡" if "AMARILLO" in colr else "😃 🟢"
        with cols[idx%3]:
            st.markdown(f"<div class='{clase}'>{EMOJIS[mat]} {mat}<br>{cara}<br>Calificación: {nota}<br>{colr}</div>", unsafe_allow_html=True)
            st.write("")
    a1,a2,a3,a4=st.columns(4)
    a1.metric("⭐ Promedio Original", alumno["calificacion"])
    a2.metric("✅ Asistencia Original", f"{alumno['asistencia']}%")
    a3.metric("📝 Tareas Originales", f"{alumno['tareas']}%")
    a4.metric("❌ Faltas Originales", alumno["faltas"])
    if "ROJO" in alumno["semaforo"]:
        st.markdown(f"<div class='caja-roja'><b>🔴 😢 EN GENERAL VA MAL</b><br>{alumno['recomendacion']}</div>", unsafe_allow_html=True)
    elif "AMARILLO" in alumno["semaforo"]:
        st.markdown(f"<div class='caja-amarilla'><b>🟡 😐 EN GENERAL VA REGULAR</b><br>{alumno['recomendacion']}</div>", unsafe_allow_html=True)
    else:
        st.markdown(f"<div class='caja-verde'><b>🟢 😃 EN GENERAL VA BIEN</b><br>{alumno['recomendacion']}</div>", unsafe_allow_html=True)

# =========================================================
# 🎛️ SECCIÓN 4: SIMULADOR A COLOR
# =========================================================
with tab2:
    st.markdown("<div class='banner-naranja'>🎛️ 🎮 SIMULADOR - ¡A JUGAR A MOVER CALIFICACIONES! 🎮 🎛️<br><span style='font-size:16px;'>🖱️ Mueve las barritas y mira cómo cambia el color. El original NO se borra.</span></div>", unsafe_allow_html=True)
    st.write("")
    nuevos={}
    cols2=st.columns(3)
    for idx, mat in enumerate(MATERIAS):
        with cols2[idx%3]:
            nuevos[mat]=st.slider(f"🎲 {EMOJIS[mat]} {mat}", 0.0, 10.0, float(alumno[mat]), 0.1, key=f"sim_{mat}")
    asi_sim=st.slider("✅ Asistencia simulada %", 0, 100, int(alumno["asistencia"]))
    fal_sim=st.slider("❌ Faltas simuladas", 0, 30, int(alumno["faltas"]))
    prom_sim=round(sum(nuevos.values())/len(nuevos),1)
    color_sim=semaforo_general(prom_sim, asi_sim, fal_sim)
    st.markdown(f"### 🎯 Promedio Simulado: {prom_sim} &nbsp;|&nbsp; Resultado: {color_sim}")
    st.write(f"📊 Antes: Promedio {alumno['calificacion']} | Asistencia {alumno['asistencia']}% | Faltas {alumno['faltas']} ➡️ Ahora: Promedio {prom_sim} | Asistencia {asi_sim}% | Faltas {fal_sim}")
    for mat, nota in nuevos.items():
        st.write(f"{color_materia(nota)} {EMOJIS[mat]} {mat}: {nota}")
    if "ROJO" in color_sim:
        st.markdown(f"<div class='caja-roja'><b>🔴 😢 SE VA A ROJO - 🚨 MANDAR A DIRECCIÓN</b><br>1. 📄 Mandar reporte a Dirección / Tutoría<br>2. 📞 Llamar a papás<br>3. 📝 Plan urgente<br>4. 📅 Seguimiento semanal</div>", unsafe_allow_html=True)
        st.text_area("✉️ Mensaje listo para copiar y mandar a Dirección:", f"ALERTA DIRECCIÓN: {alumno['nombre']} - {salon_sel} - {alumno['matricula']} en ROJO. Promedio simulado: {prom_sim}, Asistencia: {asi_sim}%, Faltas: {fal_sim}. Se solicita intervención de Dirección.", height=90)
    elif "AMARILLO" in color_sim:
        st.markdown(f"<div class='caja-amarilla'><b>🟡 😐 SE QUEDA EN AMARILLO - 👩‍🏫 LO MANEJA EL DOCENTE</b><br>1. 💬 Hablar con el alumno<br>2. 📚 Asesoría 30 min<br>3. ✍️ Compromiso de tareas y asistencia<br>4. ⏰ Revisar en 2 semanas, si no mejora pasa a ROJO</div>", unsafe_allow_html=True)
    else:
        st.markdown(f"<div class='caja-verde'><b>🟢 😃 SE QUEDA EN VERDE - 🎉 TODO BIEN</b><br>1. 👏 Felicitarlo<br>2. 🤝 Puede ayudar a compañeros<br>3. ✅ Seguimiento normal</div>", unsafe_allow_html=True)

# =========================================================
# 📊 SECCIÓN 5: LOS 20 DEL SALÓN
# =========================================================
with tab3:
    st.markdown("<div class='banner-verde'>📊 👥 LOS 20 DEL SALÓN 👥 📊<br><span style='font-size:16px;'>👀 Aquí están todos los alumnos de este salón con sus colores por materia</span></div>", unsafe_allow_html=True)
    st.write("")
    filtro=st.selectbox("🎨 Filtrar por color", ["👀 Todos","🔴 ROJO","🟡 AMARILLO","🟢 VERDE"])
    mapa={"👀 Todos":None,"🔴 ROJO":"🔴 ROJO","🟡 AMARILLO":"🟡 AMARILLO","🟢 VERDE":"🟢 VERDE"}
    mostrar=filtrados if mapa[filtro] is None else filtrados[filtrados["semaforo"]==mapa[filtro]]
    def pintar(row):
        if "ROJO" in row["semaforo"]: c="background-color:#FADBD8"
        elif "AMARILLO" in row["semaforo"]: c="background-color:#FEF9E7"
        else: c="background-color:#D5F5E3"
        return [c]*len(row)
    st.dataframe(mostrar[["matricula","nombre","salon","calificacion"]+MATERIAS+["asistencia","tareas","faltas","semaforo","recomendacion"]].style.apply(pintar, axis=1), use_container_width=True)
    st.write(f"🔴 En ROJO mandar a Dirección: {c_rojo} &nbsp;|&nbsp; 🟡 En AMARILLO maneja el docente: {c_ama} &nbsp;|&nbsp; 🟢 En VERDE todo bien: {c_ver}")

# =========================================================
# 🤖 SECCIÓN 6: MINI ASISTENTE
# =========================================================
with tab4:
    st.markdown("<div class='banner-robot'>🤖 💬 MINI ASISTENTE SATE 💬 🤖<br><span style='font-size:16px;'>👋 ¡Hola! Soy tu robot ayudante. Pregúntame de cualquier alumno, salón o materia.</span></div>", unsafe_allow_html=True)
    st.write("")
    st.markdown("<div class='caja-asistente'><b>🤖💡 ¿Qué puedo hacer por ti?</b><br>✅ 🔍 Buscar un alumno por su nombre<br>✅ 📚 Decirte de qué salón, semestre y grupo es<br>✅ 📋 Decirte cómo va en cada materia con su color<br>✅ 🎨 Decirte quiénes están en rojo, amarillo o verde en un salón</div>", unsafe_allow_html=True)
    st.write("**✍️ Ejemplos para copiar y pegar:**")
    st.write("👉 ¿Cómo va Ana de Primero A en Matemáticas?")
    st.write("👉 ¿Quiénes están en rojo en Tercero B?")
    st.write("👉 ¿Cómo va Luis de Quinto D?")
    st.write("👉 ¿Cuántos en amarillo hay en Primero C?")
    pregunta=st.text_input("💬 Escribe tu pregunta aquí:", placeholder="Ej: ¿Cómo va Ana de Primero A en Matemáticas?")
    if st.button("🤖 Preguntar al Mini Asistente"):
        if not pregunta.strip():
            st.warning("🤖 Escríbeme una pregunta primero 😊")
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
                if materia_encontrada:
                    nota=a[materia_encontrada]; colr=color_materia(nota)
                    st.success(f"🤖 **{a['nombre']}** es de **📚 {a['salon']}** (Semestre {a['grado']}, Grupo {a['grupo']}) - 🪪 {a['matricula']}")
                    if "ROJO" in colr: st.error(f"🔴 😢 En **{EMOJIS[materia_encontrada]} {materia_encontrada}** va MAL: **{nota}** - REPROBADA")
                    elif "AMARILLO" in colr: st.warning(f"🟡 😐 En **{EMOJIS[materia_encontrada]} {materia_encontrada}** va REGULAR: **{nota}**")
                    else: st.success(f"🟢 😃 En **{EMOJIS[materia_encontrada]} {materia_encontrada}** va BIEN: **{nota}**")
                    st.write(f"⭐ Promedio general {a['calificacion']} - {a['semaforo']} | ✅ Asistencia {a['asistencia']}% | ❌ Faltas {a['faltas']}")
                    st.write("📋 Sus otras materias:")
                    for mat in MATERIAS: st.write(f"{color_materia(a[mat])} {EMOJIS[mat]} {mat}: {a[mat]}")
                else:
                    st.success(f"🤖 **{a['nombre']}** es de **📚 {a['salon']}** (Semestre {a['grado']}, Grupo {a['grupo']}) - 🪪 {a['matricula']}")
                    st.write(f"⭐ Promedio {a['calificacion']} | {a['semaforo']} | ✅ {a['asistencia']}% | 📝 {a['tareas']}% | ❌ {a['faltas']} faltas")
                    st.write(f"💡 {a['recomendacion']}")
                    for mat in MATERIAS: st.write(f"{color_materia(a[mat])} {EMOJIS[mat]} {mat}: {a[mat]}")
            elif salon_encontrado is not None and ("rojo" in p or "amarillo" in p or "verde" in p):
                color_buscar="🔴 ROJO" if "rojo" in p else "🟡 AMARILLO" if "amarillo" in p else "🟢 VERDE"
                sub=datos[(datos["salon"]==salon_encontrado)&(datos["semaforo"]==color_buscar)]
                st.success(f"🤖 En **📚 {salon_encontrado}** hay **{len(sub)} en {color_buscar}**:")
                for _, r in sub.iterrows(): st.write(f"- 👩‍🎓 {r['nombre']} - ⭐ {r['calificacion']} - 🪪 {r['matricula']}")
            elif salon_encontrado is not None:
                sub=datos[datos["salon"]==salon_encontrado]
                st.success(f"🤖 **📚 {salon_encontrado}** tiene 20 alumnos. 🔴 {len(sub[sub['semaforo']=='🔴 ROJO'])} | 🟡 {len(sub[sub['semaforo']=='🟡 AMARILLO'])} | 🟢 {len(sub[sub['semaforo']=='🟢 VERDE'])}")
                st.dataframe(sub[["nombre","calificacion","semaforo"]], use_container_width=True)
            elif "cuantos" in p or "cuántos" in p:
                st.info(f"🤖 En total son 240 alumnos: 🔴 {len(datos[datos['semaforo']=='🔴 ROJO'])} en rojo, 🟡 {len(datos[datos['semaforo']=='🟡 AMARILLO'])} en amarillo, 🟢 {len(datos[datos['semaforo']=='🟢 VERDE'])} en verde.")
            else:
                st.info("🤖 No te entendí. Prueba: *¿Cómo va Ana de Primero A en Matemáticas?*")

# =========================================================
# 🏆 RESUMEN FINAL DE LOS 12 SALONES
# =========================================================
st.divider()
st.markdown("<div class='banner-verde'>🏆 📊 RESUMEN DE LOS 12 SALONES 📊 🏆</div>", unsafe_allow_html=True)
st.write("")
resumen=datos.groupby(["salon","semaforo"]).size().unstack(fill_value=0)
for col in ["🔴 ROJO","🟡 AMARILLO","🟢 VERDE"]:
    if col not in resumen.columns: resumen[col]=0
st.dataframe(resumen[["🔴 ROJO","🟡 AMARILLO","🟢 VERDE"]], use_container_width=True)
st.caption("SATE | TODO TODO INTEGRADO | 12 Salones x 20 = 240 alumnos | 📚 Salón | 👩‍🎓 Estudiante | 📋 Materias | 🎛️ Simulador | 📊 Lista | 🤖 Asistente")
