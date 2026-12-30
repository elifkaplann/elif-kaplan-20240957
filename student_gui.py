import tkinter as tk
from tkinter import messagebox, ttk


class Student:
    def __init__(self, student_id: str, name: str, department: str, gpa: float = 0.0) -> None:
        self.student_id = student_id
        self.name = name
        self.department = department
        self.gpa = gpa

    def to_tuple(self) -> tuple[str, str, str, str]:
        return (self.student_id, self.name, self.department, f"{self.gpa:.2f}")


class StudentGUI:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Student Management GUI")
        self.root.geometry("680x400")

        self.students: list[Student] = []

        form = ttk.Frame(root, padding=12)
        form.pack(fill="x")

        ttk.Label(form, text="ID").grid(row=0, column=0, sticky="w", padx=(0, 6))
        self.id_entry = ttk.Entry(form, width=14)
        self.id_entry.grid(row=1, column=0, padx=(0, 8))

        ttk.Label(form, text="Ad Soyad").grid(row=0, column=1, sticky="w", padx=(0, 6))
        self.name_entry = ttk.Entry(form, width=22)
        self.name_entry.grid(row=1, column=1, padx=(0, 8))

        ttk.Label(form, text="Bölüm").grid(row=0, column=2, sticky="w", padx=(0, 6))
        self.dept_entry = ttk.Entry(form, width=20)
        self.dept_entry.grid(row=1, column=2, padx=(0, 8))

        ttk.Label(form, text="GPA").grid(row=0, column=3, sticky="w", padx=(0, 6))
        self.gpa_entry = ttk.Entry(form, width=8)
        self.gpa_entry.grid(row=1, column=3, padx=(0, 8))

        ttk.Button(form, text="Ekle", command=self.add_student).grid(row=1, column=4, padx=(0, 4))
        ttk.Button(form, text="Sil", command=self.delete_selected).grid(row=1, column=5)

        columns = ("id", "name", "department", "gpa")
        self.tree = ttk.Treeview(root, columns=columns, show="headings", height=14)
        self.tree.heading("id", text="ID")
        self.tree.heading("name", text="Ad Soyad")
        self.tree.heading("department", text="Bölüm")
        self.tree.heading("gpa", text="GPA")

        self.tree.column("id", width=110)
        self.tree.column("name", width=220)
        self.tree.column("department", width=220)
        self.tree.column("gpa", width=80, anchor="center")

        self.tree.pack(fill="both", expand=True, padx=12, pady=(0, 12))

    def add_student(self) -> None:
        student_id = self.id_entry.get().strip()
        name = self.name_entry.get().strip()
        department = self.dept_entry.get().strip()
        gpa_raw = self.gpa_entry.get().strip() or "0.0"

        if not student_id or not name or not department:
            messagebox.showwarning("Eksik Bilgi", "ID, Ad Soyad ve Bölüm alanlarını doldur.")
            return

        try:
            gpa = float(gpa_raw)
            if not (0.0 <= gpa <= 4.0):
                raise ValueError
        except ValueError:
            messagebox.showerror("Hatalı GPA", "GPA 0.0 ile 4.0 arasında sayı olmalı.")
            return

        student = Student(student_id, name, department, gpa)
        self.students.append(student)
        self.tree.insert("", "end", values=student.to_tuple())

        self.id_entry.delete(0, "end")
        self.name_entry.delete(0, "end")
        self.dept_entry.delete(0, "end")
        self.gpa_entry.delete(0, "end")

    def delete_selected(self) -> None:
        selected = self.tree.selection()
        if not selected:
            messagebox.showinfo("Seçim Yok", "Silmek için listeden bir öğrenci seç.")
            return
        for item in selected:
            idx = self.tree.index(item)
            self.tree.delete(item)
            if 0 <= idx < len(self.students):
                self.students.pop(idx)


if __name__ == "__main__":
    root = tk.Tk()
    StudentGUI(root)
    root.mainloop()
