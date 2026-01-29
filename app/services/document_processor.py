import PyPDF2
from docx import Document
from io import BytesIO


class DocumentProcessor:
    """Extract text from various document formats"""
    
    @staticmethod
    async def extract_text_from_pdf(file_bytes: bytes) -> str:
        """Extract text from PDF"""
        try:
            pdf_file = BytesIO(file_bytes)
            pdf_reader = PyPDF2.PdfReader(pdf_file)
            
            text = ""
            for page in pdf_reader.pages:
                text += page.extract_text() + "\n\n"
            
            return text.strip()
        except Exception as e:
            raise ValueError(f"Failed to extract text from PDF: {str(e)}")
    
    @staticmethod
    async def extract_text_from_docx(file_bytes: bytes) -> str:
        """Extract text from DOCX"""
        try:
            docx_file = BytesIO(file_bytes)
            doc = Document(docx_file)
            
            text = "\n\n".join([paragraph.text for paragraph in doc.paragraphs])
            return text.strip()
        except Exception as e:
            raise ValueError(f"Failed to extract text from DOCX: {str(e)}")
    
    @staticmethod
    async def extract_text(file_bytes: bytes, file_type: str) -> str:
        """
        Extract text based on file type
        
        Args:
            file_bytes: File content as bytes
            file_type: MIME type or extension
            
        Returns:
            Extracted text
        """
        if "pdf" in file_type.lower():
            return await DocumentProcessor.extract_text_from_pdf(file_bytes)
        elif "word" in file_type.lower() or "docx" in file_type.lower():
            return await DocumentProcessor.extract_text_from_docx(file_bytes)
        else:
            raise ValueError(f"Unsupported file type: {file_type}")


# Singleton instance
document_processor = DocumentProcessor()
