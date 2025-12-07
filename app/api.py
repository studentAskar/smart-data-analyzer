from fastapi import FastAPI
from app.analyzer import StudentAnalyzer

app = FastAPI()
analyzer = StudentAnalyzer()

@app.get("/stats")
def get_stats():
    return analyzer.compute_stats()
