# Q30: ingest PDFs with text, tables and scanned pages.
# Setup:  pip install pdfplumber pytesseract pdf2image
# (OCR also needs the Tesseract and Poppler programs.)
import sys
import pdfplumber

MIN_CHARS = 50   # less text than this: probably a scan

def table_to_markdown(table):
    rows = [[(c or "").strip() for c in r] for r in table]
    header, body = rows[0], rows[1:]
    lines = ["| " + " | ".join(header) + " |",
             "|" + "---|" * len(header)]
    lines += ["| " + " | ".join(r) + " |" for r in body]
    return "\n".join(lines)

def ocr_page(path, page_no):
    import pytesseract
    from pdf2image import convert_from_path
    image = convert_from_path(path, first_page=page_no,
                              last_page=page_no)[0]
    return pytesseract.image_to_string(image)

def ingest(path):
    records = []
    with pdfplumber.open(path) as pdf:
        for n, page in enumerate(pdf.pages, start=1):
            text = page.extract_text() or ""
            method = "text"
            if len(text.strip()) < MIN_CHARS:
                text, method = ocr_page(path, n), "ocr"
            for t in page.extract_tables():
                # Keep tables whole, as markdown, so rows
                # and headers stay together in one chunk
                records.append({"page": n, "type": "table",
                                "text": table_to_markdown(t)})
            records.append({"page": n, "type": method,
                            "text": text})
    return records

if __name__ == "__main__":
    for r in ingest(sys.argv[1]):
        print(f"p{r['page']} {r['type']:5} "
              f"{r['text'][:60]!r}")
