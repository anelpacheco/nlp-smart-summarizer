from collections import Counter
from typing import List
from src.logger import get_logger
from src.preprocessing import TextPreprocessor

logger = get_logger(__name__)

class SummarizerError(Exception):
    """Excepción personalizada para errores del motor de resumen."""
    pass

class SummarizerEngine:
    def __init__(self, preprocessor: TextPreprocessor):
        self.preprocessor = preprocessor

    def _calculate_word_frequencies(self, cleaned_text: str) -> dict:
        """Calcula la frecuencia normalizada de cada palabra."""
        words = cleaned_text.split()
        if not words:
            return {}
        
        counts = Counter(words)
        max_freq = max(counts.values())
        
        # Normalización para evitar sesgo por palabras muy repetidas
        return {word: freq / max_freq for word, freq in counts.items()}

    def _score_sentences(self, sentences: List[str], cleaned_sentences: List[str], word_freqs: dict) -> dict:
        """Asigna una puntuación a cada oración según la importancia de sus palabras."""
        sentence_scores = {}
        
        for i, cleaned_sent in enumerate(cleaned_sentences):
            score = 0
            for word in cleaned_sent.split():
                if word in word_freqs:
                    score += word_freqs[word]
            
            # Guardamos el índice original para mantener el orden al final
            sentence_scores[i] = score
            
        return sentence_scores

    def summarize(self, text: str, ratio: float = 0.3) -> str:
        """
        Ejecuta el pipeline de resumen extractivo.
        """
        if not text.strip():
            raise SummarizerError("El texto de entrada está vacío.")

        try:
            # 1. Obtener oraciones originales
            original_sentences = self.preprocessor.get_sentences(text)
            if len(original_sentences) <= 2:
                return text # No resumir textos extremadamente cortos

            # 2. Preprocesar para análisis (limpieza profunda)
            cleaned_full_text = self.preprocessor.clean_text(text)
            cleaned_sentences = self.preprocessor.process_for_ranking(original_sentences)

            # 3. Calcular importancia de palabras
            word_freqs = self._calculate_word_frequencies(cleaned_full_text)

            # 4. Puntuar oraciones
            scores = self._score_sentences(original_sentences, cleaned_sentences, word_freqs)

            # 5. Seleccionar las mejores (N = ratio * total_oraciones)
            n_sentences = max(1, int(len(original_sentences) * ratio))
            
            # Ordenar por puntuación y tomar las N mejores
            top_indices = sorted(scores, key=scores.get, reverse=True)[:n_sentences]
            
            # Reordenar los índices seleccionados para mantener la coherencia del texto
            top_indices.sort()

            summary = [original_sentences[i] for i in top_indices]
            
            logger.info(f"Resumen generado: {len(summary)} oraciones seleccionadas de {len(original_sentences)}.")
            return " ".join(summary)

        except Exception as e:
            logger.error(f"Error en el algoritmo de resumen: {e}")
            raise SummarizerError(f"No se pudo procesar el resumen: {str(e)}")