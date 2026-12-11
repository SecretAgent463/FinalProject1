from tkinter import *
from pathlib import Path
import csv
import GetGrades

"""
Creates the tab to input student grades. The menu can be used to switch to the tab to
min, max, and avg grades without the user having to look at the csv.
"""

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
        self.submit_text = Label(self.big_frame, text="", fg="black")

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

        # creates the menu button that switches between tabs
        self.menu_button = Menubutton(self.big_frame, text="Menu")
        self.menu_button.menu = Menu(self.menu_button)
        self.menu_button["menu"] = self.menu_button.menu
        self.menu_button.menu.add_radiobutton(label="Input Grades")
        self.menu_button.menu.add_radiobutton(label="Get Grades", command=self.tab2)

        # packs the objects that are always visible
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

    def tab2(self):
        # Changes to the Get Grades tab

        self.forget()
        GetGrades.GetGrades(self.window)

    def forget(self):
        # forgets everything packed in InputGrades class

        self.big_frame.pack_forget()
        self.submit_button.pack_forget()

    def confirm_attempts(self):
        """
        Packs the entry boxes that are used to enter grades. Also forgets the boxes
        when the button is pressed so the boxes don't pack twice.
        """
        attempts: str = self.entry_attempt.get()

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
            self.submit_text.config(text=f"Please enter a number 1-4", fg="red")

    def submit(self):
        """
        Checks that all information entered is acceptible and writes it all
        into the csv file called gradebook.csv.

        :return: only used to exit the function when an error occurs.
        """
        attempts: str = self.entry_attempt.get().strip()
        name: str = self.entry_name.get().strip()
        path = Path("gradebook.csv")
        header: list = ["Name", "Attempt1", "Attempt2", "Attempt3", "Attempt4", "Final (avg)"]
        student_grades: list = [name]
        attempt1: str = self.entry_score1.get().strip()
        attempt2: str = self.entry_score2.get().strip()
        attempt3: str = self.entry_score3.get().strip()
        attempt4: str = self.entry_score4.get().strip()
        attempt_list: list = [attempt1, attempt2, attempt3, attempt4]
        total: int = 0
        count: int = 0

        # Forgets the score frames and submit text when submit is pressed
        self.frame3.pack_forget()
        self.frame4.pack_forget()
        self.frame5.pack_forget()
        self.frame6.pack_forget()
        self.submit_text.config(text="", fg="black")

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
            self.submit_text.config(text=f"Please enter a number between 0 and 100 for each score", fg="red")
            return
        else:
            for i in student_grades:
                if type(i) == int:
                    total += i
                    count += 1
            average = total / count
            student_grades.append(average)

        if name == "":
            self.submit_text.config(text=f"Please enter a name", fg="red")
            return

        if path.exists():
            with open("gradebook.csv", "a+", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(student_grades)
            self.submit_text.config(text="Entry successful", fg="green")
        else:
            with open("gradebook.csv", "a+", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(header)
                writer.writerow(student_grades)
            self.submit_text.config(text="Entry successful", fg="green")

# This is the window to retrieve a student's min, max, or avg grade



