from tkinter import *
from getgrades import GetGrades
from pathlib import Path
import csv

"""Formatting the GUI to interact with the Gradebook"""

class InputGrades:

    # Initial setup for the GUI
    def __init__(self, window):
        # Encompasses everything that is packed
        self.big_frame = Frame(window)

        # Initial objects
        self.window = window
        self.frame1 = Frame(self.big_frame)
        self.label_name = Label(self.frame1, text="Student Name")
        self.entry_name = Entry(self.frame1)
        self.frame2 = Frame(self.big_frame)
        self.label_attempt = Label(self.frame2, text="Attempts")
        self.entry_attempt = Entry(self.frame2)
        self.confirm_button = Button(self.big_frame, text="Confirm", command=self.confirm_attempts)
        self.submit_button = Button(self.window, text="Submit", command=self.submit)
        self.submit_text = Label(self.big_frame, text="")

        # The are the score boxes based on the number of attempts
        self.frame3 = Frame(self.big_frame)
        self.score1 = Label(self.frame3, text="score 1")
        self.entry_score1 = Entry(self.frame3)
        self.frame4 = Frame(self.big_frame)
        self.score2 = Label(self.frame4, text="score 2")
        self.entry_score2 = Entry(self.frame4)
        self.frame5 = Frame(self.big_frame)
        self.score3 = Label(self.frame5, text="score 3")
        self.entry_score3 = Entry(self.frame5)
        self.frame6 = Frame(self.big_frame)
        self.score4 = Label(self.frame6, text="score 4")
        self.entry_score4 = Entry(self.frame6)
        self.score_packing_list = [self.score1, self.score2, self.score3, self.score4]
        self.entry_packing_list = [self.entry_score1, self.entry_score2, self.entry_score3, self.entry_score4]
        self.frame_packing_list = [self.frame3, self.frame4, self.frame5, self.frame6]

        self.menu_button = Menubutton(self.big_frame, text="Menu")
        self.menu_button.menu = Menu(self.menu_button)
        self.menu_button["menu"] = self.menu_button.menu
        self.menu_button.menu.add_radiobutton(label="Input Grades")
        self.menu_button.menu.add_radiobutton(label="Get Grades", command=self.tab2)

        self.big_frame.pack()
        self.menu_button.pack()
        self.frame1.pack(pady=10)
        self.label_name.pack(side=LEFT)
        self.entry_name.pack()
        self.frame2.pack()
        self.label_attempt.pack(side=LEFT, padx=14)
        self.entry_attempt.pack()
        self.confirm_button.pack(pady=10)
        self.submit_button.pack(side=BOTTOM, pady = 30)
        self.submit_text.pack(side=BOTTOM)

    # Changes to the Get Grades tab
    def tab2(self):
        self.forget()
        GetGrades(self.window)

    # forgets everything packed in InputGrades class
    def forget(self):
        self.big_frame.pack_forget()
        self.submit_button.pack_forget()

    def confirm_attempts(self):
        attempts = self.entry_attempt.get()

        self.frame3.pack_forget()
        self.frame4.pack_forget()
        self.frame5.pack_forget()
        self.frame6.pack_forget()
        self.submit_text.config(text="")

        if attempts == '1' or attempts == '2' or attempts == '3' or attempts == '4':
            attempts = int(attempts)
            for i in range(attempts):
                self.frame_packing_list[i].pack()
                self.score_packing_list[i].pack()
                self.entry_packing_list[i].pack()
        elif attempts != type(int) or attempts <= 0 or attempts > 4:
            self.submit_text.config(text=f"Please enter a number 1-4")

    def submit(self):
        attempts = self.entry_attempt.get().strip()
        name = self.entry_name.get().strip()
        path = Path("gradebook.csv")
        header = ["Name", "Attempt1", "Attempt2", "Attempt3", "Attempt4", "Final (avg)"]
        student_grades = [name]
        attempt1 = self.entry_score1.get().strip()
        attempt2 = self.entry_score2.get().strip()
        attempt3 = self.entry_score3.get().strip()
        attempt4 = self.entry_score4.get().strip()
        attempt_list = [attempt1, attempt2, attempt3, attempt4]
        total = 0
        count = 0

        # Forgets the score frames and submit text when submit is pressed
        self.frame3.pack_forget()
        self.frame4.pack_forget()
        self.frame5.pack_forget()
        self.frame6.pack_forget()
        self.submit_text.config(text="")

        # adds the chosen scores to a list that will be written to the csv file
        try:
            for i in range(int(attempts)):
                if 0 <= int(attempt_list[i]) <= 100:
                    student_grades.append(int(attempt_list[i]))
            temp_student_grades = student_grades
            if len(student_grades) != 5:
                for i in range(5 - len(temp_student_grades)):
                    student_grades.append("none")
            self.entry_score1.delete(0, END)
            self.entry_score2.delete(0, END)
            self.entry_score3.delete(0, END)
            self.entry_score4.delete(0, END)
        except ValueError:
            self.submit_text.config(text=f"Please enter a number between 0 and 100 for each score")
            return
        else:
            for i in student_grades:
                if type(i) == int:
                    total += i
                    count += 1
            average = total / count
            student_grades.append(average)

        if name == "":
            self.submit_text.config(text=f"Please enter a name")
            return

        if path.exists():
            with open("gradebook.csv", "a+", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(student_grades)
            self.submit_text.config(text="Entry successful")
        else:
            with open("gradebook.csv", "a+", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(header)
                writer.writerow(student_grades)
            self.submit_text.config(text="Entry successful")

# This is the window to retrieve a student's min, max, or avg grade

class GetGrades:
    def __init__(self,window):
        # Initial objects
        self.window = window
        self.frame1 = Frame(self.window)
        self.label_name = Label(self.frame1,text="Student Name")
        self.entry_name = Entry(self.frame1)
        self.submit_button = Button(self.window, text="Submit", command=self.submit)
        self.submit_text = Label(self.window, text="")

        # Creates the menu along with its functions
        self.menu_button = Menubutton(self.window, text="Menu")
        self.menu_button.menu = Menu(self.menu_button)
        self.menu_button["menu"] = self.menu_button.menu
        self.menu_button.menu.add_radiobutton(label="Input Grades", command=self.tab1)
        self.menu_button.menu.add_radiobutton(label="Get Grades")

        self.frame2 = Frame(self.window)
        self.radio_answer = IntVar()
        self.radio_answer.set(0)
        self.radio_min = Radiobutton(self.frame2, variable=self.radio_answer, text="Worst Grade", value=1)
        self.radio_max = Radiobutton(self.frame2, variable=self.radio_answer, text="Best Grade", value=2)
        self.radio_avg = Radiobutton(self.frame2, variable=self.radio_answer, text="Average Grade", value=3)

        self.menu_button.pack()
        self.frame1.pack(pady=10)
        self.label_name.pack(side=LEFT)
        self.entry_name.pack()
        self.frame2.pack(pady=10)
        self.radio_min.pack(side=LEFT)
        self.radio_max.pack(side=LEFT)
        self.radio_avg.pack(side=LEFT)
        self.submit_text.pack(pady=10)
        self.submit_button.pack(side=BOTTOM, pady = 30)

    # Switches to the Input Grades tab
    def tab1(self):
        self.forget()
        InputGrades(self.window)

    # Unpacks the GetGrades tab
    def forget(self):
        self.frame1.pack_forget()
        self.frame2.pack_forget()
        self.submit_button.pack_forget()
        self.submit_text.pack_forget()
        self.menu_button.pack_forget()

    def find_min(self):
        name = self.entry_name.get().strip()

        with open("gradebook.csv", "r") as f:
            reader = csv.reader(f)
            for row in reader:
                if name == row[0]:
                    self.submit_text.config(text=f"{name}'s lowest grade is {min(row[1:5])}")

    def find_max(self):
        name = self.entry_name.get().strip()
        maximum = 0

        with open("gradebook.csv", "r") as f:
            reader = csv.reader(f)
            for row in reader:
                if name == row[0]:
                    for i in row:
                        try:
                            i = int(i)
                            if i > maximum:
                                maximum = i
                        except ValueError:
                            pass
                    self.submit_text.config(text=f"{name}'s highest grade is {maximum}")

    def find_avg(self):
        name = self.entry_name.get().strip()

        with open("gradebook.csv", "r") as f:
            reader = csv.reader(f)
            for row in reader:
                if name == row[0]:
                    self.submit_text.config(text=f"{name}'s average is {row[5]}")

    def submit(self):
        radio = self.radio_answer.get()
        name = self.entry_name.get().strip()

        if radio == 1:
            self.find_min()
        elif radio == 2:
            self.find_max()
        elif radio == 3:
            self.find_avg()

