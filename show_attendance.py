import pandas as pd
from glob import glob
import os
import tkinter
import csv
import tkinter as tk
from tkinter import *
import sqlite3

def subjectchoose(text_to_speech):
    def calculate_attendance():
        Subject = tx.get()
        if Subject == "":
            t = 'Please enter the subject name.'
            text_to_speech(t)
            return

        conn = sqlite3.connect('Attendance/attendance.db')
        table_name = f"attendance_{Subject.replace(' ', '_').replace('-', '_')}"
        df = pd.read_sql_query(f"SELECT * FROM {table_name}", conn)
        conn.close()

        if df.empty:
            t = 'No attendance records found for this subject.'
            text_to_speech(t)
            return

        # Calculate daily attendance
        daily_df = df.groupby('date').agg(
            total_students=('status', 'count'),
            present_students=('status', lambda x: (x == 'Present').sum())
        ).reset_index()
        daily_df['percentage'] = (daily_df['present_students'] / daily_df['total_students'] * 100).round(2)
        daily_df = daily_df.sort_values(by='date')

        root = tkinter.Tk()
        root.title(f"Daily Attendance for {Subject}")
        root.configure(background="black")

        columns = ['Date', 'Total Students', 'Present Students', 'Percentage']
        for i, col in enumerate(columns):
            label = tkinter.Label(
                root,
                width=15,
                height=1,
                fg="yellow",
                font=("times", 15, "bold"),
                bg="black",
                text=col,
                relief=tkinter.RIDGE,
            )
            label.grid(row=0, column=i)

        r = 1
        for index, row in daily_df.iterrows():
            for i, col in enumerate(['date', 'total_students', 'present_students', 'percentage']):
                label = tkinter.Label(
                    root,
                    width=15,
                    height=1,
                    fg="yellow",
                    font=("times", 15, "bold"),
                    bg="black",
                    text=str(row[col]),
                    relief=tkinter.RIDGE,
                )
                label.grid(row=r, column=i)
            r += 1
        root.mainloop()

    subject = Tk()
    subject.title("View Subject Attendance")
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
        text="View Attendance",
        command=calculate_attendance,
        bd=7,
        font=("times new roman", 15),
        bg="black",
        fg="yellow",
        height=2,
        width=12,
        relief=RIDGE,
    )
    fill_a.place(x=195, y=170)
    subject.mainloop()
