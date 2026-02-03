from typing import Dict, List
from langchain_text_splitters import RecursiveCharacterTextSplitter


def chunk_pages(pages: List[Dict], chunk_size=200, chunk_overlap=50):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap
    )

    chunks = []

    for page in pages:
        page_text = page["text"]
        page_number = page["page"]

        split_texts = splitter.split_text(page_text)

        for text in split_texts:
            chunks.append({
                "text": text,
                "page": page_number
            })

    return chunks
