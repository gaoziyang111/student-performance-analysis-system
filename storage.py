import json
from student import Student


def save_data(students, filename="data.json"):
    data = {}

    for sid, student in students.items():
        data[sid] = student.to_dict()

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)


def load_data(filename="data.json"):
    try:
        with open(filename, "r", encoding="utf-8") as f:
            data = json.load(f)

        students = {}

        for sid, info in data.items():
            students[sid] = Student(
                info["sid"],
                info["name"],
                info["score"]
            )

        return students

    except FileNotFoundError:
        return {}