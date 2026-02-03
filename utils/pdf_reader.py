from typing import Dict, List
from pypdf import PdfReader


def extract_text_with_pages(file_path: str) -> List[Dict]:
    """
    Extract text page by page with page number
    """
    reader = PdfReader(file_path)

    pages = []

    for idx, page in enumerate(reader.pages):
        text = page.extract_text()
        if text and text.strip():
            pages.append({
                "page": idx + 1, 
                "text": text
            })

    return pages

