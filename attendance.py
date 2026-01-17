from tkinter import *
from tkinter import ttk
import csv
import os


class AttendanceMarker:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1200x700+150+50")
        self.root.title("Attendance Marker")
        self.root.configure(bg="white")

        # ================= TITLE =================
        title = Label(
            self.root,
            text="ATTENDANCE MARKER",
            font=("times new roman", 30, "bold"),
            bg="navy",
            fg="white"
        )
        title.pack(fill=X)

        # ================= FRAME =================
        main_frame = Frame(self.root, bd=2, relief=RIDGE, bg="white")
        main_frame.place(x=20, y=80, width=1160, height=560)

        # ================= TABLE FRAME =================
        table_frame = Frame(main_frame, bd=2, relief=RIDGE)
        table_frame.place(x=10, y=10, width=1135, height=450)

        scroll_x = ttk.Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(table_frame, orient=VERTICAL)

        self.attendance_table = ttk.Treeview(
            table_frame,
            columns=("id", "name", "date", "time"),
            xscrollcommand=scroll_x.set,
            yscrollcommand=scroll_y.set,
            show="headings"
        )

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_x.config(command=self.attendance_table.xview)
        scroll_y.config(command=self.attendance_table.yview)

        self.attendance_table.heading("id", text="Student ID")
        self.attendance_table.heading("name", text="Student Name")
        self.attendance_table.heading("date", text="Date")
        self.attendance_table.heading("time", text="Time")

        self.attendance_table.column("id", width=150)
        self.attendance_table.column("name", width=300)
        self.attendance_table.column("date", width=200)
        self.attendance_table.column("time", width=200)

        self.attendance_table.pack(fill=BOTH, expand=1)

        # ================= BUTTON FRAME =================
        btn_frame = Frame(main_frame, bd=2, relief=RIDGE, bg="white")
        btn_frame.place(x=10, y=470, width=1135, height=70)

        Button(
            btn_frame,
            text="REFRESH",
            command=self.load_attendance,
            width=20,
            font=("times new roman", 15, "bold"),
            bg="green",
            fg="white"
        ).grid(row=0, column=0, padx=20, pady=10)

        Button(
            btn_frame,
            text="CLEAR",
            command=self.clear_table,
            width=20,
            font=("times new roman", 15, "bold"),
            bg="orange",
            fg="white"
        ).grid(row=0, column=1, padx=20, pady=10)

        Button(
            btn_frame,
            text="EXIT",
            command=self.root.destroy,
            width=20,
            font=("times new roman", 15, "bold"),
            bg="red",
            fg="white"
        ).grid(row=0, column=2, padx=20, pady=10)

        self.load_attendance()

    # ================= LOAD CSV DATA =================
    def load_attendance(self):
        self.clear_table()

        if not os.path.exists("attendance.csv"):
            return

        with open("attendance.csv", "r") as f:
            reader = csv.reader(f)
            for row in reader:
                if len(row) == 4:
                    self.attendance_table.insert("", END, values=row)

    def clear_table(self):
        self.attendance_table.delete(*self.attendance_table.get_children())


if __name__ == "__main__":
    root = Tk()
    app = AttendanceMarker(root)
    root.mainloop()
