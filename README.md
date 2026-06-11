# 📄 Doc Intelligence — RAG Multi-Agent System

Système de questions-réponses sur documents internes (PDF/DOCX) avec citations sources, propulsé par RAG + agents et exécutable en local.

## 🏗️ Architecture

doc_intelligence/
├── ingestion/       # Parsing, chunking, embeddings → ChromaDB
├── rag/             # Chaîne RAG (retrieval + LLM)
├── agents/          # Agent ReAct avec outil de recherche documentaire
├── eval/            # Harness d'évaluation (LLM-as-judge)
├── api.py           # Backend FastAPI
├── frontend/        # Interface React (chat + upload)
└── chroma_db/       # Base vectorielle persistante
## ⚙️ Stack technique

- *LLM*: Groq (Llama 3.3 70B Versatile)
- *Embeddings*: HuggingFace all-MiniLM-L6-v2 (local, gratuit)
- *Vector Store*: ChromaDB (persistant)
- *Framework*: LangChain + LangChain Agents (ReAct)
- *Backend*: FastAPI
- *Frontend*: React + Vite

## 🚀 Installation

```bash
# Cloner le repo
git clone <repo-url>
cd doc_intelligence

# Créer un environnement virtuel
python -m venv venv311
venv311\Scripts\activate  # Windows
source venv311/bin/activate  # Linux/Mac

# Installer les dépendances
pip install -r requirements.txt

# Configurer les variables d'environnement
copy .env.example .env
# Ajouter votre GROQ_API_KEY dans .env

Lancer le projet
1. Backend API

Bash
uvicorn api:app --reload --port 8000

Documentation Swagger : http://localhost:8000/docs
2. Frontend

Bash
cd frontend
npm install
npm run dev
Interface : http://localhost:5173
3. Ingestion en ligne de commande (optionnel)
Bash
python -c "from main import ingest; ingest('mon_document.pdf')"

4. Lancer l'évaluation
Bash
python -m eval.run_eval



📡 Endpoints API
Méthode
Endpoint
Description
GET
/health
Vérifier que l'API tourne
POST
/ingest
Upload et indexer un document (PDF/DOCX)
POST
/chat
Poser une question, obtenir réponse + sources
📊 Évaluation
Le module eval/ mesure automatiquement :
Fidélité : la réponse est-elle fidèle au document source ?
Pertinence : répond-elle bien à la question ?
Complétude : couvre-t-elle tous les aspects ?
Détection d'hallucination
Résultats sauvegardés dans eval/eval_results.json.
🔮 Améliorations futures
[ ] Migration vers langchain-chroma (package dédié)
[ ] Support self-hosted LLM (vLLM/Ollama) avec fallback Groq
[ ] Reranking et hybrid search
[ ] MCP integration pour exposition d'outils aux agents
[ ] Graph RAG pour relations entre documents
📝 Licence
Propriétaire — usage interne uniquement
