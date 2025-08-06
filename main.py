from tkinter import*
from tkinter import ttk
from PIL import Image, ImageTk
#linking the pages
from student import Student
import os 
from train import Train
from face_recognition import Face_recognition
from attendance import Attendance
from developer import Developer
from help import Help

#we have created a class named Face_Recognition_System
class Face_Recognition_System:
    def __init__(self, root):#constructor called, root is the window name
        self.root=root
        self.root.geometry("1530x790+0+0")#setting the width and height of the window
        self.root.title("Face Recognition System")#title of the window

        #for image 1
        img=Image.open(r"E:\IGDTUW\6th semester\4HCI BCS 310\Attendance Management System\Images\3.jpg")#path set
        img=img.resize((500, 130))#size set of image (width, height) 
        self.photoimg=ImageTk.PhotoImage(img) #setting image

        f_lbl=Label(self.root, image=self.photoimg)
        f_lbl.place(x=0, y=0, width=500, height=130)

        #for image 2
        img1=Image.open(r"E:\IGDTUW\6th semester\4HCI BCS 310\Attendance Management System\Images\1.jpg")#path set
        img1=img1.resize((500, 130))#size set of image (width, height) 
        self.photoimg1=ImageTk.PhotoImage(img1) #setting image

        f_lbl=Label(self.root, image=self.photoimg1)
        f_lbl.place(x=400, y=0, width=500, height=130)

        #for image 3
        img2=Image.open(r"E:\IGDTUW\6th semester\4HCI BCS 310\Attendance Management System\Images\2.jpg")#path set
        img2=img2.resize((500, 130))#size set of image (width, height) 
        self.photoimg2=ImageTk.PhotoImage(img2) #setting image

        f_lbl=Label(self.root, image=self.photoimg2)
        f_lbl.place(x=900, y=0, width=500, height=130)

        #for background image 
        img3=Image.open(r"E:\IGDTUW\6th semester\4HCI BCS 310\Attendance Management System\Images\4.webp")#path set
        img3=img3.resize((1530, 710))#size set of image (width, height) 
        self.photoimg3=ImageTk.PhotoImage(img3) #setting image

        bg_img=Label(self.root, image=self.photoimg3)
        bg_img.place(x=0, y=130, width=1530, height=710)

        title_lbl=Label(bg_img, text="FACE RECOGNITION ATTENDANCE SYSTEM", font=("times new roman", 35, "bold"), bg="white", fg="red")#we are putting a label on background img
        title_lbl.place(x=0, y=0, width=1300, height= 45)#x,y=0 because we are putting it at the starting of bg_img 

        #Now we have to create image buttons
        #Student Details Button
        img4=Image.open(r"E:\IGDTUW\6th semester\4HCI BCS 310\Attendance Management System\Images\StudentDetails.jpg")#path set
        img4=img4.resize((200, 200))#size set of image (width, height) 
        self.photoimg4=ImageTk.PhotoImage(img4)

        b1=Button(bg_img, image=self.photoimg4, command=self.student_details, cursor="hand2")#command line here is to link the pages
        b1.place(x=100, y=80, width=200, height=200) 

        b1_1=Button(bg_img, text="Student Details", command=self.student_details, cursor="hand2", font=("times new roman", 15, "bold"), bg="darkblue", fg="white")
        b1_1.place(x=100, y=270, width=200, height=40)

        #Detect Face Button
        img5=Image.open(r"E:\IGDTUW\6th semester\4HCI BCS 310\Attendance Management System\Images\DetectFace.jpg")#path set
        img5=img5.resize((200, 200))#size set of image (width, height) 
        self.photoimg5=ImageTk.PhotoImage(img5)

        b1=Button(bg_img, image=self.photoimg5, cursor="hand2", command=self.face_data)
        b1.place(x=400, y=80, width=200, height=200) 

        b1_1=Button(bg_img, text="Face Detector", cursor="hand2", command=self.face_data, font=("times new roman", 15, "bold"), bg="darkblue", fg="white")
        b1_1.place(x=400, y=270, width=200, height=40)

        #Attendance Button
        img6=Image.open(r"E:\IGDTUW\6th semester\4HCI BCS 310\Attendance Management System\Images\Attendance.jpg")#path set
        img6=img6.resize((200, 200))#size set of image (width, height) 
        self.photoimg6=ImageTk.PhotoImage(img6)

        b1=Button(bg_img, image=self.photoimg6, cursor="hand2", command=self.attendance_data)
        b1.place(x=700, y=80, width=200, height=200) 

        b1_1=Button(bg_img, text="Attendance", cursor="hand2",command=self.attendance_data, font=("times new roman", 15, "bold"), bg="darkblue", fg="white")
        b1_1.place(x=700, y=270, width=200, height=40)

        #Help Button
        img7=Image.open(r"E:\IGDTUW\6th semester\4HCI BCS 310\Attendance Management System\Images\Help.jpg")#path set
        img7=img7.resize((200, 200))#size set of image (width, height) 
        self.photoimg7=ImageTk.PhotoImage(img7)

        b1=Button(bg_img, image=self.photoimg7, cursor="hand2", command=self.help_data)
        b1.place(x=1000, y=80, width=200, height=200) 

        b1_1=Button(bg_img, text="Help", cursor="hand2", command=self.help_data, font=("times new roman", 15, "bold"), bg="darkblue", fg="white")
        b1_1.place(x=1000, y=270, width=200, height=40)

        #Train Data Button
        img8=Image.open(r"E:\IGDTUW\6th semester\4HCI BCS 310\Attendance Management System\Images\TrainData.jpg")#path set
        img8=img8.resize((200, 200))#size set of image (width, height) 
        self.photoimg8=ImageTk.PhotoImage(img8)

        b1=Button(bg_img, image=self.photoimg8, cursor="hand2", command=self.train_data)
        b1.place(x=100, y=340, width=200, height=200) 

        b1_1=Button(bg_img, text="Train Data", cursor="hand2", command=self.train_data, font=("times new roman", 15, "bold"), bg="darkblue", fg="white")
        b1_1.place(x=100, y=530, width=200, height=40)

        #Photos Button
        img9=Image.open(r"E:\IGDTUW\6th semester\4HCI BCS 310\Attendance Management System\Images\Photos.jpg")#path set
        img9=img9.resize((200, 200))#size set of image (width, height) 
        self.photoimg9=ImageTk.PhotoImage(img9)

        b1=Button(bg_img, image=self.photoimg9, cursor="hand2", command=self.open_img)
        b1.place(x=400, y=340, width=200, height=200) 

        b1_1=Button(bg_img, text="Photos", cursor="hand2", command=self.open_img, font=("times new roman", 15, "bold"), bg="darkblue", fg="white")
        b1_1.place(x=400, y=530, width=200, height=40)

        #Developer Button
        img10=Image.open(r"E:\IGDTUW\6th semester\4HCI BCS 310\Attendance Management System\Images\Developer.jpg")#path set
        img10=img10.resize((200, 200))#size set of image (width, height) 
        self.photoimg10=ImageTk.PhotoImage(img10)

        b1=Button(bg_img, image=self.photoimg10, cursor="hand2", command=self.developer_data)
        b1.place(x=700, y=340, width=200, height=200) 

        b1_1=Button(bg_img, text="Developer", cursor="hand2", command=self.developer_data, font=("times new roman", 15, "bold"), bg="darkblue", fg="white")
        b1_1.place(x=700, y=530, width=200, height=40)

        #Exit Button
        img11=Image.open(r"E:\IGDTUW\6th semester\4HCI BCS 310\Attendance Management System\Images\Exit.jpg")#path set
        img11=img11.resize((200, 200))#size set of image (width, height) 
        self.photoimg11=ImageTk.PhotoImage(img11)

        b1=Button(bg_img, image=self.photoimg11, cursor="hand2")
        b1.place(x=1000, y=340, width=200, height=200) 

        b1_1=Button(bg_img, text="Exit", cursor="hand2", font=("times new roman", 15, "bold"), bg="darkblue", fg="white")
        b1_1.place(x=1000, y=530, width=200, height=40)
    
    def open_img(self):
        os.startfile("finaldata")
    #=============FUNCTION BUTTONS===========

    def student_details(self):
        self.new_window=Toplevel(self.root)
        self.app=Student(self.new_window)

    def train_data(self):
        self.new_window=Toplevel(self.root)
        self.app=Train(self.new_window)

    def face_data(self):
        self.new_window=Toplevel(self.root)
        self.app=Face_recognition(self.new_window)

    def attendance_data(self):
        self.new_window=Toplevel(self.root)
        self.app=Attendance(self.new_window)

    def developer_data(self):
        self.new_window=Toplevel(self.root)
        self.app=Developer(self.new_window)

    def help_data(self):
        self.new_window=Toplevel(self.root)
        self.app=Help(self.new_window)


if __name__ == "__main__":
    root=Tk()
    obj=Face_Recognition_System(root)
    root.mainloop()