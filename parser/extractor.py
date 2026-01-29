from pathlib import Path

class PDFExtractor:
    """Extract text from PDF and Word documents"""
    
    def extract(self, file_path: str) -> str:
        path = Path(file_path)
        
        if path.suffix.lower() == '.pdf':
            return self._extract_pdf(file_path)
        elif path.suffix.lower() in ['.docx', '.doc']:
            return self._extract_docx(file_path)
        else:
            raise ValueError(f"Unsupported file: {path.suffix}")
    
    def _extract_pdf(self, pdf_path: str) -> str:
        from pdfminer.high_level import extract_text
        text = extract_text(pdf_path)
        return text.strip()
    
    def _extract_docx(self, docx_path: str) -> str:
        import docx2txt
        return docx2txt.process(docx_path).strip()