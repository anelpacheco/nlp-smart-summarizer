import argparse
import sys
from pathlib import Path
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from src.config import settings
from src.preprocessing import TextPreprocessor
from src.summarizer import SummarizerEngine, SummarizerError

console = Console()

def create_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=f"🚀 {settings.APP_NAME} - Herramienta de resumen profesional"
    )
    parser.add_argument(
        "--text", type=str, help="Texto directo a resumir"
    )
    parser.add_argument(
        "--file", type=str, help="Ruta al archivo .txt que quieres resumir"
    )
    parser.add_argument(
        "--ratio", 
        type=float, 
        default=settings.DEFAULT_SUMMARY_RATIO,
        help=f"Ratio de resumen (0.1 a 0.5). Default: {settings.DEFAULT_SUMMARY_RATIO}"
    )
    return parser

def display_stats(original: str, summary: str):
    """Muestra una tabla comparativa de resultados."""
    table = Table(title="Estadísticas del Resumen")
    table.add_column("Métrica", style="cyan")
    table.add_column("Valor", style="magenta")

    table.add_row("Caracteres Originales", str(len(original)))
    table.add_row("Caracteres Resumen", str(len(summary)))
    table.add_row("Reducción", f"{100 - (len(summary)/len(original)*100):.1f}%")

    console.print(table)

def main():
    parser = create_parser()
    args = parser.parse_args()

    content = ""
    if args.file:
        path = Path(args.file)
        if not path.exists():
            console.print(f"[bold red]Error:[/bold red] El archivo {args.file} no existe.")
            sys.exit(1)
        content = path.read_text(encoding="utf-8")
    elif args.text:
        content = args.text
    else:
        console.print("[yellow]Advertencia:[/yellow] No se proporcionó texto ni archivo. Usa --help para ver opciones.")
        return

    try:
        preprocessor = TextPreprocessor()
        engine = SummarizerEngine(preprocessor)
        
        with console.status("[bold green]Analizando y procesando..."):
            summary = engine.summarize(content, ratio=args.ratio)

        console.print(Panel(summary, title="[bold green]Resumen Final[/bold green]", expand=False))
        display_stats(content, summary)

    except SummarizerError as e:
        console.print(f"[bold red]Error de Negocio:[/bold red] {e}")
    except Exception as e:
        console.print(f"[bold red]Error Inesperado:[/bold red] {e}")

if __name__ == "__main__":
    main()