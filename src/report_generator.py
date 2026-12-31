class ReportGenerator:
    def __init__(self, students_info, performance_analyzer):
        self.students_info = students_info
        self.performance_analyzer = performance_analyzer

    def generate_student_report(self):
        student_report = []
        averages = self.performance_analyzer.calculate_student_averages()
        ranking = self.performance_analyzer.rank_students()
        for rank, student_index in enumerate(ranking, start=1):
            student = self.students_info[student_index]
            student_report.append(
                {
                    "student_id": student["student_id"],
                    "name": student["name"],
                    "average": averages[student_index],
                    "rank": rank,
                }
            )
        return student_report

    def generate_subject_report(self):
        subject_report = []
        subject_averages = self.performance_analyzer.calculate_subject_averages()
        subject_std = self.performance_analyzer.calculate_subject_std()
        subjects = ("Math", "Physics", "Programming", "English")
        result = zip(subjects, subject_averages, subject_std)
        for subject, average, std in result:
            subject_report.append(
                {"subject": subject, "average": average, "standard_deviation": std}
            )
        return subject_report

    def generate_summary(self):
        summary_report = {}
        number_of_students = len(self.students_info)
        student_rate = self.performance_analyzer.calculate_student_pass_rate()
        top_students = self.performance_analyzer.find_top_students()
        lowest_students = self.performance_analyzer.find_lowest_students()
        students_needing_improvement = (
            self.performance_analyzer.find_students_needing_improvement()
        )
        summary_report["total_students"] = number_of_students
        summary_report["pass_rate"] = student_rate
        top_students_list = [
            self.students_info[index]["name"] for index in top_students
        ]
        lowest_students_list = [
            self.students_info[index]["name"] for index in lowest_students
        ]
        summary_report["top_students"] = top_students_list
        summary_report["lowest_students"] = lowest_students_list
        students_needing_improvement_list = [
            self.students_info[student_index]["name"]
            for student_index in students_needing_improvement
        ]
        summary_report["students_needing_improvement"] = (
            students_needing_improvement_list
        )
        return summary_report
