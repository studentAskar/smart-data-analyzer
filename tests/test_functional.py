from app.functional import avg_grade
from types import SimpleNamespace

def test_avg_grade():
    studs = [
        SimpleNamespace(grade=100),
        SimpleNamespace(grade=80),
        SimpleNamespace(grade=60)
    ]
    assert avg_grade(studs) == 80
