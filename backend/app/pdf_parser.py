from io import BytesIO

import fitz


class PDFParseError(ValueError):
    pass


def extract_text_from_pdf(pdf_bytes: bytes) -> str:
    if not pdf_bytes:
        raise PDFParseError("File PDF kosong.")

    try:
        with fitz.open(stream=BytesIO(pdf_bytes), filetype="pdf") as document:
            pages = [page.get_text("text") for page in document]
    except Exception as exc:
        raise PDFParseError("File tidak bisa dibaca sebagai PDF yang valid.") from exc

    text = "\n".join(page.strip() for page in pages if page.strip()).strip()
    if not text:
        raise PDFParseError("Tidak ada teks yang bisa diekstrak dari PDF.")

    return text

