
from pypdf import PdfReader
from docx import Document as DocxDocument

def extract_text_from_pdf(file_path: str) -> str:
    reader = PdfReader(file_path)

    extracted_text = []

    for page in reader.pages:
        text = page.extract_text()

        if text:
            extracted_text.append(text)

    return "\n".join(extracted_text)


def extract_text_from_docx(file_path: str) -> str:
    document = DocxDocument(file_path)

    extracted_text = []

    for paragraph in document.paragraphs:
        if paragraph.text.strip():
            extracted_text.append(paragraph.text)

    for table in document.tables:
        for row in table.rows:
            row_text = []

            for cell in row.cells:
                row_text.append(cell.text)

            extracted_text.append(" | ".join(row_text))

    return "\n".join(extracted_text)


def extract_text_from_txt(file_path: str) -> str:
    with open(file_path, "r", encoding="utf-8") as file:
        extracted_text = file.read()

    return extracted_text
