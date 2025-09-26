class Student:
    def __init__(self, name, group, grades):
        self.name = name
        self.group = group
        self.grades = list(map(float, grades))

    def average_grade(self):
        return sum(self.grades) / len(self.grades)

    def is_excellent(self):
        return self.average_grade() >= 4.5


students = []
with open("students.txt", "r", encoding="utf-8") as f:
    for line in f:
        name, group, grades_str = line.strip().split(";")
        grades = grades_str.split(",")
        students.append(Student(name, group, grades))

with open("excellent_students.txt", "w", encoding="utf-8") as f:
    for s in students:
        if s.is_excellent():
            f.write(f"{s.name} - {s.group}\n")

from collections import defaultdict
group_grades = defaultdict(list)

for s in students:
    group_grades[s.group].append(s.average_grade())

for group, avgs in group_grades.items():
    print(f"Группа {group}: средний балл = {sum(avgs) / len(avgs):.2f}")