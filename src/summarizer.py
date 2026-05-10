from collections import Counter
from typing import List, Dict
from src.logger import get_logger
from src.preprocessing import TextPreprocessor

logger = get_logger(__name__)

class SummarizerError(Exception):
    """Excepción base para el motor de resumen."""
    pass

class SummarizerEngine:
    def __init__(self, preprocessor: TextPreprocessor) -> None:
        self.preprocessor = preprocessor

    def _calculate_word_frequencies(self, cleaned_text: str) -> Dict[str, float]:
        words = cleaned_text.split()
        if not words: return {}
        counts = Counter(words)
        max_freq = max(counts.values())
        return {word: freq / max_freq for word, freq in counts.items()}

    def _score_sentences(self, original_sentences: List[str], cleaned_sentences: List[str], word_freqs: Dict[str, float]) -> Dict[int, float]:
        scores: Dict[int, float] = {}
        for i, cleaned_sent in enumerate(cleaned_sentences):
            score: float = sum(word_freqs.get(word, 0.0) for word in cleaned_sent.split())
            scores[i] = score
        return scores

    def summarize(self, text: str, ratio: float = 0.3) -> str:
        """
        Ejecuta el pipeline de resumen extractivo.
        """
        if not text.strip():
            raise SummarizerError("El texto está vacío.")
        
        # Lógica del motor... (Asegúrate de que este método esté dentro de la clase)
        sentences = self.preprocessor.get_sentences(text)
        if len(sentences) <= 2: return text
        
        cleaned_text = self.preprocessor.clean_text(text)
        cleaned_sents = self.preprocessor.process_for_ranking(sentences)
        
        word_freqs = self._calculate_word_frequencies(cleaned_text)
        scores = self._score_sentences(sentences, cleaned_sents, word_freqs)
        
        n = max(1, int(len(sentences) * ratio))
        top_indices = sorted(scores, key=lambda i: scores[i], reverse=True)[:n]
        top_indices.sort()
        
        return " ".join([sentences[i] for i in top_indices])