import streamlit as st
import random

st.set_page_config(page_title="Ecuaciones de 1er grado", page_icon="➗", layout="centered")

# --- Utilidades ---
def generar_ejercicio():
    """Genera una ecuación lineal ax + b = c con solución entera."""
    # a no debe ser 0
    a = random.choice(list(range(-9, -1)) + list(range(2, 10)))
    x_sol = random.randint(-20, 20)
    b = random.randint(-20, 20)
    c = a * x_sol + b
    return a, b, c, x_sol


def pretty_ecuacion(a: int, b: int, c: int) -> str:
    # Construye una cadena bonita para ax + b = c
    # Manejo de signos
    # Parte ax
    if a == 1:
        izq = "x"
    elif a == -1:
        izq = "-x"
    else:
        izq = f"{a}x"

    # Parte b
    if b > 0:
        izq += f" + {b}"
    elif b < 0:
        izq += f" - {abs(b)}"

    return f"{izq} = {c}"


# --- Estado de la app ---
if "a" not in st.session_state:
    st.session_state.a, st.session_state.b, st.session_state.c, st.session_state.x_sol = generar_ejercicio()
    st.session_state.feedback = ""
    st.session_state.verificado = False


def nuevo_ejercicio():
    st.session_state.a, st.session_state.b, st.session_state.c, st.session_state.x_sol = generar_ejercicio()
    st.session_state.feedback = ""
    st.session_state.verificado = False
    st.session_state.respuesta = 0


# --- UI ---
st.title("Ecuaciones de primer grado (ax + b = c)")
st.caption("Genera ejercicios aleatorios, verifica tu respuesta y crea nuevos ejercicios.")

col1, col2 = st.columns([3, 1])
with col1:
    st.subheader("Ejercicio")
    st.markdown(
        f"<div style='font-size:28px; font-weight:600; padding:8px 12px; border-radius:12px; border:1px solid #e5e7eb'>"
        f"{pretty_ecuacion(st.session_state.a, st.session_state.b, st.session_state.c)}</div>",
        unsafe_allow_html=True,
    )

with col2:
    st.button("🔄 Nuevo ejercicio", use_container_width=True, on_click=nuevo_ejercicio)

st.divider()

st.subheader("Tu respuesta")
respuesta = st.number_input("Ingresa el valor de x", key="respuesta", step=1, format="%d")

if st.button("✅ Verificar respuesta", use_container_width=True):
    st.session_state.verificado = True
    if int(respuesta) == int(st.session_state.x_sol):
        st.session_state.feedback = "correcta"
    else:
        st.session_state.feedback = "incorrecta"

# Feedback
if st.session_state.verificado:
    if st.session_state.feedback == "correcta":
        st.success("🎉 ¡Respuesta correcta! Bien hecho.")
    else:
        a, b, c, x_sol = (
            st.session_state.a,
            st.session_state.b,
            st.session_state.c,
            st.session_state.x_sol,
        )
        st.error("❌ Respuesta incorrecta. Intenta de nuevo o revisa la solución paso a paso.")
        with st.expander("Ver solución paso a paso"):
            st.markdown(
                f"""
**Ecuación:** {pretty_ecuacion(a, b, c)}  
1) Pasa **b** al otro lado: {a}x = {c} {- b:+d}  
2) Simplifica: {a}x = {c - b}  
3) Divide entre **a**: x = ({c - b}) / {a}  
4) **Solución:** x = **{x_sol}**
                """
            )

st.divider()
with st.expander("Opciones avanzadas"):
    st.caption("(Opcional) Ajusta el rango de números para más/menos dificultad y genera otro ejercicio.")
    min_val = st.number_input("Mínimo para x", value=-20, step=1)
    max_val = st.number_input("Máximo para x", value=20, step=1)
    if st.button("Aplicar y generar nuevo", use_container_width=True):
        # Regenerar respetando nuevos rangos para x
        a = random.choice(list(range(-9, -1)) + list(range(2, 10)))
        x_sol = random.randint(int(min_val), int(max_val))
        b = random.randint(-20, 20)
        c = a * x_sol + b
        st.session_state.a, st.session_state.b, st.session_state.c, st.session_state.x_sol = a, b, c, x_sol
        st.session_state.feedback = ""
        st.session_state.verificado = False
        st.session_state.respuesta = 0

st.caption("Hecho con ❤️ en Streamlit")
