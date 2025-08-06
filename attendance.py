from tkinter import*
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox #to show a message of success or error
import mysql.connector # for this, first open cmd prompt and type pip install mysql-connector-python
import cv2
import glob
import os
import csv
from tkinter import filedialog

mydata=[]
#we have created a class named Face_Recognition_System
class Attendance:
    def __init__(self, root):#constructor called, root is the window name
        self.root=root
        self.root.geometry("1530x790+0+0")#setting the width and height of the window
        self.root.title("Face Recognition System")#title of the window
        
        #===================variables==============
        self.var_atten_id=StringVar()
        self.var_atten_name=StringVar()
        self.var_atten_dep=StringVar()
        self.var_atten_time=StringVar()
        self.var_atten_date=StringVar()
        self.var_atten_attendance=StringVar()


        #for image 1
        img1=Image.open(r"E:\IGDTUW\6th semester\4HCI BCS 310\Attendance Management System\Images\1.jpg")#path set
        img1=img1.resize((700, 200))#size set of image (width, height) 
        self.photoimg1=ImageTk.PhotoImage(img1) #setting image

        f_lbl=Label(self.root, image=self.photoimg1)
        f_lbl.place(x=0, y=0, width=700, height=200)

        #for image 2
        img2=Image.open(r"E:\IGDTUW\6th semester\4HCI BCS 310\Attendance Management System\Images\2.jpg")#path set
        img2=img2.resize((700, 200))#size set of image (width, height) 
        self.photoimg2=ImageTk.PhotoImage(img2) #setting image

        f_lbl=Label(self.root, image=self.photoimg2)
        f_lbl.place(x=700, y=0, width=700, height=200)

        #for background image 
        img3=Image.open(r"E:\IGDTUW\6th semester\4HCI BCS 310\Attendance Management System\Images\4.webp")#path set
        img3=img3.resize((1530, 710))#size set of image (width, height) 
        self.photoimg3=ImageTk.PhotoImage(img3) #setting image

        bg_img_left=Label(self.root, image=self.photoimg3)
        bg_img_left.place(x=0, y=200, width=1530, height=710)

        title_lbl=Label(bg_img_left, text="ATTENDANCE", font=("times new roman", 35, "bold"), bg="white", fg="red")#we are putting a label on background img_left
        title_lbl.place(x=0, y=0, width=1300, height= 45)#x,y=0 because we are putting it at the starting of bg_img_left 

        #creating a frame
        main_frame=Frame(bg_img_left, bd=2)
        main_frame.place(x=10, y=50, width=1243, height=600)
        
        #left label frame
        Left_frame=LabelFrame(main_frame, bd=2, bg="white", relief=RIDGE, text="Student Attendance Details", font=("times new roman", 12, "bold"))
        Left_frame.place(x=10, y=10, width=600, height=523)
        
        #for image
        img_left=Image.open(r"E:\IGDTUW\6th semester\4HCI BCS 310\Attendance Management System\Images\8.jpg")#path set
        img_left=img_left.resize((582, 100))#size set of image (width, height) 
        self.photoimg_left=ImageTk.PhotoImage(img_left) #setting image

        f_lbl=Label(Left_frame, image=self.photoimg_left)
        f_lbl.place(x=5, y=0, width=582, height=100)

        #creating a frame
        left_inside_frame=Frame(Left_frame, bd=2, bg="white", relief=RIDGE)
        left_inside_frame.place(x=5, y=110, width=582, height=300)
        
        #Label and entry
        #AttendanceID
        attendanceID_label=Label(left_inside_frame, text="AttendanceID", font=("times new roman", 12, "bold"), bg="white")
        attendanceID_label.grid(row=0, column=0, sticky=W) 

        attendanceID_entry=ttk.Entry(left_inside_frame, width=17, textvariable=self.var_atten_id, font=("times new roman", 13, "bold"))
        attendanceID_entry.grid(row=0, column=1, pady=5, sticky=W)
        
        #Name
        Name_label=Label(left_inside_frame, text="Name", font=("times new roman", 12, "bold"), bg="white")
        Name_label.grid(row=0, column=2, sticky=W) 

        Name_entry=ttk.Entry(left_inside_frame, width=17, textvariable=self.var_atten_name, font=("times new roman", 13, "bold"))
        Name_entry.grid(row=0, column=3, pady=5, sticky=W)
        
        #date
        date_label=Label(left_inside_frame, text="Date", font=("times new roman", 12, "bold"), bg="white")
        date_label.grid(row=1, column=0, sticky=W) 

        date_entry=ttk.Entry(left_inside_frame, width=17,textvariable=self.var_atten_date, font=("times new roman", 13, "bold"))
        date_entry.grid(row=1, column=1, pady=5, sticky=W)
        
        #department
        department_label=Label(left_inside_frame, text="Department", font=("times new roman", 12, "bold"), bg="white")
        department_label.grid(row=1, column=2, sticky=W) 

        department_entry=ttk.Entry(left_inside_frame, width=17,textvariable=self.var_atten_dep, font=("times new roman", 13, "bold"))
        department_entry.grid(row=1, column=3, pady=5, sticky=W)
        
        #time
        time_label=Label(left_inside_frame, text="Time", font=("times new roman", 12, "bold"), bg="white")
        time_label.grid(row=2, column=0, sticky=W) 

        time_entry=ttk.Entry(left_inside_frame, width=17, textvariable=self.var_atten_time, font=("times new roman", 13, "bold"))
        time_entry.grid(row=2, column=1, pady=5, sticky=W)
        
        #Attendance status
        attendance_label=Label(left_inside_frame, text="Attendance Status", font=("times new roman", 12, "bold"), bg="white")
        attendance_label.grid(row=3, column=0, sticky=W) 

        self.atten_status=ttk.Combobox(left_inside_frame, width=20,textvariable=self.var_atten_attendance, font=("times new roman", 12, "bold"), state="readonly")
        self.atten_status["values"]=("Status","Present","Absent")
        self.atten_status.grid(row=3, column=1, pady=8)
        self.atten_status.current(0)

        #Button frame1
        button_frame1=Frame(left_inside_frame, bd=2, bg="white", relief=RIDGE)
        button_frame1.place(x=0, y=260, width=575, height=30)

        importCsv_button=Button(button_frame1, text="Import csv", command=self.importCsv, width=15, font=("times new roman", 12, "bold"), bg="blue", fg="white")
        importCsv_button.grid(row=0, column=0)

        export_button=Button(button_frame1, text="Export csv", command=self.exportCsv, width=15, font=("times new roman", 12, "bold"), bg="blue", fg="white")
        export_button.grid(row=0, column=1)

        update_button=Button(button_frame1, text="Update", width=15, font=("times new roman", 12, "bold"), bg="blue", fg="white")
        update_button.grid(row=0, column=2)

        #reset button
        reset_button=Button(button_frame1, text="Reset", command=self.reset_data, width=15, font=("times new roman", 12, "bold"), bg="blue", fg="white")
        reset_button.grid(row=0, column=3)
        
        #RIGHT LABEL FRAME
        Right_frame=LabelFrame(main_frame, bd=2, bg="white", relief=RIDGE, text="Student Attendance Details", font=("times new roman", 12, "bold"))
        Right_frame.place(x=620, y=10, width=600, height=523)

        #table frame
        table_frame=Frame(Right_frame, bd=2, bg="white", relief=RIDGE)
        table_frame.place(x=5, y=5, width=575, height=400)

        #==================== scroll bar table ============
        scroll_x = ttk.Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(table_frame, orient=VERTICAL)
        
        self.AttendanceReportTable=ttk.Treeview(table_frame, column=("id", "name", "department", "time", "date", "attendance"), xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)

        scroll_x.config(command=self.AttendanceReportTable.xview)
        scroll_y.config(command=self.AttendanceReportTable.yview)

        self.AttendanceReportTable.heading("id", text="Attendance id")
        self.AttendanceReportTable.heading("name", text="Name")
        self.AttendanceReportTable.heading("department", text="Department")
        self.AttendanceReportTable.heading("time", text="Time")
        self.AttendanceReportTable.heading("date", text="Date")
        self.AttendanceReportTable.heading("attendance", text="Attendance")

        self.AttendanceReportTable["show"]="headings"
        self.AttendanceReportTable.column("id", width=100)
        self.AttendanceReportTable.column("name", width=100)
        self.AttendanceReportTable.column("department", width=100)
        self.AttendanceReportTable.column("time", width=100)
        self.AttendanceReportTable.column("date", width=100)
        self.AttendanceReportTable.column("attendance", width=100)

        self.AttendanceReportTable.pack(fill=BOTH, expand=1)

        self.AttendanceReportTable.bind("<ButtonRelease>", self.get_cursor)
    #================fetch data==============
    def fetchData(self, rows):
        self.AttendanceReportTable.delete(*self.AttendanceReportTable.get_children())
        for i in rows:
            self.AttendanceReportTable.insert("", END, values=i)

    #import csv        
    def importCsv(self):
        global mydata
        mydata.clear()
        fln=filedialog.askopenfilename(initialdir=os.getcwd(), title="Open CSV", filetypes=(("CSV File", "*.csv"), ("ALL File", "*.*")), parent=self.root)
        with open(fln) as myfile:
            csvread=csv.reader(myfile, delimiter=",")
            for i in csvread:
                mydata.append(i)
            self.fetchData(mydata)

    #export csv
    def exportCsv(self):
        try:
            if len(mydata)<1:
                messagebox.showerror("No data", "No data found to export", parent=self.root)
                return False
            fln=filedialog.asksaveasfilename(defaultextension=".csv",initialdir=os.getcwd(), title="Open CSV", filetypes=(("CSV File", "*.csv"), ("ALL File", "*.*")), parent=self.root)
            with open(fln, mode="w", newline="") as myfile:
                exp_write=csv.writer(myfile, delimiter=",")
                for i in mydata:
                    exp_write.writerow(i)
                messagebox.showinfo("Data export", "your data exported to "+os.path.basename(fln)+" successfully")
        except Exception as es:
            messagebox.showerror("Error", f"Due To: {str(es)}", parent=self.root)
    
    def get_cursor(self, event=""):
        cursor_row=self.AttendanceReportTable.focus()
        content=self.AttendanceReportTable.item(cursor_row)
        rows=content['values']
        self.var_atten_id.set(rows[0])
        self.var_atten_name.set(rows[1])
        self.var_atten_dep.set(rows[2])
        self.var_atten_time.set(rows[3])
        self.var_atten_date.set(rows[4])
        self.var_atten_attendance.set(rows[5])

    def reset_data(self, event=""):
        self.var_atten_id.set("")
        self.var_atten_name.set("")
        self.var_atten_dep.set("")
        self.var_atten_time.set("")
        self.var_atten_date.set("")
        self.var_atten_attendance.set("")








if __name__ == "__main__":
    root=Tk()
    obj=Attendance(root)
    root.mainloop()