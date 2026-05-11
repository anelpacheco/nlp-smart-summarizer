import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from src.preprocessing import TextPreprocessor
from src.summarizer import SummarizerEngine

st.set_page_config(page_title="Smart NLP Summarizer", page_icon="📊", layout="wide")

@st.cache_resource
def load_engine():
    return SummarizerEngine(TextPreprocessor())

engine = load_engine()

def plot_word_frequencies(text: str):
    """Genera un gráfico de barras con las palabras más importantes."""
    # Obtenemos las frecuencias directamente del motor
    cleaned_text = engine.preprocessor.clean_text(text)
    word_freqs = engine._calculate_word_frequencies(cleaned_text)
    
    # Convertimos a DataFrame y ordenamos
    df = pd.DataFrame(list(word_freqs.items()), columns=['Palabra', 'Importancia'])
    df = df.sort_values(by='Importancia', ascending=False).head(10)

    # Crear la figura de Matplotlib
    fig, ax = plt.subplots(figsize=(10, 5))
    sns.barplot(x='Importancia', y='Palabra', data=df, palette='viridis', ax=ax)
    ax.set_title("Top 10 Palabras Clave (Pesos del Algoritmo)")
    return fig

# --- UI ---
st.title("📊 NLP Analytics & Summarizer")

input_text = st.text_area("Introduce el texto para analizar:", height=250)
ratio = st.sidebar.slider("Ratio de resumen", 0.1, 0.5, 0.3)

if st.button("Analizar y Resumir"):
    if input_text:
        col1, col2 = st.columns([1, 1])
        
        with st.spinner("Procesando datos..."):
            summary = engine.summarize(input_text, ratio=ratio)
            
            with col1:
                st.subheader("📝 Resumen Generado")
                st.info(summary)
            
            with col2:
                st.subheader("📈 Análisis de Relevancia")
                fig = plot_word_frequencies(input_text)
                st.pyplot(fig)
    else:
        st.warning("Escribe algo para comenzar el análisis.")