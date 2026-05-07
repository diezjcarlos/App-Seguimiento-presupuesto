import streamlit as st
import pandas as pd
from datetime import date
from PIL import Image

# Configuración de la página
st.set_page_config(page_title="Control de Presupuesto", page_icon="💰")

# --- 1. LOGO DE LA EMPRESA ---
try:
    st.image("logo.png", width=200)
except:
    st.info("💡 Consejo: Sube un archivo 'logo.png' a GitHub para ver tu marca aquí.")

st.title("Seguimiento de Presupuesto")
st.markdown("Registre los datos y adjunte la foto del albarán.")

# --- 2. FORMULARIO DE ENTRADA ---
with st.form("formulario_gastos", clear_on_submit=True):
    st.subheader("Datos del Albarán")
    
    col1, col2 = st.columns(2)
    with col1:
        num_albaran = st.text_input("Número de Albarán")
        fecha = st.date_input("Fecha", value=date.today())
        trabajador = st.text_input("Nombre del Trabajador")
    
    with col2:
        partida = st.selectbox("Partida Presupuestaria", 
                              ["Materiales", "Mano de Obra", "Maquinaria", "Transporte", "Otros"])
        gastos = st.number_input("Importe del Gasto (€)", min_value=0.0, step=0.01)
    
    comentarios = st.text_area("Comentarios o notas adicionales")

    # --- NUEVA FUNCIÓN: CARGA DE IMAGEN ---
    st.subheader("Documentación Visual")
    foto_albaran = st.file_uploader("Capturar o subir foto del albarán", type=["jpg", "jpeg", "png"])

    enviado = st.form_submit_button("Registrar y Guardar")

# --- 3. PROCESAMIENTO ---
if enviado:
    if not num_albaran or not trabajador:
        st.error("Por favor, rellena los campos obligatorios (Número de albarán y Trabajador).")
    else:
        st.success(f"✅ Registro completado: Albarán {num_albaran}")
        
        # Mostrar resumen de datos
        resumen = {
            "Campo": ["Albarán", "Fecha", "Trabajador", "Partida", "Gasto", "Comentarios"],
            "Valor": [num_albaran, fecha, trabajador, partida, f"{gastos} €", comentarios]
        }
        st.table(pd.DataFrame(resumen))

        # Mostrar la imagen si se subió una
        if foto_albaran is not None:
            imagen = Image.open(foto_albaran)
            st.image(imagen, caption=f"Imagen adjunta al albarán {num_albaran}", use_container_width=True)
            # Nota: En una app real, aquí guardarías la imagen en un servidor o base de datos.
