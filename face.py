from tkinter import *
from PIL import Image, ImageTk
import cv2
import numpy as np
import mysql.connector
from datetime import datetime
import os

class FaceRecognizer:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition Attendance")

        # Left Image
        imgL = Image.open(r"C:\Users\ASUS\OneDrive\Attachments\Desktop\FaceRecognitionAttendence\i3.jpg")
        imgL = imgL.resize((765, 790))
        self.photoL = ImageTk.PhotoImage(imgL)
        Label(self.root, image=self.photoL).place(x=0, y=0)

        # Right Image
        imgR = Image.open(r"C:\Users\ASUS\OneDrive\Attachments\Desktop\FaceRecognitionAttendence\i4.webp")
        imgR = imgR.resize((765, 790))
        self.photoR = ImageTk.PhotoImage(imgR)
        Label(self.root, image=self.photoR).place(x=765, y=0)

        # START Button
        Button(
            self.root,
            text="START RECOGNITION",
            command=self.recognize_faces,
            font=("times new roman", 25, "bold"),
            bg="navy",
            fg="white",
            cursor="hand2"
        ).place(x=1000, y=700, width=330, height=60)

        self.marked_ids = set()

    def connect_db(self):
        return mysql.connector.connect(
            host="localhost",
            user="student_user",
            password="StudentPass123!",
            database="face_recognition"
        )

    def get_student_info(self, student_id):
        conn = self.connect_db()
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM student WHERE student_id = %s", (student_id,))
        result = cursor.fetchone()
        conn.close()
        return result[0] if result else "Unknown"

    def mark_attendance_csv(self, id_, name):
        if not os.path.exists("attendance.csv"):
            with open("attendance.csv","w") as f:
                f.write("id,name,date,time\n")
        with open("attendance.csv","r+") as f:
            lines = f.readlines()
            ids = [l.split(",")[0] for l in lines]
            if str(id_) not in ids:
                now = datetime.now()
                f.write(f"{id_},{name},{now.date()},{now.time().strftime('%H:%M:%S')}\n")

    def recognize_faces(self):
        if not os.path.exists("classifier.xml"):
            print("Model not trained yet!")
            return

        recognizer = cv2.face.LBPHFaceRecognizer_create()
        recognizer.read("classifier.xml")

        face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
        cap = cv2.VideoCapture(0)

        while True:
            ret, frame = cap.read()
            if not ret:
                break

            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = face_cascade.detectMultiScale(gray, 1.3, 5)

            for (x, y, w, h) in faces:
                id_, confidence = recognizer.predict(gray[y:y+h, x:x+w])
                conf_str = int(100 * (1 - confidence / 300))

                if conf_str > 75:  # high confidence
                    name = self.get_student_info(str(id_))
                    color = (0, 255, 0)
                    if id_ not in self.marked_ids:
                        self.mark_attendance_csv(id_, name)
                        self.marked_ids.add(id_)
                else:
                    name = "Unknown"
                    color = (0, 0, 255)

                cv2.rectangle(frame, (x,y), (x+w, y+h), color, 2)
                cv2.putText(frame, f"{name} {conf_str}%", (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)

            cv2.imshow("Face Recognition", frame)
            if cv2.waitKey(1) == 13:
                break

        cap.release()
        cv2.destroyAllWindows()
