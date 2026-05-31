def calculate_average(students):
        if not students:
            return 0
        
        total = 0

        for student in students.values():
            total += student.score

        return total / len(students)

def calculate_variance(students):
        if not students:
            return 0
        
        avg = calculate_average(students)

        total = 0

        for student in students.values():
            total += (student.score - avg) ** 2

        return total / len(students)

def calculate_std(students):
        return calculate_variance(students) ** 0.5

def calculate_median(students):
      scores = sorted(
            student.score for student in students.values()
      )

      n = len(scores)

      if n == 0:
            return 0
      
      if n % 2 == 1:
            return scores[n // 2]
      else:
            return (scores[n // 2 - 1] + scores[n // 2]) / 2
      
def calculate_quartiles(students):
      scores = sorted(
            student.score for student in students.values()
      )

      n = len(scores)

      if n < 4:
            return None
      
      q1 = scores[n // 4]
      q2 = calculate_median(students)
      q3 = scores[(3 * n) // 4]

      return q1, q2, q3

def calculate_iqr(students):
      quartiles = calculate_quartiles(students)

      if not quartiles:
            return 0
      
      q1, _, q3 = quartiles

      return q3 - q1