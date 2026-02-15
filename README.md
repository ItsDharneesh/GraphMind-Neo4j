#  GraphMind — Conversational LLM-Powered Neo4j Query Engine

> A conversational graph intelligence system that translates natural language into Cypher queries and executes them against a Neo4j movie knowledge graph using GPT-4o.

---

##  Project Overview

GraphMind is an LLM-powered interface for querying a Neo4j graph database using plain English.

It leverages:

- **OpenAI GPT-4o** for structured reasoning
- **LangChain GraphCypherQAChain** for Cypher generation
- **Neo4j AuraDB** for graph storage and execution
- **Conversational memory** for contextual follow-up queries

The system dynamically converts user questions into executable Cypher queries and returns grounded answers from the graph database.

---

##  Architecture

```text
User Input
    ↓
GPT-4o (OpenAI)
    ↓
GraphCypherQAChain
    ↓
Generated Cypher Query
    ↓
Neo4j AuraDB
    ↓
Structured Result
    ↓
Natural Language Answer
```

---

##  Key Features

- **Natural Language → Cypher Translation**
  - Automatically generates schema-aware Cypher queries

- **Conversational Context**
  - Maintains chat history
  - Supports pronoun resolution
  - Enables follow-up reasoning

- **Graph Execution Pipeline**
  - Real-time query execution on Neo4j
  - Structured result grounding

- **Educational & Reproducible**
  - Clean modular structure
  - Minimal setup
  - Easy experimentation

---

##  Graph Schema

```cypher
(:Person)-[:ACTED_IN]->(:Movie)
(:Person)-[:DIRECTED]->(:Movie)
(:Movie)-[:IN_GENRE]->(:Genre)
```

Dataset is loaded via Neo4j `LOAD CSV` from a curated movie dataset.

---

##  Project Structure

```text
GraphMind-Neo4j/
│
├── Primary/
│   └── app/
│       ├── load_data.py   # Loads CSV data into Neo4j
│       ├── schema.py      # Prints detected graph schema
│       └── main.py        # Conversational LLM interface
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

##  Installation

```bash
git clone https://github.com/ItsDharneesh/GraphMind-Neo4j.git
cd GraphMind-Neo4j

python -m venv venv
venv\Scripts\activate  # Windows

pip install -r requirements.txt
```

---

##  Environment Variables

Create a `.env` file in the root directory:

```env
NEO4J_URI=neo4j+s://your-database.databases.neo4j.io
NEO4J_USERNAME=neo4j
NEO4J_PASSWORD=your_password
OPENAI_API_KEY=your_openai_key
```

---

##  Load Dataset (Run Once)

```bash
python Primary/app/load_data.py
```

---

##  Verify Schema (Optional)

```bash
python Primary/app/schema.py
```

---

##  Run the Application

```bash
python Primary/app/main.py
```

---

##  Example Queries

```
Who directed Toy Story?
Who were the actors of Casino?
What genres does Casino belong to?
What other movies did he direct?
```

---

##  Tech Stack

**Python • Neo4j AuraDB • LangChain • OpenAI GPT-4o • python-dotenv**

---

##  Potential Extensions

- LangGraph-based multi-step reasoning agent
- Query safety guardrails
- Confidence scoring layer
- Web UI (Streamlit / Gradio)
- Hybrid Graph-RAG retrieval integration

---

##  Author

Built as a graph-LLM integration project demonstrating reliable natural language to Cypher query generation with conversational reasoning.
