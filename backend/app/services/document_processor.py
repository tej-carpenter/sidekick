import os
import fitz  # PyMuPDF
import docx
from pptx import Presentation
import tempfile

class DocumentProcessor:
    @staticmethod
    def extract_text_from_pdf(file_path: str) -> list[dict]:
        """Extract text page by page from a PDF."""
        pages_data = []
        doc = fitz.open(file_path)
        for page_num in range(len(doc)):
            page = doc.load_page(page_num)
            text = page.get_text("text")
            if text.strip():
                pages_data.append({
                    "page_number": str(page_num + 1),
                    "text": text.strip()
                })
                
        # Fallback for scanned/image PDFs
        if not pages_data or sum(len(p["text"]) for p in pages_data) < 50:
            try:
                import google.generativeai as genai
                from app.core.config import settings
                genai.configure(api_key=settings.GEMINI_API_KEY)
                
                uploaded_file = genai.upload_file(path=file_path)
                model = genai.GenerativeModel(model_name="gemini-2.5-flash")
                response = model.generate_content(["Extract all text from this document accurately. Do not add markdown blocks or commentary.", uploaded_file])
                
                if response.text and response.text.strip():
                    return [{"page_number": "1", "text": response.text.strip()}]
            except Exception as e:
                print(f"Gemini OCR fallback failed: {e}")
                
        return pages_data

    @staticmethod
    def extract_text_from_docx(file_path: str) -> list[dict]:
        """Extract text from DOCX."""
        doc = docx.Document(file_path)
        text = "\n".join([para.text for para in doc.paragraphs if para.text.strip()])
        return [{"page_number": "1", "text": text}]

    @staticmethod
    def extract_text_from_pptx(file_path: str) -> list[dict]:
        """Extract text slide by slide from PPTX."""
        pages_data = []
        prs = Presentation(file_path)
        for i, slide in enumerate(prs.slides):
            text = []
            for shape in slide.shapes:
                if hasattr(shape, "text"):
                    text.append(shape.text)
            full_text = "\n".join(text).strip()
            if full_text:
                pages_data.append({
                    "page_number": str(i + 1),
                    "text": full_text
                })
        return pages_data

    @classmethod
    def process_document(cls, file_path: str, filename: str) -> list[dict]:
        ext = os.path.splitext(filename)[1].lower()
        if ext == '.pdf':
            return cls.extract_text_from_pdf(file_path)
        elif ext == '.docx':
            return cls.extract_text_from_docx(file_path)
        elif ext == '.pptx':
            return cls.extract_text_from_pptx(file_path)
        else:
            raise ValueError(f"Unsupported file type: {ext}")
