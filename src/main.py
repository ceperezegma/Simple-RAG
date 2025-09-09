# import argparse
import os

from langchain.chat_models import init_chat_model
from openai import OpenAI
from langchain_openai import OpenAIEmbeddings
from config import load_config, DOCUMENTS_PATH
from ingest import load_pdf
from splitter import chunk_documents
from vectorstore import create_vector_store_openai
from rag import setup_qa_chain



def init_openai(api_key: str) -> OpenAI:
    return OpenAI(api_key=api_key)


def main():
    open_ai_key = load_config()

    # STEP 1: Load documents
    pages = load_pdf(DOCUMENTS_PATH)

    # STEP 2: Text chunking
    chunks = chunk_documents(pages)

    # STEP 3: Create embeddings and store them persistently in a vector db
    vector_store = create_vector_store_openai(chunks)

    # STEP 4: Setup QA chain
    qa_chain = setup_qa_chain(vector_store)

    # STEP 5: Interactive QA
    print("\n✅ RAG System Ready! Ask me anything about your documents.")
    print("💡 Type 'quit' to exit.\n")

    while True:
        question = input("❓ Your question: ")

        if question.lower() in ['quit', 'exit', 'q']:
            print("👋 Goodbye!")
            break

        if not question.strip():
            continue

        try:
            result = qa_chain.invoke({"query": question})

            print(f"\n💬 Answer: {result['result']}\n")

            # Show source documents for transparency
            print("📚 Sources:")
            for i, doc in enumerate(result['source_documents'], 1):
                print(f"{i}. {doc.page_content[:150]}...")
            print("-" * 60)

        except Exception as e:
            print(f"❌ Error: {e}")
            print("Please try rephrasing your question.\n")


if __name__ == "__main__":
    main()
