from src.config import settings
from src.logger import get_logger
from src.preprocessing import TextPreprocessor
from src.summarizer import SummarizerEngine

logger = get_logger(__name__)

def main():
    logger.info(f"Iniciando {settings.APP_NAME}...")
    
    # Inyección de dependencias
    preprocessor = TextPreprocessor(settings.NLP_MODEL)
    engine = SummarizerEngine(preprocessor)
    
    sample_text = "El NLP es una rama de la IA..."
    result = engine.summarize(sample_text, settings.DEFAULT_SUMMARY_RATIO)
    
    print(f"\nResultado: {result}")

if __name__ == "__main__":
    main()