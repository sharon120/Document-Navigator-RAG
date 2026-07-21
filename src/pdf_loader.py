from pathlib import Path
from PyPDF2 import PdfReader

def load_pdfs(pdf_folder):
    documents = []

    pdf_files = Path(pdf_folder).glob("*.pdf")

    for pdf_file in pdf_files:
        reader = PdfReader(pdf_file)

        for page_num, page in enumerate(reader.pages, start=1):
            text = page.extract_text()

            if text:
                documents.append({
                    "filename": pdf_file.name,
                    "page": page_num,
                    "text": text.strip()
                })

    return documents