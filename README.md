# ARTEM: Agentic Retrieval with Temporal-Episodic Memory

ARTEM is an AI-powered Hybrid Event Retrieval System that integrates event-based memory, semantic retrieval, and Large Language Models (LLMs) to answer complex queries over historical event data.

The system combines temporal reasoning, episodic memory representation, and intelligent response generation to improve retrieval accuracy and contextual understanding.

---

## Overview

Traditional retrieval systems often face challenges in understanding relationships between events, entities, and time. ARTEM addresses these limitations by introducing a memory-based retrieval pipeline that enables efficient event discovery and context-aware reasoning.

The system includes:

- Event extraction and processing
- Event normalization
- Temporal-episodic memory representation
- Hybrid event retrieval
- LLM-based response generation

---

## Features

- Hybrid event retrieval from structured knowledge sources
- Temporal and episodic memory-based reasoning
- AI assistant for querying historical events
- JSON dataset processing
- React-based interactive interface
- FastAPI backend integration
- Retrieval and generation pipeline

---

## System Architecture

```
User Query
     |
     v
React Frontend
     |
     v
FastAPI Backend
     |
     v
Event Retrieval Engine
     |
     v
FusionART Memory Model
     |
     v
LLM Response Generation
```

---

## Technology Stack

### Frontend
- React.js
- Vite
- CSS

### Backend
- Python
- FastAPI

### Artificial Intelligence
- Large Language Models (LLMs)
- Retrieval Augmented Generation (RAG)
- FusionART
- Temporal-Episodic Memory Processing

---

## Project Structure

```
ARTEM
|
|-- backend
|   |-- app.py
|   |-- frontend
|
|-- data_root
|
|-- eventProcessor.py
|-- eventNormalizer.py
|-- eventRetriever.py
|-- fusionART.py
|
|-- ARTEM_evaluation.py
|-- STEM_evaluation.py
|
|-- README.md
```

---

## Installation and Setup

### Clone Repository

```bash
git clone https://github.com/jiya170/ARTEM-Hybrid-Event-Retrieval.git
```

### Backend Setup

```bash
cd backend
pip install -r requirements.txt
```

Create a `.env` file and add required API keys:

```
GROQ_API_KEY=your_api_key_here
```

Run backend server:

```bash
uvicorn app:app --reload
```

### Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

---

## Example Queries

The system can answer queries such as:

- Where did Alice meet Bob?
- Show all events related to Alice.
- When was the ARTEM project completed?

---

## Research Motivation

ARTEM explores the integration of agentic retrieval and temporal-episodic memory for improving AI reasoning systems.

By combining structured event understanding with LLM-based generation, ARTEM aims to provide accurate, context-aware, and efficient responses.

---

## Author

**Jiya**

B.Tech Computer Science Engineering

Research Interests:

- Large Language Models
- Retrieval Augmented Generation
- AI Memory Systems
- Intelligent Retrieval Architectures
