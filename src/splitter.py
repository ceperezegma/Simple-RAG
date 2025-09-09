from langchain_text_splitters import RecursiveCharacterTextSplitter


def chunk_documents(pages):
    """Simple recursive character-based splitter with overlap to prevent to maintain meaning between article chunks
       Each parameter in RecursiveCharacterTextSplitter is in number of characters"""

    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000,
                                                   chunk_overlap=200,
                                                   length_function=len)
    chunks = text_splitter.split_documents(pages)
    print(f"Split into {len(chunks)} chunks")

    return chunks
