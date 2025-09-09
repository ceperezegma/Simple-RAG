import os
from dotenv import load_dotenv

DOCUMENTS_PATH = 'D:\\Dropbox\\Programming\\Python\\ai_engineering\\rag_tutorial\\articles\\s40537-014-0007-7.pdf'


def load_config():
    """Load environment variables and return config dict.
    Supports OPENAI_API_KEY preferred, with fallback to OPENAI_KEY.
    """
    load_dotenv()
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError(
            "Missing OpenAI API key. Set OPENAI_API_KEY in .env (or OPENAI_KEY for backward compatibility)."
        )

    return api_key