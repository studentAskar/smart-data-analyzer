import pandas as pd
from app.db import SessionLocal
from app.models import Student
from app.functional import avg_grade, filter_by_group
from app.metaclass_registry import BaseAnalyzer

class StudentAnalyzer(BaseAnalyzer):

    def load_csv(self, path):
        df = pd.read_csv(path)
        session = SessionLocal()
        for _, row in df.iterrows():
            stud = Student(name=row["name"], group=row["group"], grade=row["grade"])
            session.add(stud)
        session.commit()

    def compute_stats(self):
        session = SessionLocal()
        students = session.query(Student).all()
        return {
            "count": len(students),
            "avg_grade": avg_grade(students),
            "groups": {g: len(filter_by_group(students, g))
                       for g in set(s.group for s in students)}
        }
