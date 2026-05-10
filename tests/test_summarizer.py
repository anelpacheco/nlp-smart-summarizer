import pytest
from src.summarizer import SummarizerEngine, SummarizerError
from src.preprocessing import TextPreprocessor

@pytest.fixture
def engine():
    """Fixture para inicializar el motor una sola vez para los tests."""
    preprocessor = TextPreprocessor()
    return SummarizerEngine(preprocessor)

def test_summarize_empty_text(engine):
    """Debe lanzar SummarizerError si el texto está vacío."""
    with pytest.raises(SummarizerError):
        engine.summarize("")

def test_summarize_very_short_text(engine):
    """Debe devolver el texto original si es demasiado corto para resumir."""
    short_text = "El gato es negro."
    result = engine.summarize(short_text)
    assert result == short_text

def test_summarize_logic(engine):
    """Verifica que el resumen devuelva menos oraciones que el original."""
    text = (
        "La arquitectura limpia es fundamental. "
        "Permite que el código sea mantenible a largo plazo. "
        "Los ingenieros senior la aplican siempre. "
        "Esto reduce la deuda técnica significativamente."
    )
    # Con ratio 0.5 de 4 oraciones, debería devolver unas 2
    summary = engine.summarize(text, ratio=0.5)
    
    assert len(summary) < len(text)
    assert len(summary) > 0
    assert isinstance(summary, str)

def test_word_frequency_logic(engine):
    """Verifica que el cálculo de frecuencias sea coherente."""
    text = "python python software"
    freqs = engine._calculate_word_frequencies(text)
    
    # 'python' es la más frecuente, su peso debe ser 1.0
    assert freqs["python"] == 1.0
    assert freqs["software"] < 1.0