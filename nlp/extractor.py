from PyPDF2 import PdfReader
import docx

def extract_text(file, file_type):
    text = ""
    if file_type == "pdf":
        reader = PdfReader(file)
        for page in reader.pages:
            text += page.extract_text() or ""
    elif file_type == "docx":
        doc = docx.Document(file)
        for p in doc.paragraphs:
            text += p.text + "\n"
    return text
