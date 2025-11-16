from pdfminer.high_level import extract_text as pdf_extract
import docx

def extract_from_pdf(path):
    try:
        return pdf_extract(path)
    except:
        return ""

def extract_from_docx(path):
    try:
        doc = docx.Document(path)
        return "\n".join([p.text for p in doc.paragraphs])
    except:
        return ""

def extract_text(file_path, file_type):
    if file_type == "application/pdf":
        return extract_from_pdf(file_path)

    elif file_type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
        return extract_from_docx(file_path)

    elif file_type == "text/plain":
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            return f.read()
    else:
        return ""
