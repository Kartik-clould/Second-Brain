from app.services.document_extractor import extract_text_from_pdf
from app.services.document_extractor import extract_text_from_docx
from app.services.document_extractor import extract_text_from_txt

# file_path = "uploads/Practical 1 (SPM).pdf" PDF 

# text = extract_text_from_pdf(file_path) PDF

file_path = "uploads/NGC 1300.txt"  # TXT

text = extract_text_from_txt(file_path)  # TXT

print(text)

