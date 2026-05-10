import spacy
from typing import List, Set
from src.logger import get_logger
from src.config import settings

logger = get_logger(__name__)

class TextPreprocessor:
    """
    Clase encargada del pipeline de limpieza y estructuración de texto
    utilizando el modelo de lenguaje de Spacy.
    """

    def __init__(self) -> None:
        """
        Inicializa el modelo de Spacy y carga las stopwords.
        
        Raises:
            RuntimeError: Si no se puede cargar el modelo de lenguaje especificado.
        """
        try:
            self.nlp = spacy.load(settings.NLP_MODEL)
            # Cargamos las stop_words como un set para búsquedas O(1)
            self.stop_words: Set[str] = self.nlp.Defaults.stop_words
            logger.info(f"Pipeline NLP cargado con éxito ({settings.NLP_MODEL})")
        except Exception as e:
            logger.error(f"Error al inicializar Spacy: {e}")
            raise RuntimeError(f"No se pudo cargar el modelo {settings.NLP_MODEL}. "
                               "Asegúrese de haberlo descargado con 'python -m spacy download ...'")

    def get_sentences(self, text: str) -> List[str]:
        """
        Divide el texto de entrada en oraciones individuales utilizando el motor de Spacy.
        
        Args:
            text (str): Texto bruto a procesar.
            
        Returns:
            List[str]: Lista de oraciones limpias de espacios extra.
        """
        if not text.strip():
            return []
        doc = self.nlp(text)
        return [sent.text.strip() for sent in doc.sents if len(sent.text.strip()) > 0]

    def clean_text(self, text: str) -> str:
        """
        Realiza una limpieza profunda para análisis estadístico:
        1. Tokenización y conversión a minúsculas.
        2. Lemmatización (raíz de la palabra).
        3. Eliminación de Stopwords, puntuación y espacios.
        
        Args:
            text (str): Texto a limpiar.
            
        Returns:
            str: String de tokens lematizados separados por espacios.
        """
        doc = self.nlp(text.lower())
        
        tokens: List[str] = [
            token.lemma_ for token in doc 
            if not token.is_stop 
            and not token.is_punct 
            and not token.is_space
            and len(token.text) > 2
        ]
        
        return " ".join(tokens)

    def process_for_ranking(self, sentences: List[str]) -> List[str]:
        """
        Procesa una lista de oraciones para ser puntuadas por el motor de resumen.
        
        Args:
            sentences (List[str]): Lista de oraciones originales.
            
        Returns:
            List[str]: Lista de oraciones preprocesadas (lematizadas y limpias).
        """
        return [self.clean_text(sent) for sent in sentences]