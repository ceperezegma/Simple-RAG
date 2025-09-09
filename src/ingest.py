from langchain_community.document_loaders import PyPDFLoader


def load_pdf(pdf_path: str):
    """ Loads PDF article, extract text, and split article into pages"""

    loader = PyPDFLoader(pdf_path, extract_images=False)
    pages = loader.load_and_split()

    print(f"Loaded 1 PDF article with {len(pages)} pages")

    return pages