import csv
from pathlib import Path
from typing import ClassVar

import numpy as np


class DatasetManager:
    REQUIRED_COLUMNS: ClassVar[set[str]] = {
        "student_id",
        "name",
        "math",
        "physics",
        "programming",
        "english",
    }
    SCORE_COLUMNS: ClassVar[tuple[str, ...]] = (
        "math",
        "physics",
        "programming",
        "english",
    )

    def __init__(self, filepath: str) -> None:
        self.filepath = Path(filepath)

    def load_data(self) -> tuple[list[dict[str, str]], np.ndarray]:
        if not self.filepath.exists():
            raise FileNotFoundError("File not found.")

        if not self.filepath.is_file() or self.filepath.suffix.lower() != ".csv":
            raise ValueError("The file must be a CSV file.")

        with open(self.filepath, encoding="utf-8-sig", newline="") as csv_file:
            reader = csv.DictReader(csv_file)

            if reader.fieldnames is None:
                raise ValueError("The file doesn't have a header.")

            missing_fields = self.REQUIRED_COLUMNS - set(reader.fieldnames)

            if missing_fields:
                raise ValueError("Some fields are missing.")

            records = list(reader)
            self.validate_records(records)
            students_info = []
            all_scores = []
            for record in records:
                scores = []
                students_info.append(
                    {
                        "student_id": record["student_id"].strip(),
                        "name": record["name"].strip(),
                    }
                )
                for score in self.SCORE_COLUMNS:
                    scores.append(record[score])

                all_scores.append(scores)

            all_scores = np.array(all_scores, dtype=np.float32)
            return students_info, all_scores

    def validate_records(self, records: list[dict[str, str]]) -> None:
        if not records:
            raise ValueError("No records found in the dataset.")
        ids = set()
        for record in records:
            student_id = record["student_id"]
            if student_id is None or not student_id.strip():
                raise ValueError("Student ID cannot be empty.")
            if student_id.strip() in ids:
                raise ValueError("Student ID must be unique.")
            else:
                ids.add(student_id.strip())

            if record["name"] is None or not record["name"].strip():
                raise ValueError("Name cannot be empty.")

            for score in self.SCORE_COLUMNS:
                if record[score] is None or not record[score].strip():
                    raise ValueError(f"{score} score can not be empty.")
                try:
                    score_value = float(record[score])
                except ValueError as error:
                    raise ValueError(
                        f"{score} score must be a valid number."
                    ) from error

                if not 0 <= score_value <= 20:
                    raise ValueError(f"{score} score must be between 0 and 20.")
