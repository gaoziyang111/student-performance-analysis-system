import matplotlib.pyplot as plt
import numpy as np

def plot_scores(students):
    names = []
    scores = []

    for student in students.values():
        names.append(student.name)
        scores.append(student.score)

    plt.figure(figsize = (10, 6))
    plt.bar(names, scores)

    plt.title("Student Scores")
    plt.xlabel("Students")
    plt.ylabel("Scores")

    plt.show()

def plot_distribution(students):
    scores = []

    for student in students.values():
        scores.append(student.score)

    plt.figure(figsize = (10, 6))
    plt.hist(scores, bins = 10)

    plt.title("Score Distribution")
    plt.xlabel("Score")
    plt.ylabel("Frequency")

    avg = sum(scores) / len(scores)

    plt.axvline(avg, linestyle = '--')

    plt.show()

def plot_normal_fit(students):
    scores = [student.score for student in students.values()]

    mean = np.mean(scores)
    std = np.std(scores)

    plt.hist(scores, bins = 10, density = True)

    x = np.linspace(min(scores), max(scores), 100)

    y = (1 / (std * np.sqrt(2 * np.pi))) * np.exp(-(x - mean) ** 2 / (2 * std ** 2))

    plt.plot(x, y)

    plt.title("Normal Distribution Fit")

    plt.show()

def plot_boxplot(students):
    scores = [
        student.score
        for student in students.values()
    ]

    plt.figure(figsize = (8, 6))

    plt.boxplot(scores)

    plt.title("Score Boxplot")
    plt.ylabel("Score")

    plt.show()