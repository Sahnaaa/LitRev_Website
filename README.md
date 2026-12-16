# LitRev: Graph RAG Literature Search

LitRev is a literature-search system built on arXiv papers. You enter a keyword, and it retrieves the most relevant papers from a Neo4j graph database, then shows each paper's title, year, authors and an LLM-generated summary.

> Status: work in progress. The data pipeline and retrieval are working; the website front end (WordPress) is the next step.

## Features

- Collects paper metadata from arXiv and saves it as `papers.json`
- Removes duplicate papers using `arxiv_id`
- Stores papers, authors and relationships as a graph in Neo4j AuraDB
- Generates 768-dimension embeddings with the Gemini API (`gemini-embedding-001`) and stores them on `Paper` nodes
- Vector search retrieval over the graph
- Gemini-generated output for each result:
  - **Summary** (70-100 words)
  - **Main Objective** (2-3 sentences)

## Tech Stack

| Area | Tools |
|------|-------|
| Language | Python 3.10 |
| Data source | arXiv API |
| Database | Neo4j AuraDB |
| Embeddings and LLM | Google Gemini API |
| Development | VS Code, Jupyter notebooks |
| Front end (planned) | WordPress |

## Project Structure

```
LitRev_Website/
├── Data Collection/        # Notebooks for collecting and cleaning arXiv data
├── papers.json             # Cleaned arXiv papers (deduplicated by arxiv_id)
├── .env                    # API keys and DB credentials (not committed)
├── requirements.txt
└── README.md
```

## How It Works

1. **Collect**: fetch papers from arXiv and save to `papers.json`
2. **Clean**: drop duplicates by `arxiv_id`
3. **Load**: create `Paper` (and related) nodes in Neo4j AuraDB
4. **Embed**: generate Gemini embeddings and store them on the nodes
5. **Search**: embed the user's keyword, run vector search, return the top matches
6. **Summarise**: use Gemini to produce a short summary and main objective from each abstract

Result table columns: Name, Year, Title, Summary, Main Objective.

## Setup

```bash
# 1. Clone the repo
git clone https://github.com/<Sahnaa>/LitRev_Website.git
cd LitRev_Website

# 2. Create and activate a virtual environment (Windows)
python -m venv venv
venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt
```

Create a `.env` file in the project root:

```
NEO4J_URI=your_auraDB_uri
NEO4J_USERNAME=your_username
NEO4J_PASSWORD=your_password
GEMINI_API_KEY=your_gemini_key
```

Never commit your `.env` file. Make sure it is listed in `.gitignore`.

## Roadmap

- [x] arXiv data collection
- [x] Deduplication and cleaning
- [x] Load graph into Neo4j AuraDB
- [x] Gemini embeddings on Paper nodes
- [x] Vector search retrieval
- [x] Summary and main objective generation
- [ x] Finish embedding the remaining papers
- [ x] Keyword search interface
- [x] WordPress front end
- [x] Deploy and share demo

## Author

**Sahana Bhat**
MCA graduate | Python, ML, NLP, GenAI, RAG, Graph RAG
Wordpress Work Done almost 70% just the UI/UX part is remaining!
The pending work need to be completed ASAP