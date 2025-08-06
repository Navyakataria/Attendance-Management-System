from tkinter import*
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox #to show a message of success or error
import mysql.connector # for this, first open cmd prompt and type pip install mysql-connector-python
import cv2
import os
import numpy as np
from time import strftime 
from datetime import datetime

class Face_recognition:
    def __init__(self, root):#constructor called, root is the window name
        self.root=root
        self.root.geometry("1530x790+0+0")#setting the width and height of the window
        self.root.title("Face Recognition System")#title of the window
        
        title_lbl=Label(self.root, text="FACE RECOGNITION", font=("times new roman", 35, "bold"), bg="white", fg="red")#we are putting a label on background img_left
        title_lbl.place(x=0, y=0, width=1300, height= 45)#x,y=0 because we are putting it at the starting of bg_img_left 

        img_left=Image.open(r"E:\IGDTUW\6th semester\4HCI BCS 310\Attendance Management System\Images\14.jpg")#path set
        img_left=img_left.resize((910, 700))#size set of image (width, height) 
        self.photoimg_left=ImageTk.PhotoImage(img_left) #setting image

        f_lbl=Label(self.root, image=self.photoimg_left)
        f_lbl.place(x=0, y=55, width=910, height=700)

        img_right=Image.open(r"E:\IGDTUW\6th semester\4HCI BCS 310\Attendance Management System\Images\4.webp")#path set
        img_right=img_right.resize((750, 700))#size set of image (width, height) 
        self.photoimg_right=ImageTk.PhotoImage(img_right) #setting image

        f_lbl=Label(self.root, image=self.photoimg_right)
        f_lbl.place(x=650, y=55, width=750, height=700)

        #button
        b1_1=Button(f_lbl, text="Face recognition", cursor="hand2", command=self.face_recog, font=("times new roman", 18, "bold"), bg="purple", fg="white")
        b1_1.place(x=200, y=350, width=200, height=40)

    #=============== attendance ================
    def mark_attendance(self, r, n, d):
        with open("attendance.csv", "r+", newline="\n") as f:
            myDataList = f.readlines()
            name_list=[]
            for line in myDataList:
                entry = line.split((","))
                name_list.append(entry[0])
            if((r not in name_list) and (n not in name_list) and (d not in name_list)):
                now = datetime.now()
                d1 = now.strftime("%d/%m/%Y")
                dtString=now.strftime("%H:%M:%S")
                f.writelines(f"\n{r},{n},{d},{dtString},{d1}, Present")






    #================= face recognition ============

    def face_recog(self):
        def draw_boundary(img, classifier, scaleFactor, minNeighbors, color, text, clf):
            gray_image=cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            features=classifier.detectMultiScale(gray_image, scaleFactor, minNeighbors)

            coord=[]
            for (x,y,w,h) in features:
                cv2.rectangle(img,(x,y),(x+w,y+h),(0,255,0),3)
                id, predict= clf.predict(gray_image[y:y+h, x:x+w])
                confidence=int((100*(1-predict/300)))

                conn=mysql.connector.connect(host="localhost", username="root", password="Navya@04", database="face_recognizer")
                my_cursor=conn.cursor()

                my_cursor.execute("SELECT Name, Student_id, Dept FROM student WHERE Student_id = %s", (id,))
                result = my_cursor.fetchone()
                if result:
                  n, r, d = map(str, result)
                else:
                  n = r = d = ''


                if confidence > 77:
                    cv2.putText(img, f"Student_id:{r}", (x,y-55), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255,255,255), 3)
                    cv2.putText(img, f"Name:{n}", (x,y-30), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255,255,255), 3)
                    cv2.putText(img, f"Dept:{d}", (x,y-5), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255,255,255), 3)
                    self.mark_attendance(r,n,d)
                else:
                    cv2.rectangle(img, (x,y),(x+w,y+h),(0,0,0),3)
                    cv2.putText(img, "Unknown Face", (x,y-55), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255,255,255), 3)
                
                coord=[x,y,w,h]

            return coord
        
        def recognize(img, clf, faceCascade):
            coord=draw_boundary(img, faceCascade, 1.1, 10, (255,25,255), "Face", clf)
            return img
        
        faceCascade=cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
        clf=cv2.face.LBPHFaceRecognizer_create()
        clf.read("Classifier.xml")

        video_cap=cv2.VideoCapture(0, cv2.CAP_DSHOW)

        while True:
            ret, img=video_cap.read()
            img=recognize(img, clf, faceCascade)
            cv2.imshow("Welcome To Face Recognition", img)

            key = cv2.waitKey(1)

            # Exit on ESC key
            if key == 27:  # ESC key
                break

            # If the user closes the window manually
            if cv2.getWindowProperty("Welcome To Face Recognition", cv2.WND_PROP_VISIBLE) < 1:
                break
            
        video_cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    root=Tk()
    obj=Face_recognition(root)
    root.mainloop()