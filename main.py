from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from src.dataset_manager import DatasetManager
from src.performance_analyzer import PerformanceAnalyzer
from src.report_generator import ReportGenerator


def main():
    manager = DatasetManager("./data/students.csv")
    students_info, scores = manager.load_data()
    performance = PerformanceAnalyzer(scores)
    report = ReportGenerator(students_info, performance)
    student_report = report.generate_student_report()
    subject_report = report.generate_subject_report()
    summary_report = report.generate_summary()

    console = Console(force_terminal=True)
    student_table = Table(
        title="Student Performance Report",
        title_style="bold cyan",
        header_style="bold white",
        border_style="bright_blue",
        row_styles=["none", "dim"],
    )
    student_table.add_column("ID", justify="center")
    student_table.add_column("Name")
    student_table.add_column("Average", justify="center")
    student_table.add_column("Rank", justify="center")
    for student in student_report:
        student_table.add_row(
            student["student_id"],
            student["name"],
            f"{student['average']:.2f}",
            f"{student['rank']}",
        )
    console.print(student_table)
    console.print()
    subject_table = Table(
        title="[bold bright_magenta]Subject Report[/bold bright_magenta]",
        title_style="bold bright_magenta",
        header_style="bold bright_cyan",
        border_style="bright_magenta",
        row_styles=["none", "dim"],
        show_lines=True,
    )
    subject_table.add_column("Subject", justify="center")
    subject_table.add_column("Average", justify="center")
    subject_table.add_column("Standard Deviation", justify="center")
    for subject in subject_report:
        subject_table.add_row(
            subject["subject"],
            f"{subject['average']:.2f}",
            f"{subject['standard_deviation']:.2f}",
        )
    console.print(subject_table)

    summary_content = (
        f"Total Students: {summary_report['total_students']}\n"
        f"Pass Rate: {summary_report['pass_rate']:.2f}%\n"
        f"Top Students: {', '.join(summary_report['top_students']) if summary_report['top_students'] else 'None'}\n"
        f"Lowest Students: {', '.join(summary_report['lowest_students']) if summary_report['lowest_students'] else 'None'}\n"
        f"Students needing improvement: {', '.join(summary_report['students_needing_improvement']) if summary_report['students_needing_improvement'] else 'None'}"
    )

    panel = Panel(
        summary_content,
        title="[bold cyan]Performance Summary[/bold cyan]",
        border_style="bright_blue",
        title_align="center",
        padding=(1, 2),
    )
    console.print()
    console.print(panel)


if __name__ == "__main__":
    main()
