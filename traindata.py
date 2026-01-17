import cv2
import numpy as np
from PIL import Image, ImageTk
import os
from tkinter import Toplevel, Label, Frame


class TrainModel:
    def __init__(self, parent, data_dir="dataset"):
        self.data_dir = data_dir

        self.win = Toplevel(parent)
        self.win.title("Face Recognition Model Training")
        self.win.state("zoomed")
        self.win.configure(bg="#f4f6f9")

        # ---------------- Header ----------------
        header = Frame(self.win, bg="#1f2d3d", height=260)
        header.pack(fill="x")
        header.pack_propagate(False)  # 🔥 IMPORTANT

        left_img = Image.open("i1.jpg").resize((400, 320))
        right_img = Image.open("i2.jpg").resize((400, 320))

        self.left_photo = ImageTk.PhotoImage(left_img)
        self.right_photo = ImageTk.PhotoImage(right_img)

        Label(header, image=self.left_photo, bg="#1f2d3d").pack(
            side="left", padx=0, pady=0
        )

        Label(
            header,
            text="Face Recognition Model Training",
            font=("Segoe UI", 28, "bold"),
            fg="white",
            bg="#1f2d3d"
        ).pack(side="left", padx=40)

        Label(header, image=self.right_photo, bg="#1f2d3d").pack(
            side="left", padx=40, pady=20
        )

        # ---------------- Status Card ----------------
        card = Frame(self.win, bg="white")
        card.pack(pady=100)
        card.configure(padx=0, pady=70)

        Label(
            card,
            text="Training Status",
            font=("Segoe UI", 20, "bold"),
            bg="white"
        ).pack(pady=(0, 25))

        self.status_label = Label(
            card,
            text="Training model...",
            font=("Segoe UI", 15),
            fg="#555",
            bg="white"
        )
        self.status_label.pack()

        self.win.after(800, self.train_classifier)

    def train_classifier(self):
        recognizer = cv2.face.LBPHFaceRecognizer_create()

        faces, ids = [], []

        for file in os.listdir(self.data_dir):
            if file.lower().endswith(".jpg"):
                try:
                    img = Image.open(os.path.join(self.data_dir, file)).convert("L")
                    image_np = np.array(img, "uint8")
                    student_id = int(file.split(".")[1])
                    faces.append(image_np)
                    ids.append(student_id)
                except:
                    continue

        if not faces:
            self.status_label.config(text="No training images found")
            return

        recognizer.train(faces, np.array(ids))
        recognizer.save("classifier.xml")

        self.status_label.config(text="Training completed successfully")
