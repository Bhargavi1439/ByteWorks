import pdfplumber
from docx import Document
from pathlib import Path
from PIL import Image
import pytesseract
def extract_text_from_file(path: str) -> str:
    p = Path(path)
    if p.suffix.lower() == '.pdf':
        try:
            with pdfplumber.open(path) as pdf:
                texts = [page.extract_text() or '' for page in pdf.pages]
            text = '\n'.join(texts)
            if not text.strip():
# OCR fallback - simplistic
                text = ocr_pdf(path)
            return text
        except Exception as e:
            print('PDF extract error', e)
            return ''
    elif p.suffix.lower() in ['.docx', '.doc']:
        doc = Document(path)
        return '\n'.join([p.text for p in doc.paragraphs])
    else:
        return p.read_text(encoding='utf-8')
def ocr_pdf(path: str) -> str:
# Very simple: render pages as images (requires poppler or other tools inprod)
# Here we'll return placeholder text for skeleton
    return '[OCR text placeholder]'
