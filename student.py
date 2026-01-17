from tkinter import *
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import mysql.connector
import cv2
import os
import threading


class Student:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Student Management System")

        # ================= VARIABLES =================
        self.var_dep = StringVar()
        self.var_course = StringVar()
        self.var_year = StringVar()
        self.var_sem = StringVar()
        self.var_id = StringVar()
        self.var_name = StringVar()
        self.var_sec = StringVar()
        self.var_roll = StringVar()
        self.var_gender = StringVar()
        self.var_dob = StringVar()
        self.var_phone = StringVar()
        self.var_email = StringVar()
        self.var_address = StringVar()
        self.var_photo = StringVar()

        self.search_by = StringVar()
        self.search_txt = StringVar()

        self.create_db_table()

        # ================= MAIN FRAME =================
        main_frame = Frame(self.root, bd=2, relief=RIDGE)
        main_frame.place(x=0, y=0, width=1530, height=790)

        # ================= LEFT FRAME =================
        left_frame = LabelFrame(main_frame, text="Student Details",
                                font=("times new roman", 12, "bold"),
                                bd=2, relief=RIDGE, bg="white")
        left_frame.place(x=0, y=0, width=765, height=790)

        img = Image.open(
            r"C:\Users\ASUS\OneDrive\Attachments\Desktop\FaceRecognitionAttendence\img9.jpeg"
        )
        img = img.resize((750, 250), Image.Resampling.LANCZOS)
        self.photoimg = ImageTk.PhotoImage(img)
        Label(left_frame, image=self.photoimg, bg="white").place(x=5, y=5, width=750, height=250)

        # ================= COURSE FRAME =================
        course_frame = LabelFrame(left_frame, text="Current Course Information",
                                  font=("times new roman", 10, "bold"),
                                  bd=2, relief=RIDGE, bg="white")
        course_frame.place(x=5, y=260, width=750, height=100)

        labels = ["Department", "Course", "Year", "Semester"]
        variables = [self.var_dep, self.var_course, self.var_year, self.var_sem]
        values = [
            ("Select", "CSE", "IT", "Civil", "Mechanical"),
            ("Select", "FE", "SE", "TE", "BE"),
            ("Select", "2022-23", "2023-24", "2024-25"),
            ("Select", "Sem-1", "Sem-2", "Sem-3", "Sem-4")
        ]

        for i in range(4):
            Label(course_frame, text=labels[i], bg="white",
                  font=("times new roman", 10, "bold")).grid(row=i//2, column=i%2*2, padx=10, pady=5)
            combo = ttk.Combobox(course_frame, textvariable=variables[i],
                                 values=values[i], state="readonly", width=20)
            combo.current(0)
            combo.grid(row=i//2, column=i%2*2+1, padx=10, pady=5)

        # ================= STUDENT INFO =================
        info_frame = LabelFrame(left_frame, text="Student Information",
                                font=("times new roman", 10, "bold"),
                                bd=2, relief=RIDGE, bg="white")
        info_frame.place(x=5, y=360, width=750, height=400)

        fields = [
            ("Student ID", self.var_id),
            ("Name", self.var_name),
            ("Section", self.var_sec),
            ("Roll No", self.var_roll),
            ("Gender", self.var_gender),
            ("DOB", self.var_dob),
            ("Phone", self.var_phone),
            ("Email", self.var_email),
            ("Address", self.var_address)
        ]

        for i, (text, var) in enumerate(fields):
            Label(info_frame, text=text, bg="white",
                  font=("times new roman", 10, "bold")).grid(row=i, column=0, padx=10, pady=5, sticky=W)
            ttk.Entry(info_frame, textvariable=var, width=30).grid(row=i, column=1, padx=10, pady=5)

        ttk.Radiobutton(info_frame, text="Take Photo Sample",
                        variable=self.var_photo, value="Yes").grid(row=10, column=0)
        ttk.Radiobutton(info_frame, text="No Photo Sample",
                        variable=self.var_photo, value="No").grid(row=10, column=1)

        # ================= BUTTONS =================
        btn_frame = Frame(left_frame, bd=2, relief=RIDGE, bg="white")
        btn_frame.place(x=5, y=690, width=750, height=30)

        Button(btn_frame, text="Save", command=self.add_data,
               width=25, bg="navy", fg="white").grid(row=0, column=0)
        Button(btn_frame, text="Update", command=self.update_data,
               width=25, bg="navy", fg="white").grid(row=0, column=1)
        Button(btn_frame, text="Delete", command=self.delete_data,
               width=25, bg="navy", fg="white").grid(row=0, column=2)
        Button(btn_frame, text="Reset", command=self.reset,
               width=25, bg="navy", fg="white").grid(row=0, column=3)

        btn_frame1 = Frame(left_frame, bd=2, relief=RIDGE, bg="white")
        btn_frame1.place(x=5, y=720, width=750, height=30)

        Button(
            btn_frame1,
            text="Take sample photo",
            command=lambda: threading.Thread(target=self.take_photo_sample, daemon=True).start(),
            width=50, bg="navy", fg="white"
        ).grid(row=0, column=0)

        Button(
            btn_frame1,
            text="Update sample photo",
            command=lambda: threading.Thread(target=self.update_photo_sample, daemon=True).start(),
            width=50, bg="navy", fg="white"
        ).grid(row=0, column=1)

        # ================= RIGHT FRAME =================
        right_frame = LabelFrame(main_frame, text="Student Records",
                                 font=("times new roman", 12, "bold"),
                                 bd=2, relief=RIDGE, bg="white")
        right_frame.place(x=770, y=0, width=750, height=790)

        search_frame = LabelFrame(right_frame, text="Search System",
                                  font=("times new roman", 12, "bold"),
                                  bd=2, relief=RIDGE, bg="white")
        search_frame.place(x=5, y=5, width=735, height=80)

        Label(search_frame, text="Search By:", fg="red",
              font=("times new roman", 11, "bold"), bg="white").grid(row=0, column=0, padx=10)

        ttk.Combobox(search_frame, textvariable=self.search_by,
                     values=("Select", "student_id", "name", "roll"),
                     state="readonly", width=15).grid(row=0, column=1)

        ttk.Entry(search_frame, textvariable=self.search_txt, width=20).grid(row=0, column=2, padx=10)

        Button(search_frame, text="Search", command=self.search_data,
               width=12, bg="blue", fg="white").grid(row=0, column=3, padx=10)
        Button(search_frame, text="Show All", command=self.fetch_data,
               width=12, bg="blue", fg="white").grid(row=0, column=4)

        table_frame = Frame(right_frame, bd=2, relief=RIDGE)
        table_frame.place(x=5, y=90, width=735, height=690)

        scroll_x = ttk.Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(table_frame, orient=VERTICAL)

        self.student_table = ttk.Treeview(
            table_frame,
            columns=("dep","course","year","sem","student_id","name","sec","roll",
                     "gender","dob","phone","email","address","photo"),
            xscrollcommand=scroll_x.set,
            yscrollcommand=scroll_y.set,
            show="headings"
        )

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_x.config(command=self.student_table.xview)
        scroll_y.config(command=self.student_table.yview)

        headers = ["Department","Course","Year","Semester","StudentId","Name",
                   "Division","Roll","Gender","DOB","Phone","Email","Address","Photo"]

        for col, txt in zip(self.student_table["columns"], headers):
            self.student_table.heading(col, text=txt)
            self.student_table.column(col, width=120)

        self.student_table.pack(fill=BOTH, expand=1)
        self.student_table.bind("<ButtonRelease>", self.get_cursor)

        self.fetch_data()

    # ================= DATABASE =================
    def connect_db(self):
        return mysql.connector.connect(
            host="localhost",
            user="student_user",
            password="StudentPass123!",
            database="face_recognition"
        )

    def create_db_table(self):
        conn = mysql.connector.connect(
            host="localhost",
            user="student_user",
            password="StudentPass123!"
        )
        cur = conn.cursor()
        cur.execute("CREATE DATABASE IF NOT EXISTS face_recognition")
        conn.database = "face_recognition"
        cur.execute("""
            CREATE TABLE IF NOT EXISTS student (
                dep VARCHAR(50),
                course VARCHAR(50),
                year VARCHAR(20),
                sem VARCHAR(20),
                student_id VARCHAR(20) PRIMARY KEY,
                name VARCHAR(100),
                sec VARCHAR(10),
                roll VARCHAR(20),
                gender VARCHAR(10),
                dob VARCHAR(20),
                phone VARCHAR(15),
                email VARCHAR(50),
                address VARCHAR(255),
                photo VARCHAR(10)
            )
        """)
        conn.commit()
        conn.close()

    # ================= CRUD =================
    def add_data(self):
        conn = self.connect_db()
        cur = conn.cursor()
        cur.execute("INSERT INTO student VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",
                    (self.var_dep.get(), self.var_course.get(), self.var_year.get(), self.var_sem.get(),
                     self.var_id.get(), self.var_name.get(), self.var_sec.get(), self.var_roll.get(),
                     self.var_gender.get(), self.var_dob.get(), self.var_phone.get(),
                     self.var_email.get(), self.var_address.get(), self.var_photo.get()))
        conn.commit()
        conn.close()
        self.fetch_data()

    def fetch_data(self):
        conn = self.connect_db()
        cur = conn.cursor()
        cur.execute("SELECT * FROM student")
        rows = cur.fetchall()
        self.student_table.delete(*self.student_table.get_children())
        for row in rows:
            self.student_table.insert("", END, values=row)
        conn.close()

    def search_data(self):
        conn = self.connect_db()
        cur = conn.cursor()
        cur.execute(f"SELECT * FROM student WHERE {self.search_by.get()} LIKE %s",
                    ('%' + self.search_txt.get() + '%',))
        rows = cur.fetchall()
        self.student_table.delete(*self.student_table.get_children())
        for row in rows:
            self.student_table.insert("", END, values=row)
        conn.close()

    def update_data(self):
        conn = self.connect_db()
        cur = conn.cursor()
        cur.execute("""UPDATE student SET name=%s, phone=%s, email=%s, address=%s WHERE student_id=%s""",
                    (self.var_name.get(), self.var_phone.get(),
                     self.var_email.get(), self.var_address.get(),
                     self.var_id.get()))
        conn.commit()
        conn.close()
        self.fetch_data()

    def delete_data(self):
        conn = self.connect_db()
        cur = conn.cursor()
        cur.execute("DELETE FROM student WHERE student_id=%s", (self.var_id.get(),))
        conn.commit()
        conn.close()
        self.fetch_data()

    # ================= PHOTO LOGIC (FIXED) =================
    def take_photo_sample(self):
        if self.var_id.get() == "":
            messagebox.showerror("Error", "Student ID required")
            return

        os.makedirs("dataset", exist_ok=True)

        face_classifier = cv2.CascadeClassifier(
            cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
        )

        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            messagebox.showerror("Error", "Cannot access camera")
            return

        img_id = 0
        frame_count = 0

        while True:
            ret, frame = cap.read()
            if not ret:
                break

            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = face_classifier.detectMultiScale(gray, 1.3, 5)

            for (x, y, w, h) in faces:
                img_id += 1
                face = gray[y:y+h, x:x+w]
                face = cv2.resize(face, (450, 450))
                cv2.imwrite(f"dataset/user.{self.var_id.get()}.{img_id}.jpg", face)
                cv2.imshow("Face Capture", face)

            if len(faces) == 0:
                cv2.imshow("Face Capture", frame)

            frame_count += 1
            if cv2.waitKey(1) == 13 or img_id >= 50 or frame_count > 500:
                break

        cap.release()
        cv2.destroyAllWindows()

        conn = self.connect_db()
        cur = conn.cursor()
        cur.execute("UPDATE student SET photo='Yes' WHERE student_id=%s", (self.var_id.get(),))
        conn.commit()
        conn.close()

        messagebox.showinfo("Success", "Photo samples collected")

    def update_photo_sample(self):
        if self.var_id.get() == "":
            messagebox.showerror("Error", "Student ID required")
            return

        if os.path.exists("dataset"):
            for file in os.listdir("dataset"):
                if file.startswith(f"user.{self.var_id.get()}."):
                    os.remove(os.path.join("dataset", file))

        self.take_photo_sample()

    def reset(self):
        for var in [self.var_dep,self.var_course,self.var_year,self.var_sem,
                    self.var_id,self.var_name,self.var_sec,self.var_roll,
                    self.var_gender,self.var_dob,self.var_phone,
                    self.var_email,self.var_address,self.var_photo]:
            var.set("")

    def get_cursor(self, event=""):
        row = self.student_table.focus()
        data = self.student_table.item(row)["values"]
        if data:
            (self.var_dep.set(data[0]), self.var_course.set(data[1]), self.var_year.set(data[2]),
             self.var_sem.set(data[3]), self.var_id.set(data[4]), self.var_name.set(data[5]),
             self.var_sec.set(data[6]), self.var_roll.set(data[7]), self.var_gender.set(data[8]),
             self.var_dob.set(data[9]), self.var_phone.set(data[10]),
             self.var_email.set(data[11]), self.var_address.set(data[12]),
             self.var_photo.set(data[13]))


if __name__ == "__main__":
    root = Tk()
    app = Student(root)
    root.mainloop()
