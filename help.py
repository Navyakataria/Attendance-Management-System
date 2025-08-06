from tkinter import*
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox #to show a message of success or error
import mysql.connector # for this, first open cmd prompt and type pip install mysql-connector-python
import cv2
import glob

#we have created a class named Face_Recognition_System
class Help:
    def __init__(self, root):#constructor called, root is the window name
        self.root=root
        self.root.geometry("1530x790+0+0")#setting the width and height of the window
        self.root.title("Face Recognition System")#title of the window
        
        title_lbl=Label(self.root, text="HELP", font=("times new roman", 35, "bold"), bg="white", fg="red")#we are putting a label on background img_left
        title_lbl.place(x=0, y=0, width=1300, height= 45)#x,y=0 because we are putting it at the starting of bg_img_left 

        img_top=Image.open(r"E:\IGDTUW\6th semester\4HCI BCS 310\Attendance Management System\Images\20.png")#path set
        img_top=img_top.resize((1280, 720))#size set of image (width, height) 
        self.photoimg_top=ImageTk.PhotoImage(img_top) #setting image

        f_lbl=Label(self.root, image=self.photoimg_top)
        f_lbl.place(x=0, y=55, width=1280, height=720)
 
        help_lbl=Label(f_lbl, text="Email: navyakataria30@gmail.com", font=("times new roman", 20, "bold"), bg="white", fg="blue")#we are putting a label on background img_left
        help_lbl.place(x=415, y=170)


if __name__ == "__main__":
    root=Tk()
    obj=Help(root)
    root.mainloop()