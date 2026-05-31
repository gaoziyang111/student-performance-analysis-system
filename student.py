class Student:
    def __init__(self, sid, name, score):
        self.sid = sid
        self.name = name
        self.score = score

    def __str__(self):
        return f"[学号: {self.sid}] {self.name} - 成绩: {self.score:.2f}"

    def to_dict(self):
        return {
            "sid": self.sid,
            "name": self.name,
            "score": self.score
        }