import spacy
from src.logger import get_logger

logger = get_logger(__name__)

class TextPreprocessor:
    def __init__(self, model_name: str):
        try:
            self.nlp = spacy.load(model_name)
            logger.info(f"Modelo {model_name} cargado correctamente.")
        except Exception as e:
            logger.error(f"Error cargando el modelo: {e}")
            raise

    def clean_text(self, text: str) -> str:
        # Lógica inicial de limpieza
        return text.strip()