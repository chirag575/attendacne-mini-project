import cv2
import os
import numpy as np
import pandas as pd
import datetime
import time
import csv
import tkinter as tk
from tkinter import *
from PIL import ImageTk, Image


def subjectChoose(text_to_speech):
    def fillAttendance():
        sub = tx.get()
        if sub == "":
            t = "Please enter the subject name!!!"
            text_to_speech(t)
        else:
            # Load student details
            student_df = pd.read_csv("StudentDetails/studentdetails.csv")
            total_students = len(student_df)

            # Create attendance directory if it doesn't exist
            subject_dir = f"Attendance/{sub}"
            if not os.path.exists(subject_dir):
                os.makedirs(subject_dir)

            # Initialize face recognizer and detector
            recognizer = cv2.face.LBPHFaceRecognizer_create()
            detector = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")

            # Load trained model
            try:
                recognizer.read("./TrainingImageLabel/Trainner.yml")
            except:
                t = "Please train the images first!"
                text_to_speech(t)
                return

            # Start camera for face recognition
            cam = cv2.VideoCapture(0)
            
            # Initialize attendance tracking
            attendance_dict = {}
            saved_students = set()  # Track students for whom images are saved
            announced_present = set()  # Track announced present students

            # Process for a fixed time or number of frames
            start_time = time.time()
            processed_faces = 0
            cv2.namedWindow("Taking Attendance", cv2.WINDOW_FULLSCREEN)

            while True:
                ret, img = cam.read()
                if not ret:
                    break
                    
                gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
                faces = detector.detectMultiScale(gray, 1.1, 3)
                
                for (x, y, w, h) in faces:
                    cv2.rectangle(img, (x, y), (x + w, y + h), (255, 0, 0), 2)
                    Id, conf = recognizer.predict(gray[y : y + h, x : x + w])
                    
                    # If confidence is less than 100, consider it a match
                    if conf < 100:
                        # Get student name from student details
                        student_row = student_df[student_df['Enrollment'] == Id]
                        if not student_row.empty:
                            name = student_row.iloc[0]['Name']
                            attendance_dict[Id] = name
                            processed_faces += 1
                            # Display name on image
                            cv2.putText(img, f"{name} - {Id}", (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
                            # Save image with student name while taking attendance quickly
                            img_path = f"{subject_dir}/{name}_{Id}_{int(time.time())}.jpg"
                            cv2.imwrite(img_path, img)
                            # Announce present student once
                            if Id not in announced_present:
                                threading.Thread(target=text_to_speech, args=(f"{name} is present",)).start()
                                announced_present.add(Id)
                    
                    # Break if we've processed enough faces or time has passed
                    if processed_faces >= 200 or (time.time() - start_time) > 120:  # 120 seconds max
                        break
                
                cv2.imshow("Taking Attendance", img)
                if cv2.waitKey(1) == ord('q') or processed_faces >= 200 or (time.time() - start_time) > 120:
                    break
            
            cam.release()
            cv2.destroyAllWindows()
            
            # Calculate present and absent students
            present_students = len(attendance_dict)
            absent_students = total_students - present_students
            
            # Voice announcement
            if absent_students == 0:
                text_to_speech("Every student is present")
            else:
                absent_names = []
                for index, row in student_df.iterrows():
                    enrollment = row['Enrollment']
                    if enrollment not in attendance_dict:
                        absent_names.append(row['Name'])
                if absent_names:
                    for name in absent_names:
                        text_to_speech(f"{name} is absent")
                        time.sleep(1)  # Pause between announcements
                else:
                    text_to_speech(f"{absent_students} students are absent")
            
            # Save attendance data
            now = datetime.datetime.now()
            date = now.strftime("%Y-%m-%d")

            # Create attendance directory if it doesn't exist
            subject_dir = f"Attendance/{sub}"
            if not os.path.exists(subject_dir):
                os.makedirs(subject_dir)

            # Save to database
            conn = sqlite3.connect('Attendance/attendance.db')
            c = conn.cursor()
            table_name = f"attendance_{sub.replace(' ', '_').replace('-', '_')}"
            c.execute(f'''CREATE TABLE IF NOT EXISTS {table_name} (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT,
                enrollment INTEGER,
                name TEXT,
                status TEXT
            )''')
            for index, row in student_df.iterrows():
                enrollment = row['Enrollment']
                name = row['Name']
                status = "Present" if enrollment in attendance_dict else "Absent"
                c.execute(f"INSERT INTO {table_name} (date, enrollment, name, status) VALUES (?, ?, ?, ?)", (date, enrollment, name, status))
            conn.commit()
            conn.close()

            res = f"Attendance Taken for {sub}"
            # In a real implementation, we would update a notification label
            # For now, we'll just print to console
            print(res)
    
    # GUI for subject selection
    subject = tk.Tk()
    subject.title("Subject...")
    subject.geometry("580x320")
    subject.resizable(0, 0)
    subject.configure(background="black")
    
    titl = tk.Label(subject, bg="black", relief=RIDGE, bd=10, font=("arial", 30))
    titl.pack(fill=X)
    
    titl = tk.Label(
        subject,
        text="Which Subject of Attendance?",
        bg="black",
        fg="green",
        font=("arial", 25),
    )
    titl.place(x=100, y=12)

    def Attf():
        sub = tx.get()
        if sub == "":
            t = "Please enter the subject name!!!"
            text_to_speech(t)
        else:
            os.startfile(f"Attendance\\{sub}")

    attf = tk.Button(
        subject,
        text="Check Sheets",
        command=Attf,
        bd=7,
        font=("times new roman", 15),
        bg="black",
        fg="yellow",
        height=2,
        width=10,
        relief=RIDGE,
    )
    attf.place(x=360, y=170)

    sub = tk.Label(
        subject,
        text="Enter Subject",
        width=10,
        height=2,
        bg="black",
        fg="yellow",
        bd=5,
        relief=RIDGE,
        font=("times new roman", 15),
    )
    sub.place(x=50, y=100)

    tx = tk.Entry(
        subject,
        width=15,
        bd=5,
        bg="black",
        fg="yellow",
        relief=RIDGE,
        font=("times", 30, "bold"),
    )
    tx.place(x=190, y=100)

    fill_a = tk.Button(
        subject,
        text="Fill Attendance",
        command=fillAttendance,
        bd=7,
        font=("times new roman", 15),
        bg="black",
        fg="yellow",
        height=2,
        width=12,
        relief=RIDGE,
    )
    fill_a.place(x=195, y=170)
