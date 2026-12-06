
import streamlit as st
import random

st.set_page_config(
    page_title="ARTEVIVA",
    page_icon="🎨",
    layout="centered"
)

st.markdown("""
<style>
.stApp {
    background-color: #FFF7FA;
}
h1, h2, h3 {
    color: #B66C91;
}
.stButton > button {
    background-color: #EFCADD;
    color: #57465A;
    border-radius: 14px;
    border: none;
    width: 100%;
}
</style>
""", unsafe_allow_html=True)

st.title("🎨 ARTEVIVA")
st.markdown("### Tu creatividad no tiene límites ✨")
st.write("¡Bienvenido a tu espacio artístico!")

seccion = st.sidebar.radio(
    "Explora ARTEVIVA",
    ["Inicio", "Inspiración", "Aprende", "Retos", "Colores", "Galería"]
)

if seccion == "Inicio":
    st.header("¡Hola, artista! 💗")
    st.write("¿Qué vamos a crear hoy?")
    st.info("Cada obra comienza con una idea.")

elif seccion == "Inspiración":
    st.header("💡 Inspiración artística")
    ideas = [
        "Dibuja un jardín lleno de flores 🌸",
        "Pinta un atardecer 🌅",
        "Dibuja tu animal favorito 🐈",
        "Diseña la casa de tus sueños 🏡",
        "Crea un paisaje natural 🌳"
    ]
    if st.button("Dame una idea nueva"):
        st.success(random.choice(ideas))

elif seccion == "Aprende":
    st.header("📚 Aprende arte")
    st.write("✏️ Dibujo: aprende líneas, formas y sombras.")
    st.write("🖌️ Pintura: experimenta con acuarelas.")
    st.write("🎨 Color: descubre combinaciones.")
    st.write("🧵 Manualidades: crea con materiales sencillos.")

elif seccion == "Retos":
    st.header("🌟 Retos creativos")
    reto = st.selectbox("Elige un reto", [
        "Dibuja un paisaje",
        "Crea una escultura reciclada",
        "Dibuja usando tres colores",
        "Diseña un personaje imaginario"
    ])
    st.success("Tu misión: " + reto)

elif seccion == "Colores":
    st.header("🎨 Paletas de colores")
    paletas = {
        "Dulce pastel": ["#FFCAD4", "#BDE0FE", "#CDB4DB"],
        "Naturaleza": ["#A8D5BA", "#D8E2DC", "#FFE5D9"],
        "Atardecer": ["#FFB5A7", "#FCD5CE", "#F8EDEB"]
    }
    nombre = st.selectbox("Elige una paleta", list(paletas.keys()))
    columnas = st.columns(3)
    for columna, color in zip(columnas, paletas[nombre]):
        columna.markdown(
            f"<div style='background:{color};padding:35px 5px;"
            f"border-radius:15px;text-align:center'>{color}</div>",
            unsafe_allow_html=True
        )

elif seccion == "Galería":
    st.header("🖼️ Galería artística")
    st.write("¡Comparte una de tus creaciones!")
    imagen = st.file_uploader("Sube tu dibujo", type=["png", "jpg", "jpeg"])
    if imagen:
        st.image(imagen, caption="Mi creación artística")
