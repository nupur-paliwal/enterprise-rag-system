from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import OllamaEmbeddings
from langchain_community.chat_models import ChatOllama
from langchain_core.messages import HumanMessage

DB_PATH = "vectorstore/"

def get_rag_chain():

    embeddings = OllamaEmbeddings(model="nomic-embed-text")

    vectorstore = FAISS.load_local(
        DB_PATH,
        embeddings,
        allow_dangerous_deserialization=True
    )

    retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

    llm = ChatOllama(
        model="phi3:mini",
        temperature=0.1,
        streaming=True
    )

    def stream_answer(question: str):

        docs = retriever.invoke(question)

        context = "\n\n".join([doc.page_content for doc in docs])

        prompt = f"""
Answer only from the context below.

Context:
{context}

Question:
{question}
"""

        return llm.stream([HumanMessage(content=prompt)])

    return stream_answer