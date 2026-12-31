import numpy as np
import pytest

from src.performance_analyzer import PerformanceAnalyzer


@pytest.fixture
def scores():
    scores = np.array([[18, 16, 20, 14], [10, 12, 14, 16], [8, 10, 12, 14]])
    return scores


def test_student_averages(scores):
    performance = PerformanceAnalyzer(scores)
    result = performance.calculate_student_averages()
    expected = np.array([17, 13, 11])
    np.testing.assert_array_equal(result, expected)


def test_subject_averages(scores):
    performance = PerformanceAnalyzer(scores)
    result = performance.calculate_subject_averages()
    expected = np.array([12, 12.66666667, 15.33333333, 14.66666667])
    np.testing.assert_allclose(result, expected)


def test_rank_students(scores):
    performance = PerformanceAnalyzer(scores)
    result = performance.rank_students()
    expected = np.array([0, 1, 2])
    np.testing.assert_array_equal(result, expected)


def test_find_top_students_single_result(scores):
    performance = PerformanceAnalyzer(scores)
    result = performance.find_top_students()
    expected = np.array([0])
    np.testing.assert_array_equal(result, expected)


def test_find_lowest_students_single_result(scores):
    performance = PerformanceAnalyzer(scores)
    result = performance.find_lowest_students()
    expected = np.array([2])
    np.testing.assert_array_equal(result, expected)


def test_find_top_students():
    scores = np.array([[18, 16, 20, 14], [10, 12, 14, 16], [18, 16, 20, 14]])
    performance = PerformanceAnalyzer(scores)
    result = performance.find_top_students()
    expected = np.array([0, 2])
    np.testing.assert_array_equal(result, expected)


def test_find_lowest_students():
    scores = np.array([[18, 16, 20, 14], [10, 12, 14, 16], [18, 16, 20, 14]])
    performance = PerformanceAnalyzer(scores)
    result = performance.find_lowest_students()
    expected = np.array([1])
    np.testing.assert_array_equal(result, expected)


def test_student_pass_rate(scores):
    performance = PerformanceAnalyzer(scores)
    result = performance.calculate_student_pass_rate()
    expected = 100.0
    assert result == pytest.approx(expected)


def test_subject_std(scores):
    performance = PerformanceAnalyzer(scores)
    result = performance.calculate_subject_std()
    expected = np.array([4.3204938, 2.4944383, 3.3993463, 0.9428090])
    np.testing.assert_allclose(result, expected)


def test_find_students_needing_improvement(scores):
    performance = PerformanceAnalyzer(scores)
    result = performance.find_students_needing_improvement()
    expected = np.array([2])
    np.testing.assert_array_equal(result, expected)


def test_single_student_dataset():
    scores = np.array([[18, 16, 20, 14]])
    performance = PerformanceAnalyzer(scores)
    np.testing.assert_array_equal(
        performance.calculate_student_averages(), np.array([17])
    )
    np.testing.assert_array_equal(
        performance.calculate_subject_averages(), np.array([18, 16, 20, 14])
    )
    np.testing.assert_array_equal(performance.rank_students(), np.array([0]))
    np.testing.assert_array_equal(performance.find_top_students(), np.array([0]))
    np.testing.assert_array_equal(performance.find_lowest_students(), np.array([0]))


def test_zero_standard_deviation():
    scores = np.array([[15, 15, 15, 15], [15, 15, 15, 15], [15, 15, 15, 15]])
    performance = PerformanceAnalyzer(scores)
    np.testing.assert_array_equal(
        performance.calculate_subject_std(), np.array([0, 0, 0, 0])
    )


def test_zero_pass_rate():
    scores = np.array([[5, 6, 7, 8], [4, 5, 6, 7], [2, 4, 5, 6]])
    performance = PerformanceAnalyzer(scores)
    expected = 0.0
    assert performance.calculate_student_pass_rate() == pytest.approx(expected)


def test_scores_ndim():
    scores = np.array([5, 6, 7, 8])
    with pytest.raises(ValueError, match="2D array"):
        PerformanceAnalyzer(scores)


def test_scores_size():
    scores = np.empty((0, 4))
    with pytest.raises(ValueError, match="at least one row"):
        PerformanceAnalyzer(scores)


def test_scores_columns():
    scores = np.ones((3, 5))
    with pytest.raises(ValueError, match="must contain exactly"):
        PerformanceAnalyzer(scores)


def test_scores_type():
    scores = np.array([[18, 16, 20, 14], [10, "hello", 14, 16]])
    with pytest.raises(ValueError, match="must contain numeric values"):
        PerformanceAnalyzer(scores)


def test_negative_scores():
    scores = np.array([[18, 16, 20, 14], [10, -3, 14, 16]])
    with pytest.raises(ValueError, match="must be between 0 and 20."):
        PerformanceAnalyzer(scores)


def test_scores_above_maximum():
    scores = np.array([[18, 16, 20, 14], [10, 25, 14, 16]])
    with pytest.raises(ValueError, match="must be between 0 and 20."):
        PerformanceAnalyzer(scores)


def test_students_without_improvement():
    scores = np.array([[18, 16, 20, 14], [10, 20, 14, 16]])
    performance = PerformanceAnalyzer(scores)
    result = performance.find_students_needing_improvement()
    expected = np.array([], dtype=int)
    np.testing.assert_array_equal(result, expected)
