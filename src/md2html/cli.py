import argparse
from .converter import convert_markdown_file, create_converter

class CLI:    
    def __init__(self):
        self.parser = self.setup_parser()
    def setup_parser(self) -> argparse.ArgumentParser:
        parser = argparse.ArgumentParser(
            description="Markdown to HTML Converter 🐍 - Transform your markdown files into beautiful HTML"
        )
        parser.add_argument(
            "input", 
            help="Path to input markdown file (.md)"
        )
        parser.add_argument(
            "output", 
            help="Path to output HTML file (.html)"
        )
        parser.add_argument(
            "--style", 
            default="styles/default.css",
            help="Path to CSS stylesheet (default: styles/default.css)"
        )
        return parser
    def run(self):
        args = self.parser.parse_args()
        try:
            output_path = convert_markdown_file(args.input, args.output, args.style)
            print(f"Successfully converted {args.input} → {output_path}")
        except FileNotFoundError as e:
            print(f"File error: {e}")
        except Exception as e:
            print(f"Conversion failed: {e}")
def main():
    cli = CLI()
    cli.run()