# NLP Smart Summarizer (Enterprise Grade)

Sistema avanzado de resumen de texto basado en procesamiento de lenguaje natural, diseñado bajo principios de arquitectura limpia y escalabilidad.

## 🚀 Fases de Desarrollo

- [x] Fase 0: Inicialización Profesional
- [ ] Fase 1: Configuración del Entorno
- [ ] ... (próximamente)

## 🛠 Tech Stack

- Python 3.10+
- Spacy / NLTK
- Pydantic (Validación de datos)

## ⚙️ Instalación y Configuración

1. Clonar el repositorio.
2. Crear entorno virtual: `python -m venv .venv`.
3. Activar entorno y ejecutar: `pip install -r requirements.txt`.
4. Descargar modelo NLP: `python -m spacy download es_core_news_sm`.

## 📁 Estructura del Proyecto

- `src/`: Lógica de negocio (Preprocessing, Summarization).
- `config/`: Gestión de parámetros y variables de entorno.
- `tests/`: Suite de pruebas con Pytest.
