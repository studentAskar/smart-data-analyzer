from functools import reduce

def avg_grade(students):
    grades = list(map(lambda s: s.grade, students))
    return reduce(lambda a, b: a + b, grades) / len(grades)

def filter_by_group(students, group):
    return list(filter(lambda s: s.group == group, students))
