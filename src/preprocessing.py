import spacy
from typing import List, Set
from src.logger import get_logger
from src.config import settings

logger = get_logger(__name__)

class TextPreprocessor:
    def __init__(self):
        """Inicializa el modelo de Spacy y carga las stopwords."""
        try:
            self.nlp = spacy.load(settings.NLP_MODEL)
            self.stop_words: Set[str] = self.nlp.Defaults.stop_words
            logger.info(f"Pipeline NLP cargado con éxito ({settings.NLP_MODEL})")
        except Exception as e:
            logger.error(f"Error al inicializar Spacy: {e}")
            raise RuntimeError("No se pudo cargar el modelo de lenguaje.")

    def get_sentences(self, text: str) -> List[str]:
        """Divide el texto en oraciones individuales."""
        doc = self.nlp(text)
        return [sent.text.strip() for sent in doc.sents]

    def clean_text(self, text: str) -> str:
        """
        Realiza una limpieza profunda:
        1. Tokenización y Lemmatización
        2. Eliminación de Stopwords
        3. Eliminación de puntuación y carácteres no alfabéticos
        """
        doc = self.nlp(text.lower())
        
        tokens = [
            token.lemma_ for token in doc 
            if not token.is_stop 
            and not token.is_punct 
            and not token.is_space
            and len(token.text) > 2
        ]
        
        return " ".join(tokens)

    def process_for_ranking(self, sentences: List[str]) -> List[str]:
        """Procesa una lista de oraciones para ser puntuadas por el algoritmo."""
        return [self.clean_text(sent) for sent in sentences]