import os

import requests
import streamlit as st

API_BASE_URL = os.getenv("API_BASE_URL", "http://127.0.0.1:8000")

st.set_page_config(page_title="EcoLens MVP", page_icon="E", layout="wide")
st.title("EcoLens")

tab_classify, tab_chat, tab_impact, tab_score = st.tabs(
    ["Clasificar", "Asistente", "Impacto", "Gamificacion"]
)

with tab_classify:
    st.subheader("Clasificacion de residuos")
    uploaded_file = st.file_uploader("Sube una imagen", type=["jpg", "jpeg", "png"])
    if uploaded_file and st.button("Clasificar residuo"):
        files = {"file": (uploaded_file.name, uploaded_file.getvalue(), uploaded_file.type)}
        response = requests.post(f"{API_BASE_URL}/api/v1/classify", files=files, timeout=30)
        response.raise_for_status()
        st.json(response.json())

with tab_chat:
    st.subheader("Agente de reciclaje")
    question = st.text_input("Pregunta")
    district = st.text_input("Distrito o zona", value="")
    if st.button("Consultar agente"):
        payload = {"question": question, "district": district or None, "user_level": "beginner"}
        response = requests.post(f"{API_BASE_URL}/api/v1/chat", json=payload, timeout=30)
        response.raise_for_status()
        st.write(response.json()["answer"])

with tab_impact:
    st.subheader("Impacto ambiental")
    category = st.selectbox("Categoria", ["plastic", "paper", "glass", "metal", "organic", "electronic"])
    kilograms = st.number_input("Kilogramos reciclados", min_value=0.1, value=1.0, step=0.1)
    participation = st.slider("Participacion comunitaria", 0.0, 1.0, 0.5)
    if st.button("Calcular impacto"):
        payload = {
            "category": category,
            "kilograms": kilograms,
            "community_participation_rate": participation,
        }
        response = requests.post(f"{API_BASE_URL}/api/v1/impact", json=payload, timeout=30)
        response.raise_for_status()
        st.json(response.json())

with tab_score:
    st.subheader("Puntos y retos")
    category = st.selectbox(
        "Categoria clasificada",
        ["plastic", "paper", "glass", "metal", "organic", "electronic"],
        key="score_category",
    )
    confidence = st.slider("Confianza del modelo", 0.0, 1.0, 0.75)
    verified = st.checkbox("Verificado por usuario")
    if st.button("Asignar puntos"):
        payload = {"category": category, "confidence": confidence, "verified_by_user": verified}
        response = requests.post(f"{API_BASE_URL}/api/v1/score", json=payload, timeout=30)
        response.raise_for_status()
        st.json(response.json())
