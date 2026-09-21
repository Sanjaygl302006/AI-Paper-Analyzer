"""
PDF parsing service.
Extracts full text and a best-effort title/authors/abstract guess from a PDF.
"""
import pdfplumber


def extract_paper_data(file_path: str) -> dict:
    """Extract full text and lightweight metadata from a PDF at file_path."""
    full_text_parts = []
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            text = page.extract_text() or ""
            full_text_parts.append(text)

    full_text = "\n".join(full_text_parts)

    title, authors, abstract = _guess_metadata(full_text)

    return {
        "title": title,
        "authors": authors,
        "abstract": abstract,
        "full_text": full_text,
    }


def _guess_metadata(full_text: str) -> tuple[str, str, str]:
    """
    Very lightweight heuristic metadata extraction:
    - title: first non-empty line
    - authors: second non-empty line (rough guess)
    - abstract: text between the words 'Abstract' and 'Introduction'
    """
    lines = [l.strip() for l in full_text.splitlines() if l.strip()]
    title = lines[0] if len(lines) > 0 else "Untitled"
    authors = lines[1] if len(lines) > 1 else "Unknown"

    abstract = ""
    lower_text = full_text.lower()
    start = lower_text.find("abstract")
    end = lower_text.find("introduction")
    if start != -1 and end != -1 and end > start:
        abstract = full_text[start + len("abstract"): end].strip()
    elif start != -1:
        abstract = full_text[start + len("abstract"): start + 2000].strip()

    return title, authors, abstract
