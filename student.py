from tkinter import*
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox #to show a message of success or error
import mysql.connector # for this, first open cmd prompt and type pip install mysql-connector-python
import cv2
import glob

#we have created a class named Face_Recognition_System
class Student:
    def __init__(self, root):#constructor called, root is the window name
        self.root=root
        self.root.geometry("1530x790+0+0")#setting the width and height of the window
        self.root.title("Face Recognition System")#title of the window
        
        #============Variables==============
        #this is done for storing the data
        self.var_dep=StringVar()
        self.var_course=StringVar()
        self.var_year=StringVar()
        self.var_sem=StringVar()
        self.var_id=StringVar()
        self.var_name=StringVar()
        self.var_div=StringVar()
        self.var_DOB=StringVar()
        self.var_email=StringVar()
        self.var_number=StringVar()
        self.var_address=StringVar()
        self.var_teacher=StringVar()
        self.var_photo=StringVar()

        #for image 1
        img_left=Image.open(r"E:\IGDTUW\6th semester\4HCI BCS 310\Attendance Management System\Images\4.webp")#path set
        img_left=img_left.resize((500, 130))#size set of image (width, height) 
        self.photoimg_left=ImageTk.PhotoImage(img_left) #setting image

        f_lbl=Label(self.root, image=self.photoimg_left)
        f_lbl.place(x=0, y=0, width=500, height=130)

        #for image 2
        img_left1=Image.open(r"E:\IGDTUW\6th semester\4HCI BCS 310\Attendance Management System\Images\7.jpg")#path set
        img_left1=img_left1.resize((500, 130))#size set of image (width, height) 
        self.photoimg_left1=ImageTk.PhotoImage(img_left1) #setting image

        f_lbl=Label(self.root, image=self.photoimg_left1)
        f_lbl.place(x=400, y=0, width=500, height=130)

        #for image 3
        img_left=Image.open(r"E:\IGDTUW\6th semester\4HCI BCS 310\Attendance Management System\Images\4.webp")#path set
        img_left=img_left.resize((500, 130))#size set of image (width, height) 
        self.photoimg_left=ImageTk.PhotoImage(img_left) #setting image

        f_lbl=Label(self.root, image=self.photoimg_left)
        f_lbl.place(x=900, y=0, width=500, height=130)

        #for background image 
        img_left3=Image.open(r"E:\IGDTUW\6th semester\4HCI BCS 310\Attendance Management System\Images\4.webp")#path set
        img_left3=img_left3.resize((1530, 710))#size set of image (width, height) 
        self.photoimg_left3=ImageTk.PhotoImage(img_left3) #setting image

        bg_img_left=Label(self.root, image=self.photoimg_left3)
        bg_img_left.place(x=0, y=130, width=1530, height=710)

        title_lbl=Label(bg_img_left, text="STUDENT MANAGEMENT SYSTEM", font=("times new roman", 35, "bold"), bg="white", fg="red")#we are putting a label on background img_left
        title_lbl.place(x=0, y=0, width=1300, height= 45)#x,y=0 because we are putting it at the starting of bg_img_left 

        #creating a frame
        main_frame=Frame(bg_img_left, bd=2)
        main_frame.place(x=10, y=50, width=1243, height=600)

        #left label frame
        Left_frame=LabelFrame(main_frame, bd=2, bg="white", relief=RIDGE, text="Student Details", font=("times new roman", 12, "bold"))
        Left_frame.place(x=10, y=10, width=600, height=523)

        #for image
        img_left=Image.open(r"E:\IGDTUW\6th semester\4HCI BCS 310\Attendance Management System\Images\8.jpg")#path set
        img_left=img_left.resize((582, 100))#size set of image (width, height) 
        self.photoimg_left=ImageTk.PhotoImage(img_left) #setting image

        f_lbl=Label(Left_frame, image=self.photoimg_left)
        f_lbl.place(x=5, y=0, width=582, height=100)

        #current course
        current_course_frame=LabelFrame(Left_frame, bd=2, bg="white", relief=RIDGE, text="Current Course Information", font=("times new roman", 12, "bold"))
        current_course_frame.place(x=5, y=110, width=582, height=130)
 
        #Department
        dep_label=Label(current_course_frame, text="Department", font=("times new roman", 12, "bold"), bg="white")
        dep_label.grid(row=0, column=0, padx=10) #grid is basically like a tabel
        #we have a stylish combobox in ttk
        dep_combo=ttk.Combobox(current_course_frame, textvariable=self.var_dep, font=("times new roman", 12, "bold"), width=20, state="read only")#textvariable is for storing the data
        dep_combo["values"]=("Select Department", "CSE", "CSE-AI", "IT", "ECE", "ECE-AI", "Mechanical")#we already need values in the combobox
        dep_combo.current(0)#giving default position as select department
        dep_combo.grid(row=0, column=1, padx=2, pady=10)#we did padding here, which means spacing

        #Subject
        Subject_label=Label(current_course_frame, text="Course", font=("times new roman", 12, "bold"), bg="white")
        Subject_label.grid(row=0, column=2, padx=10) #grid is basically like a tabel
        #we have a stylish combobox in ttk
        Subject_combo=ttk.Combobox(current_course_frame, textvariable=self.var_course, font=("times new roman", 12, "bold"), width=20, state="read only")
        Subject_combo["values"]=("Select Subject", "DBMS", "HCI", "OOPS", "Operating System", "Maths")
        Subject_combo.current(0)
        Subject_combo.grid(row=0, column=3, padx=2, pady=10)#we did padding here, which means spacing

        #Year
        Year_label=Label(current_course_frame, text="Year", font=("times new roman", 12, "bold"), bg="white")
        Year_label.grid(row=1, column=0, padx=10) #grid is basically like a tabel
        #we have a stylish combobox in ttk
        Year_combo=ttk.Combobox(current_course_frame, textvariable=self.var_year, font=("times new roman", 12, "bold"), width=20, state="read only")
        Year_combo["values"]=("Select Year", "1st", "2nd", "3rd", "4th")#we already need values in the combobox
        Year_combo.current(0)#giving default position as select department
        Year_combo.grid(row=1, column=1, padx=2, pady=10)#we did padding here, which means spacing

        #Semester
        Semester_label=Label(current_course_frame, text="Semester", font=("times new roman", 12, "bold"), bg="white")
        Semester_label.grid(row=1, column=2, padx=10) #grid is basically like a table
        #we have a stylish combobox in ttk
        Semester_combo=ttk.Combobox(current_course_frame,textvariable=self.var_sem, font=("times new roman", 12, "bold"), width=20, state="read only")
        Semester_combo["values"]=("Select Semester", "1st", "2nd", "3rd", "4th", "5th", "6th", "7th", "8th")
        Semester_combo.current(0)
        Semester_combo.grid(row=1, column=3, padx=2, pady=10)#we did padding here, which means spacing

        #Class Student Information
        class_student_frame=LabelFrame(Left_frame, bd=2, bg="white", relief=RIDGE, text="Class Student Information", font=("times new roman", 12, "bold"))
        class_student_frame.place(x=5, y=250, width=582, height=250)
  
        #StudentID
        studentID_label=Label(class_student_frame, text="StudentID", font=("times new roman", 12, "bold"), bg="white")
        studentID_label.grid(row=0, column=0, sticky=W) 

        studentID_entry=ttk.Entry(class_student_frame, width=17,textvariable=self.var_id, font=("times new roman", 13, "bold"))
        studentID_entry.grid(row=0, column=1, pady=5, sticky=W)
        
        #StudentName
        studentName_label=Label(class_student_frame, text="Student Name", font=("times new roman", 12, "bold"), bg="white")
        studentName_label.grid(row=0, column=2, sticky=W) 

        studentName_entry=ttk.Entry(class_student_frame, textvariable=self.var_name, width=17, font=("times new roman", 13, "bold"))
        studentName_entry.grid(row=0, column=3, pady=5, sticky=W)

        #Class Division
        classDivision_label=Label(class_student_frame, text="Division", font=("times new roman", 12, "bold"), bg="white")
        classDivision_label.grid(row=1, column=0, sticky=W) 

        classDivision_entry=ttk.Entry(class_student_frame, textvariable=self.var_div, width=17, font=("times new roman", 13, "bold"))
        classDivision_entry.grid(row=1, column=1, pady=5, sticky=W)

        #DOB
        DOB_label=Label(class_student_frame, text="DOB", font=("times new roman", 12, "bold"), bg="white")
        DOB_label.grid(row=1, column=2, sticky=W) 

        DOB_entry=ttk.Entry(class_student_frame, textvariable=self.var_DOB, width=17, font=("times new roman", 13, "bold"))
        DOB_entry.grid(row=1, column=3, pady=5, sticky=W)

        #Email
        email_label=Label(class_student_frame, text="Email", font=("times new roman", 12, "bold"), bg="white")
        email_label.grid(row=2, column=0, sticky=W) 

        email_entry=ttk.Entry(class_student_frame, textvariable=self.var_email, width=17, font=("times new roman", 13, "bold"))
        email_entry.grid(row=2, column=1, pady=5, sticky=W)
        
        #Number
        number_label=Label(class_student_frame, text="Number", font=("times new roman", 12, "bold"), bg="white")
        number_label.grid(row=2, column=2, sticky=W) 

        number_entry=ttk.Entry(class_student_frame, textvariable=self.var_number, width=17, font=("times new roman", 13, "bold"))
        number_entry.grid(row=2, column=3, pady=5, sticky=W)

        #Address
        Address_label=Label(class_student_frame, text="Address", font=("times new roman", 12, "bold"), bg="white")
        Address_label.grid(row=3, column=0, sticky=W) 

        Address_entry=ttk.Entry(class_student_frame, textvariable=self.var_address, width=17, font=("times new roman", 13, "bold"))
        Address_entry.grid(row=3, column=1, pady=5, sticky=W)
        
        #Teacher
        teacher_label=Label(class_student_frame, text="Teacher", font=("times new roman", 12, "bold"), bg="white")
        teacher_label.grid(row=3, column=2, sticky=W) 

        teacher_entry=ttk.Entry(class_student_frame, textvariable=self.var_teacher, width=17, font=("times new roman", 13, "bold"))
        teacher_entry.grid(row=3, column=3, pady=5, sticky=W)

        #RADIO BUTTONS
        self.var_radio1=StringVar() #storing data
        radioButton1=ttk.Radiobutton(class_student_frame, variable=self.var_radio1, text="Take a Photo Sample", value="Yes")
        radioButton1.grid(row=5, column=0)
 
        radioButton2=ttk.Radiobutton(class_student_frame, variable=self.var_radio1, text="No Photo Sample", value="No")
        radioButton2.grid(row=5, column=1)

        #Button frame1
        button_frame1=Frame(class_student_frame, bd=2, bg="white", relief=RIDGE)
        button_frame1.place(x=0, y=164, width=575, height=30)

        #save button
        save_button=Button(button_frame1, text="Save", command=self.add_data, width=15, font=("times new roman", 12, "bold"), bg="blue", fg="white")
        save_button.grid(row=0, column=0)

        #Update button
        update_button=Button(button_frame1, text="Update", command=self.update_data, width=15, font=("times new roman", 12, "bold"), bg="blue", fg="white")
        update_button.grid(row=0, column=1)

        #delete button
        delete_button=Button(button_frame1, text="Delete", command=self.delete_data, width=15, font=("times new roman", 12, "bold"), bg="blue", fg="white")
        delete_button.grid(row=0, column=2)

        #reset button
        reset_button=Button(button_frame1, text="Reset", command=self.reset_data, width=15, font=("times new roman", 12, "bold"), bg="blue", fg="white")
        reset_button.grid(row=0, column=3)

        #Button frame2
        button_frame2=Frame(class_student_frame, bd=2, bg="white", relief=RIDGE)
        button_frame2.place(x=0, y=195, width=575, height=30)

        #Add photo sample button
        add_photo_button=Button(button_frame2, command=self.generate_dataset, text="Add photo sample", width=32, font=("times new roman", 12, "bold"), bg="blue", fg="white")
        add_photo_button.grid(row=0, column=0)

        #Update photo sample button
        update_photo_button=Button(button_frame2, text="Update photo sample", width=32, font=("times new roman", 12, "bold"), bg="blue", fg="white")
        update_photo_button.grid(row=0, column=1)

        #RIGHT LABEL FRAME
        Right_frame=LabelFrame(main_frame, bd=2, bg="white", relief=RIDGE, text="Student Details", font=("times new roman", 12, "bold"))
        Right_frame.place(x=620, y=10, width=600, height=523)

        #for image
        img_right=Image.open(r"E:\IGDTUW\6th semester\4HCI BCS 310\Attendance Management System\Images\9.jpg")#path set
        img_right=img_right.resize((582, 100))#size set of image (width, height) 
        self.photoimg_right=ImageTk.PhotoImage(img_right) #setting image

        f_lbl=Label(Right_frame, image=self.photoimg_right)
        f_lbl.place(x=5, y=0, width=582, height=100)
 
        # =======SEARCH SYSTEM=======

        search_frame=LabelFrame(Right_frame, bd=2, bg="white", relief=RIDGE, text="Search System", font=("times new roman", 12, "bold"))
        search_frame.place(x=5, y=105, width=582, height=70)
  
        search_label=Label(search_frame, text="Search By", font=("times new roman", 12, "bold"), bg="blue", fg="white")
        search_label.grid(row=0, column=0, sticky=W) 

        search_combo=ttk.Combobox(search_frame, font=("times new roman", 12, "bold"), width=10, state="read only")
        search_combo["values"]=("Select", "Roll_No", "Phone_No")
        search_combo.current(0)
        search_combo.grid(row=0, column=1, padx=2, pady=10)

        search_entry=ttk.Entry(search_frame, width=17, font=("times new roman", 13, "bold"))
        search_entry.grid(row=0, column=2, pady=5, sticky=W)

        search_button=Button(search_frame, text="Search", width=10, font=("times new roman", 12, "bold"), bg="blue", fg="white")
        search_button.grid(row=0, column=3, padx=5)

        showAll_button=Button(search_frame, text="Show All", width=10, font=("times new roman", 12, "bold"), bg="blue", fg="white")
        showAll_button.grid(row=0, column=4, padx=5)

        #Table frame
        table_frame=Frame(Right_frame, bd=2, bg="white", relief=RIDGE)
        table_frame.place(x=5, y=180, width=582, height=300)

        #scroll bar
        scroll_x=ttk.Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(table_frame, orient=VERTICAL)

        self.student_table=ttk.Treeview(table_frame, column=("dep", "course", "year", "sem", "id", "name", "div", "DOB", "email", "number", "address", "teacher", "photo"), xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)
 
        scroll_x.pack(side=BOTTOM, fill=X) #in scroll we include X axis and slide in the bottom
        scroll_y.pack(side=RIGHT, fill=Y) # here we include y axis and slide at the right
        scroll_x.config(command=self.student_table.xview)
        scroll_y.config(command=self.student_table.yview)

        self.student_table.heading("dep", text="Department") #the names we wrote in Treeview above, will be written exactly at first
        self.student_table.heading("course", text="Course")
        self.student_table.heading("year", text="Year")
        self.student_table.heading("sem", text="Semester")
        self.student_table.heading("id", text="ID")
        self.student_table.heading("name", text="Name")
        self.student_table.heading("div", text="Division")
        self.student_table.heading("DOB", text="DOB")
        self.student_table.heading("email", text="Email")
        self.student_table.heading("number", text="Number")
        self.student_table.heading("address", text="Address")
        self.student_table.heading("teacher", text="Teacher Name")
        self.student_table.heading("photo", text="PhotoSampleStatus")
        self.student_table["show"]="headings"
        
        #setting the width of each column
        self.student_table.column("dep", width=100)
        self.student_table.column("course", width=100)
        self.student_table.column("year", width=100)
        self.student_table.column("sem", width=100)
        self.student_table.column("id", width=100)
        self.student_table.column("name", width=100)
        self.student_table.column("div", width=100)
        self.student_table.column("DOB", width=100)
        self.student_table.column("email", width=200)
        self.student_table.column("number", width=100)
        self.student_table.column("address", width=200)
        self.student_table.column("teacher", width=100)
        self.student_table.column("photo", width=150)

        self.student_table.pack(fill=BOTH, expand=1)
        self.student_table.bind("<ButtonRelease>", self.get_cursor)
        self.fetch_data()

    # =====================Function declaration===========
    #adding data

    def add_data(self):
        if self.var_dep.get()=="Select Department" or self.var_name.get()=='' or self.var_id.get()=='': #means no entry
            messagebox.showerror("Error","All Fields are required", parent=self.root)
        else:
            try:
                #connecting mysql
                conn=mysql.connector.connect(host="localhost", username="root", password="Navya@04", database="face_recognizer")
                #creating cursor
                my_cursor=conn.cursor()
                #the number of columns we created, we have to write that many %s
                my_cursor.execute("insert into student values (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)", (
                                                                                                            self.var_dep.get(),
                                                                                                            self.var_course.get(),
                                                                                                            self.var_year.get(),
                                                                                                            self.var_sem.get(),
                                                                                                            self.var_id.get(),
                                                                                                            self.var_name.get(),
                                                                                                            self.var_div.get(),
                                                                                                            self.var_DOB.get(),
                                                                                                            self.var_email.get(),
                                                                                                            self.var_number.get(),
                                                                                                            self.var_address.get(),
                                                                                                            self.var_teacher.get(),
                                                                                                            self.var_radio1.get()
                    
                                                                                                        ))
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Success", "Student details have been added", parent=self.root)
            except Exception as es:
                messagebox.showerror("Error",f"Due To: {str(es)}", parent=self.root)
    
    #==================fetching data==============
    #now we have to show our data from mysql to the table in display
    def fetch_data(self):
        conn=mysql.connector.connect(host="localhost", username="root", password="Navya@04", database="face_recognizer")        
        my_cursor=conn.cursor()
        my_cursor.execute("Select * from student")
        #we are storing the fetched data in this variable
        data = my_cursor.fetchall()

        if len(data)!=0:
            self.student_table.delete(*self.student_table.get_children())
            for i in data:
                self.student_table.insert("", END, values=i)
            conn.commit()
        conn.close()
    
    #=================get cursor==========
    #This function is defined so that when we click on the table (right frame), the data will be displayed in the left frame
    def get_cursor(self, event=""): #event or we can write any variable name
        cursor_focus=self.student_table.focus()
        content=self.student_table.item(cursor_focus)
        data=content["values"]
        #we had 13 columns, indexing started from 0-12 
        self.var_dep.set(data[0])
        self.var_course.set(data[1])
        self.var_year.set(data[2])
        self.var_sem.set(data[3])
        self.var_id.set(data[4])
        self.var_name.set(data[5])
        self.var_div.set(data[6])
        self.var_DOB.set(data[7])
        self.var_email.set(data[8])
        self.var_number.set(data[9])
        self.var_address.set(data[10])
        self.var_teacher.set(data[11])
        self.var_radio1.set(data[12])

    #===========Update function===========
    def update_data(self):
        if self.var_dep.get()=="Select Department" or self.var_name.get()=='' or self.var_id.get()=='': #means no entry
            messagebox.showerror("Error","All Fields are required", parent=self.root)
        else:
            try:
                Update=messagebox.askyesno("Update", "Do you want to update", parent=self.root)
                if Update:
                    conn=mysql.connector.connect(host="localhost", username="root", password="Navya@04", database="face_recognizer")        
                    my_cursor=conn.cursor()
                    my_cursor.execute("Update student set Dept=%s, Course=%s, Year=%s, Semester=%s, Name=%s, Division=%s, DOB=%s, Email=%s, Phone=%s, Address=%s, Teacher=%s, PhotoSample=%s where Student_id=%s", (

                                                                                                                                                                        self.var_dep.get(),
                                                                                                                                                                        self.var_course.get(),
                                                                                                                                                                        self.var_year.get(),
                                                                                                                                                                        self.var_sem.get(),
                                                                                                                                                                        self.var_name.get(),
                                                                                                                                                                        self.var_div.get(),
                                                                                                                                                                        self.var_DOB.get(),
                                                                                                                                                                        self.var_email.get(),
                                                                                                                                                                        self.var_number.get(),
                                                                                                                                                                        self.var_address.get(),
                                                                                                                                                                        self.var_teacher.get(),
                                                                                                                                                                        self.var_radio1.get(),
                                                                                                                                                                        self.var_id.get() #id ko last mai likhna h                                                                                                           
                                                                                                                                                                     ))
                else:
                    if not Update:
                        return
                messagebox.showinfo("Success", "Student details successfully updated", parent=self.root)
                conn.commit()
                self.fetch_data()
                conn.close()
            except Exception as es:
                messagebox.showerror("Error",f"Due to:{str(es)}", parent=self.root)
    
    #============delete function===========
    def delete_data(self):
        if self.var_id.get()=="":
            messagebox.showerror("Error", "Student id must be required", parent=self.root)
        
        else:
            try:
                delete=messagebox.askyesno("Student Delete Page", "Do you want to delete this student", parent=self.root)
                if delete:
                    conn=mysql.connector.connect(host="localhost", username="root", password="Navya@04", database="face_recognizer")        
                    my_cursor=conn.cursor()
                    sql="delete from student where Student_id=%s"
                    val=(self.var_id.get(), )
                    my_cursor.execute(sql, val)
                else:
                    if not delete:
                        return
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Delete", "Successfully deleted student details", parent=self.root)
            except Exception as es:
                messagebox.showerror("Error",f"Due to:{str(es)}", parent=self.root)

    #===========Reset============
    def reset_data(self):
        self.var_dep.set("Select Department")
        self.var_course.set("Select Course")
        self.var_year.set("Select Year")
        self.var_sem.set("Select Semester")
        self.var_id.set("")
        self.var_name.set("")
        self.var_div.set("")
        self.var_DOB.set("")
        self.var_email.set("")
        self.var_number.set("")
        self.var_address.set("")
        self.var_teacher.set("")
        self.var_radio1.set("")

    def generate_dataset(self):
        if self.var_dep.get() == "Select Department" or self.var_name.get() == '' or self.var_id.get() == '':
            messagebox.showerror("Error", "All Fields are required", parent=self.root)
            return
        
        try:
            conn = mysql.connector.connect(host="localhost", username="root", password="Navya@04", database="face_recognizer")        
            my_cursor = conn.cursor()

            # Fetch current data
            my_cursor.execute("SELECT * FROM student")
            myresult = my_cursor.fetchall()
            id = str(self.var_id.get())  # Generate unique ID

            # Update student details
            my_cursor.execute("""
                UPDATE student SET 
                Dept=%s, Course=%s, Year=%s, Semester=%s, Name=%s, 
                Division=%s, DOB=%s, Email=%s, Phone=%s, Address=%s, 
                Teacher=%s, PhotoSample=%s WHERE Student_id=%s
            """, (
                self.var_dep.get(),
                self.var_course.get(),
                self.var_year.get(),
                self.var_sem.get(),
                self.var_name.get(),
                self.var_div.get(),
                self.var_DOB.get(),
                self.var_email.get(),
                self.var_number.get(),
                self.var_address.get(),
                self.var_teacher.get(),
                self.var_radio1.get(),
                self.var_id.get()  # Correct ID reference
            ))

            conn.commit()
            self.fetch_data()
            self.reset_data()
            conn.close()

            # Load Haarcascade classifier
            face_classifier = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")

            def face_cropped(img):
                if img is None:
                    messagebox.showerror("Error", "Image not loaded correctly!")
                    return None
                gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
                faces = face_classifier.detectMultiScale(gray, 1.3, 5)

                for (x, y, w, h) in faces:
                    face_cropped = img[y:y+h, x:x+w]  # Fixed slicing
                    return face_cropped
                return None  # If no face is detected

            # Open Camera
            cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
            if not cap.isOpened():
                messagebox.showerror("Error", "Camera not detected!", parent=self.root)
                return
            
            img_id = 0
            while True:
                ret, my_frame = cap.read()
                if not ret:
                    messagebox.showerror("Error", "Failed to capture image from camera!", parent=self.root)
                    break

                cropped_face = face_cropped(my_frame)
                if cropped_face is not None:
                    img_id += 1
                    face = cv2.resize(cropped_face, (450, 450))
                    face = cv2.cvtColor(face, cv2.COLOR_BGR2GRAY)
                    file_name_path = f"finaldata/user.{id}.{img_id}.jpg"
                    cv2.imwrite(file_name_path, face)
                    cv2.putText(face, str(img_id), (50, 50), cv2.FONT_HERSHEY_COMPLEX, 2, (0, 255, 0), 2)
                    cv2.imshow("Cropped Face", face)

                if cv2.waitKey(1) == 13 or img_id == 100:  # Stop after 100 images
                    break

            cap.release()
            cv2.destroyAllWindows()
            messagebox.showinfo("Result", "Generating datasets completed!!!")

        except Exception as es:
            messagebox.showerror("Error", f"Due to: {str(es)}", parent=self.root)


if __name__ == "__main__":
    root=Tk()
    obj=Student(root)
    root.mainloop()