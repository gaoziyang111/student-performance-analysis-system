from student import Student
from storage import save_data, load_data
from visualization import plot_scores
from visualization import plot_distribution
from visualization import plot_normal_fit
from stats_utils import *
from visualization import plot_boxplot


class StudentManager:
    def __init__(self):
        self.students = load_data()

    def add_student(self, sid, name, score):
        if sid in self.students:
            return False

        student = Student(sid, name, score)
        self.students[sid] = student
        self.save()
        return True

    def find_student(self, sid):
        return self.students.get(sid)

    def remove_student(self, sid):
        if sid in self.students:
            del self.students[sid]
            self.save()
            return True
        return False

    def show_all_students(self):
        if not self.students:
            print("暂无学生数据")
            return

        for student in self.students.values():
            grade = self.get_grade_level(student.score)
            print(f"{student} 等级:{grade}")

    def save(self):
        save_data(self.students)

    def calculate_average(self):
        if not self.students:
            return 0
        
        total = 0

        for student in self.students.values():
            total += student.score

        return total / len(self.students)
    
    def get_highest_score_student(self):
        if not self.students:
            return None
        
        return max(
            self.students.values(),
            key = lambda student : student.score
        )
    
    def get_lowest_score_student(self):
        if not self.students:
            return None

        return min(
        self.students.values(),
        key = lambda student: student.score
    )
    
    def calculate_variance(self):
        if not self.students:
            return 0
        
        avg = self.calculate_average()

        total = 0

        for student in self.students.values():
            total += (student.score - avg) ** 2

        return total / len(self.students)
    
    def rank_students(self):
        sorted_students = sorted(
            self.students.values(),
            key = lambda student : student.score,
            reverse = True
        )

        return sorted_students
    
    def visualize_scores(self):
        plot_scores(self.students)

    def visualize_distribution(self):
        plot_distribution(self.students)

    def calculate_std(self):
        return self.calculate_variance() ** 0.5
    
    def calculate_z_scores(self):
        if not self.students:
            return {}
        
        avg = self.calculate_average()
        std = self.calculate_std()

        if std == 0:
            return {}
        
        z_scores = {}

        for sid, student in self.students.items():
            z = (student.score - avg) / std
            z_scores[sid] = z

        return z_scores
    
    def get_grade_level(self,score):
        if score >= 95:
            return "A"
        elif score >= 90:
            return "B"
        elif score >= 80:
            return "C"
        else:
            return "D"
        

    def detect_outliers(self):
        z_scores = self.calculate_z_scores()

        outliers = []

        for sid, z in z_scores.items():
            if abs(z) > 2:
                outliers.append(self.students[sid])

        return outliers
    
    def visualize_normal_fit(self):
        plot_normal_fit(self.students)

    def update_student(self, sid, new_name = None, new_score = None):
        student = self.find_student(sid)

        if not student:
            return False
        
        if new_name:
            student.name = new_name

        if new_score is not None:
            student.score = new_score

        self.save()
        return True
    
    def calculate_median(self):
        return calculate_median(self.students)
    
    def calculate_quartiles(self):
        return calculate_quartiles(self.students)
    
    def calculate_iqr(self):
        return calculate_iqr(self.students)
    
    def detect_outliers_iqr(self):
        quartiles = self.calculate_quartiles()

        if not quartiles:
            return []
        
        q1, _, q3 = quartiles
        iqr = q3 - q1

        lower = q1 - 1.5 * iqr
        upper = q3 + 1.5 * iqr

        outliers = []

        for student in self.students.values():
            if student.score < lower or student.score > upper:
                outliers.append(student)

        return outliers
    
    def visualize_boxplot(self):
        plot_boxplot(self.students)