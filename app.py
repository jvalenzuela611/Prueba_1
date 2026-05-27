import streamlit as st

st.title("Saludo")

nombre = st.text_input("Ingresa tu nombre:")

if st.button("Saludar"):
    if nombre.strip():
        st.success(f"Hola, {nombre.strip()}! Bienvenido/a.")
    else:
        st.warning("Por favor ingresa tu nombre.")
