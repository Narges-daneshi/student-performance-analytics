import numpy as np


class PerformanceAnalyzer:
    def __init__(self, scores):
        if np.ndim(scores) != 2:
            raise ValueError("Scores must be a 2D array.")
        if np.size(scores) == 0:
            raise ValueError("Scores must have at least one row.")
        if scores.shape[1] != 4:
            raise ValueError("Scores must contain exactly 4 columns.")
        if not np.issubdtype(scores.dtype, np.number) or np.issubdtype(
            scores.dtype, np.complexfloating
        ):
            raise ValueError("Scores must contain numeric values.")
        if not np.all((scores >= 0) & (scores <= 20)):
            raise ValueError("Scores must be between 0 and 20.")

        self.scores = scores

    def calculate_student_averages(self):
        students_averages = np.mean(self.scores, axis=1)
        return students_averages

    def calculate_subject_averages(self):
        subject_averages = np.mean(self.scores, axis=0)
        return subject_averages

    def rank_students(self):
        students_averages = self.calculate_student_averages()
        rank = np.argsort(students_averages)[::-1]
        return rank

    def find_top_students(self):
        averages = self.calculate_student_averages()
        top_student = np.max(averages)
        top_students = np.where(top_student == averages)
        return top_students[0]

    def find_lowest_students(self):
        averages = self.calculate_student_averages()
        lowest_student = np.min(averages)
        lowest_students = np.where(lowest_student == averages)
        return lowest_students[0]

    def calculate_student_pass_rate(self):
        average = self.calculate_student_averages()
        pass_student = np.sum(average >= 10)
        pass_rate = pass_student / len(average) * 100
        return pass_rate

    def calculate_subject_std(self):
        std = np.std(self.scores, axis=0)
        return std

    def find_students_needing_improvement(self):
        average = self.calculate_student_averages()
        return np.where(average < 12)[0]
