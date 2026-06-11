from eval.evaluator import run_eval_suite

# Tes cas de test
TEST_CASES = [
    {
        "question": "Quelles sont les compétences principales ?",
        "expected_keywords": ["LangChain", "RAG", "Python"]
    },
    {
        "question": "Quelle est l'expérience professionnelle ?",
        "expected_keywords": ["développement", "applications"]
    },
    {
        "question": "Quels frameworks IA sont mentionnés ?",
        "expected_keywords": ["CrewAI", "LangGraph", "Groq"]
    }
]

if __name__ == "__main__":
    print("🧪 Lancement de l'évaluation...\n")
    results = run_eval_suite(TEST_CASES)

    print(f"\n📊 RÉSULTATS:")
    print(f"  Score moyen     : {results['score_moyen']}/10")
    print(f"  Hallucinations  : {results['hallucinations_detectees']}")
    print(f"  Questions testées: {results['total_questions']}")
    print(f"\n✅ Rapport sauvegardé dans eval/eval_results.json")