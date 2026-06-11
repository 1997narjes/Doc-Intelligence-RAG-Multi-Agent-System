from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from ingestion.embedder import get_vectorstore
from config import GROQ_API_KEY, GROQ_MODEL

PROMPT_TEMPLATE = """
Tu es un assistant expert en analyse de documents.
Utilise UNIQUEMENT le contexte ci-dessous pour répondre.
Cite toujours la source (nom fichier + page).
Si la réponse n'est pas dans le contexte, dis-le clairement.

Contexte:
{context}

Question: {question}

Réponse avec citations:
"""

def format_docs(docs):
    return "\n\n".join(
        f"[Source: {d.metadata.get('source','?')} "
        f"p.{d.metadata.get('page','?')}]\n{d.page_content}"
        for d in docs
    )

def get_rag_chain():
    llm = ChatGroq(
        api_key=GROQ_API_KEY,
        model_name=GROQ_MODEL,
        temperature=0
    )
    
    vectorstore = get_vectorstore()
    retriever = vectorstore.as_retriever(
        search_type="similarity",
        search_kwargs={"k": 3}
    )
    
    prompt = PromptTemplate(
        template=PROMPT_TEMPLATE,
        input_variables=["context", "question"]
    )
    
    chain = (
        {
            "context": retriever | format_docs,
            "question": RunnablePassthrough()
        }
        | prompt
        | llm
        | StrOutputParser()
    )
    
    return chain, retriever