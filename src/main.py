import sys
from src.config import settings
from src.logger import get_logger
from src.preprocessing import TextPreprocessor
from src.summarizer import SummarizerEngine, SummarizerError
from rich.console import Console
from rich.panel import Panel

# Inicializamos el logger y la consola de Rich para outputs elegantes
logger = get_logger(__name__)
console = Console()

def run_pipeline(text: str):
    """
    Orquestador del flujo de procesamiento NLP.
    """
    try:
        # 1. Inicialización de componentes (Inyección de dependencias)
        logger.info(f"Cargando componentes de {settings.APP_NAME}...")
        preprocessor = TextPreprocessor()
        engine = SummarizerEngine(preprocessor)

        # 2. Ejecución del proceso
        console.print(Panel("[bold blue]Texto Original[/bold blue]", expand=False))
        console.print(f"[italic text]{text.strip()}[/italic text]\n")

        with console.status("[bold green]Generando resumen inteligente...") as status:
            summary = engine.summarize(text, settings.DEFAULT_SUMMARY_RATIO)
        
        # 3. Presentación de resultados
        console.print(Panel("[bold green]Resumen Generado[/bold green]", expand=False))
        console.print(f"[bold white]{summary}[/bold white]\n")
        
        logger.info("Proceso completado exitosamente.")

    except SummarizerError as e:
        logger.error(f"Error controlado en el motor: {e}")
        console.print(f"[bold red]Error:[/bold red] {e}")
    except Exception as e:
        logger.critical(f"Error inesperado en el sistema: {e}", exc_info=True)
        console.print("[bold red]Se ha producido un error crítico inesperado.[/bold red]")
        sys.exit(1)

def main():
    """
    Punto de entrada principal de la aplicación.
    """
    # Texto de prueba profesional (puedes cambiarlo por cualquier texto largo)
    sample_text = (
        "La arquitectura de software es el diseño de más alto nivel de la estructura de un sistema. "
        "Un ingeniero senior debe preocuparse por la mantenibilidad, la escalabilidad y la legibilidad del código. "
        "El uso de patrones de diseño como SOLID permite que los sistemas evolucionen sin romperse. "
        "En este proyecto de NLP, estamos aplicando una separación clara de responsabilidades. "
        "El módulo de preprocesamiento limpia los datos, mientras que el motor de resumen aplica lógica estadística. "
        "Finalmente, la interfaz de usuario, ya sea una CLI o una API, muestra los resultados al cliente final."
    )

    console.print(f"[bold cyan]=== {settings.APP_NAME} ===[/bold cyan]\n")
    
    if len(sample_text) < 10:
        logger.error("El texto de entrada es insuficiente.")
        return

    run_pipeline(sample_text)

if __name__ == "__main__":
    main()