from crewai import Agent, Task, Crew, Process
from langchain_groq import ChatGroq
from ingestion.embedder import get_vectorstore
from config import GROQ_API_KEY, GROQ_MODEL

llm = ChatGroq(
    api_key=GROQ_API_KEY,
    model_name=GROQ_MODEL,
    temperature=0
)

def search_documents(query: str) -> str:
    vectorstore = get_vectorstore()
    docs = vectorstore.similarity_search(query, k=4)
    results = []
    for doc in docs:
        source = doc.metadata.get('source', '?')
        page = doc.metadata.get('page', '?')
        results.append(f"[{source} p.{page}]\n{doc.page_content}")
    return "\n\n---\n\n".join(results)

def run_doc_crew(question: str) -> str:
    # Contexte récupéré
    context = search_documents(question)

    # Agent 1 : Retriever
    retriever_agent = Agent(
        role="Document Retriever",
        goal="Extraire les passages les plus pertinents pour répondre à la question",
        backstory="Expert en recherche documentaire, tu identifies précisément les informations clés.",
        llm=llm,
        verbose=True
    )

    # Agent 2 : Analyst
    analyst_agent = Agent(
        role="Document Analyst",
        goal="Analyser les passages et construire une réponse structurée et complète",
        backstory="Expert en analyse de documents, tu structures les informations de façon claire.",
        llm=llm,
        verbose=True
    )

    # Agent 3 : Validator
    validator_agent = Agent(
        role="Citation Validator",
        goal="Vérifier la réponse et ajouter des citations précises vers les sources",
        backstory="Expert en vérification factuelle, tu t'assures que chaque claim est sourcé.",
        llm=llm,
        verbose=True
    )

    # Tâche 1
    task1 = Task(
        description=f"""
        Question: {question}
        
        Contexte disponible:
        {context}
        
        Identifie et liste les passages les plus pertinents pour répondre.
        """,
        expected_output="Liste des passages pertinents avec leurs sources",
        agent=retriever_agent
    )

    # Tâche 2
    task2 = Task(
        description=f"""
        En te basant sur les passages identifiés, 
        construis une réponse complète et structurée à : {question}
        """,
        expected_output="Réponse structurée et détaillée",
        agent=analyst_agent
    )

    # Tâche 3
    task3 = Task(
        description="""
        Valide la réponse et ajoute des citations précises 
        [fichier p.X] pour chaque information importante.
        """,
        expected_output="Réponse finale avec citations complètes",
        agent=validator_agent
    )

    # Crew
    crew = Crew(
        agents=[retriever_agent, analyst_agent, validator_agent],
        tasks=[task1, task2, task3],
        process=Process.sequential,
        verbose=True
    )

    result = crew.kickoff()
    return result