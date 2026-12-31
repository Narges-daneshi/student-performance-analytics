import numpy as np
import pytest

from src.performance_analyzer import PerformanceAnalyzer
from src.report_generator import ReportGenerator


@pytest.fixture
def scores():
    scores = np.array([[18, 16, 20, 14], [10, 12, 14, 16], [8, 10, 12, 14]])
    return scores


@pytest.fixture
def students_info():
    students_info = [
        {"student_id": "101", "name": "Ali"},
        {"student_id": "104", "name": "Mina"},
        {"student_id": "106", "name": "Neda"},
    ]
    return students_info


@pytest.fixture
def scores_without_improvement():
    scores_without_improvement = np.array(
        [[18, 16, 20, 14], [17, 15, 14, 16], [18, 15, 12, 14]]
    )
    return scores_without_improvement


def test_student_report_count(students_info, scores):
    performance = PerformanceAnalyzer(scores)
    report = ReportGenerator(students_info, performance)
    result = report.generate_student_report()
    assert len(result) == len(students_info)


def test_student_report_first_record(students_info, scores):
    performance = PerformanceAnalyzer(scores)
    report = ReportGenerator(students_info, performance)
    result = report.generate_student_report()
    assert result[0]["student_id"] == "101"
    assert result[0]["name"] == "Ali"
    assert result[0]["average"] == 17
    assert result[0]["rank"] == 1


def test_ranking(students_info, scores):
    performance = PerformanceAnalyzer(scores)
    report = ReportGenerator(students_info, performance)
    result = report.generate_student_report()
    result_ranking = [record["rank"] for record in result]
    result_names = [record["name"] for record in result]
    assert result_ranking == [1, 2, 3]
    assert result_names == ["Ali", "Mina", "Neda"]


def test_subject_report_count(students_info, scores):
    performance = PerformanceAnalyzer(scores)
    report = ReportGenerator(students_info, performance)
    result = report.generate_subject_report()
    assert len(result) == 4


def test_subject_report_first_record(students_info, scores):
    performance = PerformanceAnalyzer(scores)
    report = ReportGenerator(students_info, performance)
    result = report.generate_subject_report()
    assert result[0]["subject"] == "Math"
    assert result[0]["average"] == 12
    assert result[0]["standard_deviation"] == pytest.approx(4.3204938)


def test_subject_report_all_records(students_info, scores):
    performance = PerformanceAnalyzer(scores)
    report = ReportGenerator(students_info, performance)
    result = report.generate_subject_report()
    result_subjects = [record["subject"] for record in result]
    result_averages = [record["average"] for record in result]
    assert result_subjects == ["Math", "Physics", "Programming", "English"]
    assert result_averages == pytest.approx([12, 12.6666667, 15.3333333, 14.6666667])


def test_summary_total_students_and_pass_rate(students_info, scores):
    performance = PerformanceAnalyzer(scores)
    report = ReportGenerator(students_info, performance)
    result = report.generate_summary()
    assert result["total_students"] == 3
    assert result["pass_rate"] == pytest.approx(100.0)


def test_summary_top_and_lowest_students(students_info, scores):
    performance = PerformanceAnalyzer(scores)
    report = ReportGenerator(students_info, performance)
    result = report.generate_summary()
    assert result["top_students"] == ["Ali"]
    assert result["lowest_students"] == ["Neda"]


def test_summary_students_needing_improvement(students_info, scores):
    performance = PerformanceAnalyzer(scores)
    report = ReportGenerator(students_info, performance)
    result = report.generate_summary()
    assert result["students_needing_improvement"] == ["Neda"]


def test_students_without_needing_improvement(
    students_info, scores_without_improvement
):
    performance = PerformanceAnalyzer(scores_without_improvement)
    report = ReportGenerator(students_info, performance)
    result = report.generate_summary()
    assert result["students_needing_improvement"] == []
