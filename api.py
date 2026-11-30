import os
from dotenv import load_dotenv
from fastapi import FastAPI, Query
from neo4j import GraphDatabase
from google import genai

load_dotenv()
driver = GraphDatabase.driver(
    os.getenv("NEO4J_URI"),
    auth=(os.getenv("NEO4J_USERNAME"), os.getenv("NEO4J_PASSWORD")),
)
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
app = FastAPI()

@app.get("/search")
def search(q: str = Query(..., min_length=2, max_length=200), k: int = 5):
    k = max(1, min(k, 10))
    res = client.models.embed_content(
        model="gemini-embedding-001",
        contents=q,
        config={"output_dimensionality": 768, "task_type": "RETRIEVAL_QUERY"},
    )
    qvec = res.embeddings[0].values
    with driver.session() as s:
        rows = s.run("""
            CALL db.index.vector.queryNodes('paper_embeddings', $k, $qvec)
            YIELD node, score
            OPTIONAL MATCH (a:Author)--(node)
            RETURN collect(DISTINCT a.name) AS authors,
                   node.year AS year, node.title AS title,
                   node.summary AS summary, node.objective AS objective,
                   score
            ORDER BY score DESC
        """, k=k, qvec=qvec).data()
    return {"results": rows}