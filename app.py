import streamlit as st
import random

st.set_page_config(
    page_title="Mini Juego en Streamlit",
    page_icon="🎮",
    layout="centered"
)

st.title("🎮 Adivina el Número")
st.write("Un mini juego interactivo desarrollado con Streamlit y Docker.")

st.markdown("---")

# -----------------------------
# Estado inicial
# -----------------------------
if "numero_secreto" not in st.session_state:
    st.session_state.numero_secreto = None

if "intentos" not in st.session_state:
    st.session_state.intentos = 0

if "max_intentos" not in st.session_state:
    st.session_state.max_intentos = 0

if "rango_max" not in st.session_state:
    st.session_state.rango_max = 0

if "juego_activo" not in st.session_state:
    st.session_state.juego_activo = False

if "mensaje" not in st.session_state:
    st.session_state.mensaje = ""

if "puntaje" not in st.session_state:
    st.session_state.puntaje = 0


# -----------------------------
# Función para iniciar juego
# -----------------------------
def iniciar_juego(dificultad):
    if dificultad == "Fácil":
        rango_max = 20
        max_intentos = 6
    elif dificultad == "Normal":
        rango_max = 50
        max_intentos = 7
    else:
        rango_max = 100
        max_intentos = 8

    st.session_state.numero_secreto = random.randint(1, rango_max)
    st.session_state.intentos = 0
    st.session_state.max_intentos = max_intentos
    st.session_state.rango_max = rango_max
    st.session_state.juego_activo = True
    st.session_state.mensaje = "Juego iniciado. Intenta adivinar el número."


# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.header("Configuración del juego")

dificultad = st.sidebar.selectbox(
    "Selecciona la dificultad",
    ["Fácil", "Normal", "Difícil"]
)

if st.sidebar.button("Iniciar nuevo juego"):
    iniciar_juego(dificultad)

st.sidebar.markdown("---")
st.sidebar.metric("Puntaje acumulado", st.session_state.puntaje)


# -----------------------------
# Pantalla principal
# -----------------------------
if not st.session_state.juego_activo:
    st.info("Selecciona una dificultad y presiona **Iniciar nuevo juego**.")

    st.subheader("Reglas")
    st.write("Debes adivinar el número secreto antes de quedarte sin intentos.")
    st.write("Después de cada intento, recibirás una pista.")
    st.write("Mientras menos intentos uses, más puntos ganas.")

else:
    st.subheader("Partida actual")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Rango", f"1 - {st.session_state.rango_max}")

    with col2:
        st.metric(
            "Intentos",
            f"{st.session_state.intentos}/{st.session_state.max_intentos}"
        )

    with col3:
        intentos_restantes = st.session_state.max_intentos - st.session_state.intentos
        st.metric("Restantes", intentos_restantes)

    st.markdown("---")

    numero_usuario = st.number_input(
        f"Ingresa un número entre 1 y {st.session_state.rango_max}",
        min_value=1,
        max_value=st.session_state.rango_max,
        step=1
    )

    if st.button("Probar número"):
        st.session_state.intentos += 1

        if numero_usuario == st.session_state.numero_secreto:
            intentos_restantes = st.session_state.max_intentos - st.session_state.intentos
            puntos_ganados = 100 + (intentos_restantes * 20)

            st.session_state.puntaje += puntos_ganados
            st.session_state.juego_activo = False

            st.success(f"🎉 Correcto. El número era {st.session_state.numero_secreto}.")
            st.info(f"Ganaste {puntos_ganados} puntos.")

        elif st.session_state.intentos >= st.session_state.max_intentos:
            st.session_state.juego_activo = False

            st.error(
                f"Perdiste. El número secreto era {st.session_state.numero_secreto}."
            )

        elif numero_usuario < st.session_state.numero_secreto:
            diferencia = st.session_state.numero_secreto - numero_usuario

            if diferencia <= 5:
                st.warning("Estás cerca. El número secreto es un poco mayor.")
            else:
                st.warning("El número secreto es mayor.")

        else:
            diferencia = numero_usuario - st.session_state.numero_secreto

            if diferencia <= 5:
                st.warning("Estás cerca. El número secreto es un poco menor.")
            else:
                st.warning("El número secreto es menor.")

    st.markdown("---")

    progreso = st.session_state.intentos / st.session_state.max_intentos
    st.progress(progreso)

    st.caption("La barra muestra el avance de tus intentos usados.")

st.markdown("---")
st.markdown("**Aplicación creada con Streamlit y Docker** 🐳")