from langchain_community.embeddings  import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma


def create_vector_store_openai(chunks):
    """Set up QA chain using OpenAI's GPT model"""

    embeddings = OpenAIEmbeddings()    # Uses text-embedding-ada-002
    vector_store = Chroma.from_documents(documents=chunks,
                               embedding=embeddings,
                               persist_directory="../chroma_openai_db")

    print(f"Vector store created with {vector_store._collection.count()} embeddings")

    return vector_store