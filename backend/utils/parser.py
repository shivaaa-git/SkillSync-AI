"""PDF text extraction for uploaded resumes."""

import io
from PyPDF2 import PdfReader
from fastapi import HTTPException


def extract_text_from_pdf(pdf_bytes: bytes) -> str:
    """Extract text from PDF bytes, rejecting unreadable or image-only files with HTTP 400."""
    try:
        reader = PdfReader(io.BytesIO(pdf_bytes))
        pages_text = []

        for page in reader.pages:
            text = page.extract_text()
            if text:
                pages_text.append(text.strip())

        full_text = "\n\n".join(pages_text)

        if not full_text.strip():
            raise HTTPException(
                status_code=400,
                detail="PDF has no extractable text. It may be scanned/image-based.",
            )

        return full_text

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail=f"Failed to parse PDF: {str(e)}",
        ) from e
