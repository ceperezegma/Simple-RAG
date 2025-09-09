from langchain_community.chat_models import ChatOpenAI
from langchain.chains import RetrievalQA


def setup_qa_chain(vector_store):
    """Set up QA chain using OpenAI's GPT model"""

    llm =  ChatOpenAI(model_name='gpt-3.5-turbo',
                      temperature=0.1)

    qa_chain = RetrievalQA.from_chain_type(llm=llm,
                                           chain_type="stuff",
                                           retriever=vector_store.as_retriever(search_kwargs={"k": 3}),
                                           return_source_documents=True)

    return qa_chain



