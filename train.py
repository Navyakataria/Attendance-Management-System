from tkinter import*
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox #to show a message of success or error
import mysql.connector # for this, first open cmd prompt and type pip install mysql-connector-python
import cv2
import os
import numpy as np

class Train:
    def __init__(self, root):#constructor called, root is the window name
        self.root=root
        self.root.geometry("1530x790+0+0")#setting the width and height of the window
        self.root.title("Face Recognition System")#title of the window
        

        title_lbl=Label(self.root, text="TRAIN DATASET", font=("times new roman", 35, "bold"), bg="white", fg="red")#we are putting a label on background img_left
        title_lbl.place(x=0, y=0, width=1300, height= 45)#x,y=0 because we are putting it at the starting of bg_img_left 

        img_top=Image.open(r"E:\IGDTUW\6th semester\4HCI BCS 310\Attendance Management System\Images\16.png")#path set
        img_top=img_top.resize((1530, 325))#size set of image (width, height) 
        self.photoimg_top=ImageTk.PhotoImage(img_top) #setting image

        f_lbl=Label(self.root, image=self.photoimg_top)
        f_lbl.place(x=0, y=55, width=1530, height=325)

        #button
        b1_1=Button(self.root, text="TRAIN DATA", command=self.train_classifier, cursor="hand2", font=("times new roman", 30, "bold"), bg="lightblue", fg="black")
        b1_1.place(x=0, y=380, width=1300, height=60)

        img_bottom=Image.open(r"E:\IGDTUW\6th semester\4HCI BCS 310\Attendance Management System\Images\16.png")#path set
        img_bottom=img_bottom.resize((1530, 325))#size set of image (width, height) 
        self.photoimg_bottom=ImageTk.PhotoImage(img_bottom) #setting image

        f_lbl=Label(self.root, image=self.photoimg_bottom)
        f_lbl.place(x=0, y=440, width=1530, height=325)
 
    def train_classifier(self):
            data_dir=("finaldata")
            path=[os.path.join(data_dir, file) for file in os.listdir(data_dir)]
            
            faces=[]
            ids=[]

            for image in path:
                img=Image.open(image).convert('L') #convert to gray scale image
                imageNp=np.array(img, 'uint8')
                id=int(os.path.split(image)[1].split('.')[1])
                
                faces.append(imageNp)
                ids.append(id)
                cv2.imshow("Training", imageNp)
                cv2.waitKey(1)==13
            
            ids=np.array(ids)

            #================ Train the classifier and save =========
            clf = cv2.face.LBPHFaceRecognizer_create()
            clf.train(faces, ids)
            clf.write("Classifier.xml")
            cv2.destroyAllWindows()
            messagebox.showinfo("Result", "Training datasets completed!")



if __name__ == "__main__":
    root=Tk()
    obj=Train(root)
    root.mainloop()