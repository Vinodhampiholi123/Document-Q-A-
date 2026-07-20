from pypdf import PdfReader


def load_pdf(file_path: str) -> str:
    """
    Reads a PDF file and returns all extracted text.
    """
    try:
        reader = PdfReader(file_path)

        text = ""

        for page in reader.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

        return text

    except Exception as e:
        raise Exception(f"Error reading PDF: {e}")


def load_txt(file_path: str) -> str:
    """
    Reads a text file and returns its content.
    """
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return file.read()

    except Exception as e:
        raise Exception(f"Error reading TXT file: {e}")