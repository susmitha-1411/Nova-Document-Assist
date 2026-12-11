from pypdf import PdfReader

def extract_text_from_pdf(uploaded_file):

    reader = PdfReader(uploaded_file)

    extracted_text = ""

    for page_number, page in enumerate(reader.pages, start=1):
        page_text = page.extract_text() or ""

        extracted_text += f"\n--- Page {page_number} ---\n"
        extracted_text += page_text

    return extracted_text