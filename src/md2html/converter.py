from pathlib import Path
import markdown

class MP:
    def __init__(self, style_sheet: str = "styles/default.css"):
        self.style_sheet = style_sheet
    def read_content(self, file_path: Path) -> str:
        if not file_path.exists():
            raise FileNotFoundError(f"file not found: {file_path}")
        return file_path.read_text(encoding="utf-8")
    def convert_markdown(self, markdown_text: str) -> str:
        return markdown.markdown(
            markdown_text, 
            extensions=["fenced_code", "tables", "toc"]
        )
    def build_html_document(self, content: str, title: str) -> str:
        return f"""<!DOCTYPE html>
                    <html lang="en">
                        <head>
                            <meta charset="UTF-8">
                            <title>{title}</title>
                            <link rel="stylesheet" href="{self.style_sheet}">
                        </head>
                        <body>
                        {content}
                        </body>
                    </html>"""

    def process_file(self, input_file: str, output_file: str) -> Path:
        input_path = Path(input_file)
        output_path = Path(output_file)
        style_path = Path(self.style_sheet)

        if not style_path.exists():
            raise FileNotFoundError(f"Style file not found: {self.style_sheet}")

        markdown_content = self.read_content(input_path)
        html_content = self.convert_markdown(markdown_content)
        final_html = self.build_html_document(html_content, input_path.stem)

        output_path.write_text(final_html, encoding="utf-8")
        return output_path

def create_converter(style: str = "styles/default.css") -> MP:
    return MP(style)

def convert_markdown_file(input_file: str, output_file: str, style: str = "styles/default.css") -> Path:
    converter = create_converter(style)
    return converter.process_file(input_file, output_file)