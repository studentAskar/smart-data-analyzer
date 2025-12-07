from app.db import Base, engine
from app.analyzer import StudentAnalyzer

Base.metadata.create_all(bind=engine)

if __name__ == "__main__":
    analyzer = StudentAnalyzer()
    analyzer.load_csv("data/students.csv")
    print(analyzer.compute_stats())
