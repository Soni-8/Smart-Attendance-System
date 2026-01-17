from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from student import Student
from traindata import TrainModel
from facerecognition import FaceDetector
from face import FaceRecognizer
from attendance import AttendanceMarker
class Face_Recognition_Sytem:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Smart Attendance System")

        # Top Images
        img = Image.open(r"C:\Users\ASUS\OneDrive\Attachments\Desktop\FaceRecognitionAttendence\img1.jpg")
        img = img.resize((510, 350), Image.Resampling.LANCZOS)
        self.photoimage = ImageTk.PhotoImage(img)
        f_lbl = Label(self.root, image=self.photoimage)
        f_lbl.place(x=0, y=0, width=510, height=350)

        img = Image.open(r"C:\Users\ASUS\OneDrive\Attachments\Desktop\FaceRecognitionAttendence\img2.webp")
        img = img.resize((510, 350), Image.Resampling.LANCZOS)
        self.photoimag2 = ImageTk.PhotoImage(img)
        s_lbl = Label(self.root, image=self.photoimag2)
        s_lbl.place(x=510, y=0, width=510, height=350)

        img = Image.open(r"C:\Users\ASUS\OneDrive\Attachments\Desktop\FaceRecognitionAttendence\img3.webp")
        img = img.resize((510, 350), Image.Resampling.LANCZOS)
        self.photoimag3 = ImageTk.PhotoImage(img)
        t_lbl = Label(self.root, image=self.photoimag3)
        t_lbl.place(x=1020, y=0, width=510, height=350)

        title_lbl = Label(
            self.root,
            text="SMART ATTENDANCE SYSTEM SOFTWARE",
            font=("times new roman", 35, "bold"),
            bg="white",
            fg="navyblue"
        )
        title_lbl.place(x=0, y=350, width=1530, height=100)

        # Button 1 - Student Details
        img = Image.open(r"C:\Users\ASUS\OneDrive\Attachments\Desktop\FaceRecognitionAttendence\img4.png")
        img = img.resize((305, 350), Image.Resampling.LANCZOS)
        self.photoimag4 = ImageTk.PhotoImage(img)
        t_lbl = Label(self.root, image=self.photoimag4)
        t_lbl.place(x=0, y=450, width=305, height=350)
        b1 = Button(image=self.photoimag4, command=self.student_details, cursor="hand2")
        b1.place(x=0, y=450, width=305, height=350)
        b1_1 = Button(
            text="STUDENT DETAILS",
            cursor="hand2",
            command=self.student_details,
            font=("times new roman", 20, "bold"),
            bg="BLACK",
            fg="WHITE"
        )
        b1_1.place(x=0, y=750, width=305, height=50)

        # Button 2 - Detect Face
        img = Image.open(r"C:\Users\ASUS\OneDrive\Attachments\Desktop\FaceRecognitionAttendence\img5.jpg")
        img = img.resize((305, 350), Image.Resampling.LANCZOS)
        self.photoimag5 = ImageTk.PhotoImage(img)
        t2_lbl = Label(self.root, image=self.photoimag5)
        t2_lbl.place(x=305, y=450, width=305, height=350)
        b2 = Button(image=self.photoimag5,command=self.capture, cursor="hand2")
        b2.place(x=305, y=450, width=305, height=350)
        b2_2 = Button(
            text="DETECT FACE",
            cursor="hand2",
            command=self.capture,
            font=("times new roman", 20, "bold"),
            bg="BLACK",
            fg="WHITE"
        )
        b2_2.place(x=305, y=750, width=305, height=50)

        # Button 3 - Attendance Marker
        img = Image.open(r"C:\Users\ASUS\OneDrive\Attachments\Desktop\FaceRecognitionAttendence\img6.png")
        img = img.resize((320, 350), Image.Resampling.LANCZOS)
        self.photoimag6 = ImageTk.PhotoImage(img)
        t3_lbl = Label(self.root, image=self.photoimag6)
        t3_lbl.place(x=605, y=450, width=320, height=350)
        b3 = Button(image=self.photoimag6,command=self.attendance, cursor="hand2")
        b3.place(x=605, y=450, width=320, height=350)
        b3_3 = Button(
            text="ATTENDANCE MARKER",
            cursor="hand2",
            command=self.attendance,
            font=("times new roman", 20, "bold"),
            bg="BLACK",
            fg="WHITE"
        )
        b3_3.place(x=605, y=750, width=320, height=50)

        # Button 4 - Train Model
        img = Image.open(r"C:\Users\ASUS\OneDrive\Attachments\Desktop\FaceRecognitionAttendence\img7.png")
        img = img.resize((305, 350), Image.Resampling.LANCZOS)
        self.photoimag7 = ImageTk.PhotoImage(img)
        t4_lbl = Label(self.root, image=self.photoimag7)
        t4_lbl.place(x=925, y=450, width=305, height=350)
        b4 = Button(image=self.photoimag7, command=self.train, cursor="hand2")
        b4.place(x=925, y=450, width=305, height=350)
        b4_4 = Button(
            text="TRAIN MODEL",
            cursor="hand2",
            command=self.train,
            font=("times new roman", 20, "bold"),
            bg="BLACK",
            fg="WHITE"
        )
        b4_4.place(x=925, y=750, width=305, height=50)

        # Button 5 - Exit
        img = Image.open(r"C:\Users\ASUS\OneDrive\Attachments\Desktop\FaceRecognitionAttendence\img8.jpg")
        img = img.resize((305, 350), Image.Resampling.LANCZOS)
        self.photoimag8 = ImageTk.PhotoImage(img)
        t5_lbl = Label(self.root, image=self.photoimag8)
        t5_lbl.place(x=1230, y=450, width=305, height=350)
        b5 = Button(image=self.photoimag8, cursor="hand2")
        b5.place(x=1230, y=450, width=305, height=350)
        b5_5 = Button(
            text="EXIT",
            cursor="hand2",
            font=("times new roman", 20, "bold"),
            bg="BLACK",
            fg="WHITE"
        )
        b5_5.place(x=1230, y=750, width=305, height=50)

    def student_details(self):
        self.new__window = Toplevel(self.root)
        self.app = Student(self.new__window)

    def train(self):
        self.new__window = Toplevel(self.root)
        self.app = TrainModel(self.new__window)
    
    def capture(self):
        self.new__window = Toplevel(self.root)
        self.app = FaceDetector(self.new__window)

    def attendance(self):
        self.new__window = Toplevel(self.root)
        self.app = AttendanceMarker(self.new__window)
    
    def recognize_face(self):
        self.new__window = Toplevel(self.root)
        self.app = FaceRecognizer(self.new__window)

    


if __name__ == "__main__":
    root = Tk()
    obj = Face_Recognition_Sytem(root)
    root.mainloop()
