from tkinter import *
from PIL import Image, ImageTk
import cv2
import numpy as np
import mysql.connector
from datetime import datetime

class FaceDetector:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition Attendance")

        # Left + Right images
        img_left = Image.open(r"C:\Users\ASUS\OneDrive\Attachments\Desktop\FaceRecognitionAttendence\i3.jpg")
        img_left = img_left.resize((765, 790))
        self.photo_left = ImageTk.PhotoImage(img_left)
        Label(self.root, image=self.photo_left).place(x=0, y=0, width=765, height=790)

        img_right = Image.open(r"C:\Users\ASUS\OneDrive\Attachments\Desktop\FaceRecognitionAttendence\i4.webp")
        img_right = img_right.resize((765, 790))
        self.photo_right = ImageTk.PhotoImage(img_right)
        Label(self.root, image=self.photo_right).place(x=765, y=0, width=765, height=790)

        Button(
            self.root,
            text="START ATTENDANCE",
            command=self.start_recognition,
            font=("times new roman", 25, "bold"),
            bg="navy",
            fg="white",
            cursor="hand2"
        ).place(x=1000, y=700, width=330, height=60)

        self.logged_ids = set()

    def connect_db(self):
        return mysql.connector.connect(
            host="localhost",
            user="student_user",
            password="StudentPass123!",
            database="face_recognition"
        )

    def get_student(self, student_id):
        conn = self.connect_db()
        cur = conn.cursor()
        cur.execute("SELECT name, sec, roll FROM student WHERE student_id=%s", (student_id,))
        row = cur.fetchone()
        conn.close()
        return row if row else ("Unknown", "", "")

    def log_attendance(self, id_, name):
        now = datetime.now()
        dt = now.strftime("%Y-%m-%d")
        tm = now.strftime("%H:%M:%S")

        with open("attendance.csv","a") as f:
            f.write(f"{id_},{name},{dt},{tm}\n")

    def start_recognition(self):
        recognizer = cv2.face.LBPHFaceRecognizer_create()
        recognizer.read("classifier.xml")

        face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
        )

        cap = cv2.VideoCapture(0)

        while True:
            ret, frame = cap.read()
            if not ret:
                break

            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = face_cascade.detectMultiScale(gray, 1.3, 5)

            for (x, y, w, h) in faces:
                id_, conf = recognizer.predict(gray[y:y+h, x:x+w])
                conf_perc = int(100*(1 - conf/300))

                if conf_perc > 70:
                    name, sec, roll = self.get_student(str(id_))
                    display_text = f"{name} ({conf_perc}%)"
                    color = (0,255,0)

                    if id_ not in self.logged_ids:
                        self.log_attendance(id_,name)
                        self.logged_ids.add(id_)

                else:
                    display_text = "Unknown"
                    color = (0,0,255)

                cv2.rectangle(frame, (x, y), (x+w, y+h), color, 2)
                cv2.putText(
                    frame, display_text, (x, y-10),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2
                )

            cv2.imshow("Recognition Window", frame)

            if cv2.waitKey(1) == 13:
                break

        cap.release()
        cv2.destroyAllWindows()
