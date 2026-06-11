from ingestion.parser import parse_file
from ingestion.chunker import chunk_documents
from ingestion.embedder import store_chunks
from rag.retriever import get_rag_chain

from agents.doc_agents import run_doc_crew


def ingest(file_path: str):
    print(f"\n📄 Ingestion de : {file_path}")
    docs = parse_file(file_path)
    chunks = chunk_documents(docs)
    store_chunks(chunks)
    print("🎉 Ingestion terminée !\n")

def ask(question: str):
    print(f"\n❓ Question: {question}")
    chain, retriever = get_rag_chain()
    
    # Réponse
    response = chain.invoke(question)
    print(f"\n💬 Réponse:\n{response}")
    
    # Sources
    docs = retriever.invoke(question)
    print("\n📚 Sources:")
    for doc in docs:
        print(f"  - {doc.metadata.get('source')} "
              f"(page {doc.metadata.get('page', '?')})")


def ask_crew(question: str):
    print(f"\n🤖 Crew Question: {question}\n")
    result = run_doc_crew(question)
    print(f"\n✅ Résultat final:\n{result}")


if __name__ == "__main__":
    # Test question sur ton CV
    ask("Quelles sont les compétences principales de cette personne ?")