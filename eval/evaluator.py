from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from ingestion.embedder import get_vectorstore
from rag.retriever import get_rag_chain
from config import GROQ_API_KEY, GROQ_MODEL
import json, datetime

llm = ChatGroq(api_key=GROQ_API_KEY, model_name=GROQ_MODEL, temperature=0)

EVAL_PROMPT = PromptTemplate.from_template("""
Tu es un évaluateur expert. Évalue cette réponse RAG.

Question: {question}
Réponse générée: {answer}
Contexte source: {context}

Évalue sur 3 critères (score 0-10):
1. Fidélité: la réponse est-elle fidèle au contexte ?
2. Pertinence: répond-elle bien à la question ?
3. Complétude: est-elle complète ?

Réponds UNIQUEMENT en JSON:
{{
  "fidelite": score,
  "pertinence": score,
  "completude": score,
  "score_global": moyenne,
  "hallucination_detectee": true/false,
  "commentaire": "explication courte"
}}
""")

def evaluate_answer(question: str, answer: str) -> dict:
    vectorstore = get_vectorstore()
    docs = vectorstore.similarity_search(question, k=3)
    context = "\n".join([d.page_content for d in docs])

    chain = EVAL_PROMPT | llm
    result = chain.invoke({
        "question": question,
        "answer": answer,
        "context": context
    })

    try:
        text = result.content.strip()
        text = text.replace("```json", "").replace("```", "").strip()
        return json.loads(text)
    except:
        return {"error": "Parse failed", "raw": result.content}

def run_eval_suite(test_cases: list[dict]) -> dict:
    """
    test_cases = [
        {"question": "...", "expected_keywords": ["mot1", "mot2"]}
    ]
    """
    results = []
    chain, retriever = get_rag_chain()

    for case in test_cases:
        question = case["question"]
        answer = chain.invoke(question)
        scores = evaluate_answer(question, answer)

        # Vérifier keywords attendus
        keywords_found = []
        if "expected_keywords" in case:
            keywords_found = [
                kw for kw in case["expected_keywords"]
                if kw.lower() in answer.lower()
            ]

        results.append({
            "question": question,
            "answer": answer,
            "scores": scores,
            "keywords_found": keywords_found,
            "keywords_expected": case.get("expected_keywords", [])
        })

    # Résumé global
    valid = [r for r in results if "error" not in r["scores"]]
    avg_global = sum(
        r["scores"].get("score_global", 0) for r in valid
    ) / len(valid) if valid else 0

    hallucinations = sum(
        1 for r in valid
        if r["scores"].get("hallucination_detectee", False)
    )

    summary = {
        "timestamp": datetime.datetime.now().isoformat(),
        "total_questions": len(results),
        "score_moyen": round(avg_global, 2),
        "hallucinations_detectees": hallucinations,
        "resultats": results
    }

    # Sauvegarder
    with open("eval/eval_results.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)

    return summary