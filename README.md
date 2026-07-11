# ARTEM - Agentic Retrieval with Temporal-Episodic Memory

ARTEM is an AI-powered Hybrid Event Retrieval System that combines event-based memory, semantic retrieval, and Large Language Models (LLMs) to answer complex queries from historical data.

## 🚀 Features

- Hybrid Event Retrieval
- Temporal-Episodic Memory based reasoning
- AI Assistant for event queries
- JSON dataset processing
- React based interactive interface
- FastAPI backend integration

## 🧠 Architecture

User Query  
↓  
React Frontend  
↓  
FastAPI Backend  
↓  
Event Retriever  
↓  
FusionART Memory Model  
↓  
LLM Response Generation


## 🛠️ Tech Stack

### Frontend
- React.js
- Vite
- CSS

### Backend
- Python
- FastAPI

### AI/ML
- Large Language Models
- Retrieval Augmented Generation
- FusionART
- Event Memory Processing


## 📂 Project Structure
ARTEM
│
├── backend
│ ├── app.py
│ └── frontend
│
├── data_root
│
├── eventProcessor.py
├── eventNormalizer.py
├── eventRetriever.py
├── fusionART.py
│
└── README.md


## ⚙️ Setup

Clone repository:
```bash
git clone https://github.com/jiya170/ARTEM-Hybrid-Event-Retrieval.git

Install backend dependencies:
pip install -r requirements.txt

Run backend:
uvicorn app:app --reload

Run frontend:
npm install
npm run dev

💡 Example Queries
Where did Alice meet Bob?
Show all events related to Alice
When was the ARTEM project completed?

👩‍💻 Author
Jiya
B.Tech Computer Science Engineering
