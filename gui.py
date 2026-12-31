import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from src.dataset_manager import DatasetManager
from src.performance_analyzer import PerformanceAnalyzer
from src.report_generator import ReportGenerator


def load_csv():
    selected_file = filedialog.askopenfilename(
        title="Select Student Dataset", filetypes=[("CSV Files", "*.csv")]
    )
    if not selected_file:
        return
    try:
        manager = DatasetManager(selected_file)
        students_info, scores = manager.load_data()
        performance = PerformanceAnalyzer(scores)
        report = ReportGenerator(students_info, performance)
        student_reports = report.generate_student_report()
        subject_reports = report.generate_subject_report()
        summary_report = report.generate_summary()

    except (ValueError, OSError) as error:
        messagebox.showerror("Loading Error", str(error))
        return
    for item in student_table.get_children():
        student_table.delete(item)
    for student in student_reports:
        student_id = student["student_id"]
        name = student["name"]
        average = f"{student['average']:.2f}"
        rank = student["rank"]
        student_table.insert("", "end", values=(student_id, name, average, rank))

    for item in subject_table.get_children():
        subject_table.delete(item)
    for subject_report in subject_reports:
        subject = subject_report["subject"]
        average = f"{subject_report['average']:.2f}"
        standard_deviation = f"{subject_report['standard_deviation']:.2f}"
        subject_table.insert("", "end", values=(subject, average, standard_deviation))

    total_students_var.set(f"Total Students: {summary_report['total_students']}")
    pass_rate = summary_report["pass_rate"]
    pass_rate_var.set(f"Pass Rate: {pass_rate:.1f}%")
    top_students = ", ".join(summary_report["top_students"])
    lowest_students = ", ".join(summary_report["lowest_students"])
    top_students_var.set(f"Top Students: {top_students}")
    lowest_students_var.set(f"Lowest Students: {lowest_students}")
    students_needing_improvement_var.set(
        f"Students Needing Improvement: {', '.join(summary_report['students_needing_improvement'])}"
    )


window = tk.Tk()
window.title("Student Performance Analytics")
window.geometry("1000x700")
window.configure(bg="#0B1120")
style = ttk.Style()
style.theme_use("clam")

style.configure(
    "Treeview",
    background="#172A45",
    foreground="#E6F1FF",
    fieldbackground="#172A45",
    rowheight=35,
    font=("Segoe UI", 10),
)

style.configure(
    "Treeview.Heading",
    background="#263B59",
    foreground="#00E5FF",
    font=("Segoe UI", 10, "bold"),
    relief="flat",
)

style.map(
    "Treeview",
    background=[("selected", "#5B3F91")],
    foreground=[("selected", "#FFFFFF")],
)

total_students_var = tk.StringVar(value="Total Students: -")
pass_rate_var = tk.StringVar(value="Pass Rate: -")
top_students_var = tk.StringVar(value="Top Students: -")
lowest_students_var = tk.StringVar(value="Lowest Students: -")
students_needing_improvement_var = tk.StringVar(value="Students Needing Improvement: -")
# Header Section
header_frame = tk.Frame(
    window,
    bg="#111C30",
    highlightbackground="#263B59",
    highlightthickness=1,
)
header_frame.grid(row=0, column=0, columnspan=2, sticky="nsew")
header_label = tk.Label(
    header_frame,
    text="Student Performance Analytics",
    fg="#E6F1FF",
    bg="#111C30",
    font=("Segoe UI", 18, "bold"),
    padx=20,
    pady=15,
)
header_label.pack(side="left")
load_csv_btn = tk.Button(
    header_frame,
    text="＋  Load CSV",
    font=("Segoe UI", 11, "bold"),
    bg="#00E5FF",
    fg="#0B1120",
    activebackground="#00B8D4",
    activeforeground="#0B1120",
    relief="flat",
    bd=0,
    cursor="hand2",
    padx=22,
    pady=12,
    command=load_csv,
)
load_csv_btn.pack(side="right", padx=20, pady=10)
# Student Performance Section
student_report_frame = tk.Frame(
    window,
    bg="#172A45",
    highlightbackground="#00E5FF",
    highlightthickness=1,
)
student_report_frame.grid(row=1, column=0, sticky="nsew")
student_label = tk.Label(
    student_report_frame,
    text="Student Performance",
    fg="#00E5FF",
    bg="#172A45",
    font=("Segoe UI", 16, "bold"),
    padx=20,
    pady=15,
)
student_label.pack()
student_table = ttk.Treeview(
    student_report_frame,
    columns=("student_id", "name", "average", "rank"),
    show="headings",
)
student_table.heading("student_id", text="Student ID")
student_table.heading("name", text="Name")
student_table.heading("average", text="Average")
student_table.heading("rank", text="Rank")
student_table.column("student_id", width=50, anchor="center")
student_table.column("name", width=100, anchor="center")
student_table.column("average", width=50, anchor="center")
student_table.column("rank", width=50, anchor="center")
student_scrollbar = ttk.Scrollbar(
    student_report_frame, orient="vertical", command=student_table.yview
)
student_table.configure(yscrollcommand=student_scrollbar.set)
student_table.pack(side="left", fill="both", expand=True, padx=10, pady=10)
student_scrollbar.pack(side="right", fill="y")


# Subject Statistics Section
subject_report_frame = tk.Frame(
    window,
    bg="#211B3A",
    highlightbackground="#B388FF",
    highlightthickness=1,
)
subject_report_frame.grid(row=1, column=1, sticky="nsew")
subject_label = tk.Label(
    subject_report_frame,
    text="Subject Statistics",
    fg="#00E5FF",
    bg="#211B3A",
    font=("Segoe UI", 16, "bold"),
    padx=20,
    pady=15,
)
subject_label.pack()
subject_table = ttk.Treeview(
    subject_report_frame,
    columns=("subject", "average", "standard_deviation"),
    show="headings",
)
subject_table.heading("subject", text="Subject")
subject_table.heading("average", text="Average")
subject_table.heading("standard_deviation", text="Standard Deviation")
subject_table.column("subject", width=50, anchor="center")
subject_table.column("average", width=50, anchor="center")
subject_table.column("standard_deviation", width=50, anchor="center")
subject_table.pack(side="left", fill="both", expand=True, padx=10, pady=10)
# Summary Section
summary_frame = tk.Frame(
    window,
    bg="#111C30",
    highlightbackground="#263B59",
    highlightthickness=1,
)
summary_frame.grid(row=2, column=0, columnspan=2, sticky="nsew")
summary_label = tk.Label(
    summary_frame,
    text="Overall Summary",
    fg="#00E5FF",
    bg="#111C30",
    font=("Segoe UI", 16, "bold"),
    padx=20,
    pady=15,
)
summary_label.pack()
summary_content_frame = tk.Frame(summary_frame, bg="#111C30")
summary_content_frame.pack(fill="both", expand=True, padx=15, pady=10)
total_students_label = tk.Label(
    summary_content_frame,
    textvariable=total_students_var,
    fg="#E6F1FF",
    bg="#111C30",
    font=("Segoe UI", 10, "bold"),
    padx=20,
    pady=15,
)
pass_rate_label = tk.Label(
    summary_content_frame,
    textvariable=pass_rate_var,
    fg="#E6F1FF",
    bg="#111C30",
    font=("Segoe UI", 10, "bold"),
    padx=20,
    pady=15,
)
top_students_label = tk.Label(
    summary_content_frame,
    textvariable=top_students_var,
    fg="#E6F1FF",
    bg="#111C30",
    font=("Segoe UI", 10, "bold"),
    padx=20,
    pady=15,
)
lowest_students_label = tk.Label(
    summary_content_frame,
    textvariable=lowest_students_var,
    fg="#E6F1FF",
    bg="#111C30",
    font=("Segoe UI", 10, "bold"),
    padx=20,
    pady=15,
)
students_improvement_label = tk.Label(
    summary_content_frame,
    textvariable=students_needing_improvement_var,
    fg="#E6F1FF",
    bg="#111C30",
    font=("Segoe UI", 10, "bold"),
    padx=20,
    pady=15,
)
total_students_label.pack()
pass_rate_label.pack()
top_students_label.pack()
lowest_students_label.pack()
students_improvement_label.pack()
window.columnconfigure(0, weight=1)
window.columnconfigure(1, weight=1)
window.rowconfigure(0, weight=1)
window.rowconfigure(1, weight=4)
window.rowconfigure(2, weight=2)
window.mainloop()
