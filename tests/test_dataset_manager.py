import numpy as np
import pytest

from src.dataset_manager import DatasetManager


def test_file(tmp_path):
    csv_content = (
        "student_id,name,math,physics,programming,english\n"
        "1,Ali,18,17,19,16\n"
        "2,Sara,20,19,18,17\n"
    )
    file_path = tmp_path / "students.csv"
    file_path.write_text(csv_content, encoding="utf-8")
    manager = DatasetManager(file_path)
    students_info, all_scores = manager.load_data()

    assert all_scores.shape == (2, 4)
    assert all_scores.dtype == np.float32
    assert len(students_info) == 2


def test_file_not_found(tmp_path):
    file_path = tmp_path / "missing.csv"
    manager = DatasetManager(file_path)
    with pytest.raises(FileNotFoundError):
        manager.load_data()


def test_load_data_with_invalid_score(tmp_path):
    csv_content = (
        "student_id,name,math,physics,programming,english\n"
        "1,Ali,18,17,19,16\n"
        "2,Sara,20,19,25,17\n"
    )
    file_path = tmp_path / "students.csv"
    file_path.write_text(csv_content, encoding="utf-8")
    manager = DatasetManager(file_path)
    with pytest.raises(ValueError):
        manager.load_data()


def test_load_data_with_invalid_data_type_score(tmp_path):
    csv_content = (
        "student_id,name,math,physics,programming,english\n"
        "1,Ali,18,17,19,16\n"
        "2,Sara,20,19,abc,17\n"
    )
    file_path = tmp_path / "students.csv"
    file_path.write_text(csv_content, encoding="utf-8")
    manager = DatasetManager(file_path)
    with pytest.raises(ValueError):
        manager.load_data()


def test_load_data_with_empty_score(tmp_path):
    csv_content = (
        "student_id,name,math,physics,programming,english\n"
        "1,Ali,18,17,19,16\n"
        "2,Sara,20,19,,17\n"
    )
    file_path = tmp_path / "students.csv"
    file_path.write_text(csv_content, encoding="utf-8")
    manager = DatasetManager(file_path)
    with pytest.raises(ValueError):
        manager.load_data()


def test_load_data_with_duplicate_student_id(tmp_path):
    csv_content = (
        "student_id,name,math,physics,programming,english\n"
        "1,Ali,18,17,19,16\n"
        "1,Sara,20,19,20,17\n"
    )
    file_path = tmp_path / "students.csv"
    file_path.write_text(csv_content, encoding="utf-8")
    manager = DatasetManager(file_path)
    with pytest.raises(ValueError):
        manager.load_data()


def test_load_data_with_empty_student_id(tmp_path):
    csv_content = (
        "student_id,name,math,physics,programming,english\n"
        "1,Ali,18,17,19,16\n"
        ",Sara,20,19,20,17\n"
    )
    file_path = tmp_path / "students.csv"
    file_path.write_text(csv_content, encoding="utf-8")
    manager = DatasetManager(file_path)
    with pytest.raises(ValueError):
        manager.load_data()


def test_load_data_with_empty_student_name(tmp_path):
    csv_content = (
        "student_id,name,math,physics,programming,english\n"
        "1,,18,17,19,16\n"
        "2,Sara,20,19,20,17\n"
    )
    file_path = tmp_path / "students.csv"
    file_path.write_text(csv_content, encoding="utf-8")
    manager = DatasetManager(file_path)
    with pytest.raises(ValueError):
        manager.load_data()
