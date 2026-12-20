from pathlib import Path
from pypdf import PdfReader
from langchain_core.documents import Document
def load_pdf(path):
    pdf=Path(path)
    if not pdf.exists(): raise FileNotFoundError(f"PDF not found: {pdf}")
    reader=PdfReader(str(pdf)); docs=[]
    for number,page in enumerate(reader.pages,start=1):
        text=page.extract_text() or ""
        if text.strip(): docs.append(Document(page_content=text,metadata={"source":pdf.name,"page":number}))
    if not docs: raise ValueError(f"No extractable text found in {pdf.name}. Scanned PDFs need OCR, which is not included.")
    return docs
