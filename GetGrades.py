import gradebook
from tkinter import *
import csv

"""
Creates the tab to get a student's min, max, and avg grades. It can also switch back
to the first tab using the menu button.
"""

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

        # radiobuttons for the min, max, and avg
        self.frame2 = Frame(self.window)
        self.radio_answer = IntVar()
        self.radio_answer.set(0)
        self.radio_min = Radiobutton(self.frame2, variable=self.radio_answer, text="Worst Grade", value=1)
        self.radio_max = Radiobutton(self.frame2, variable=self.radio_answer, text="Best Grade", value=2)
        self.radio_avg = Radiobutton(self.frame2, variable=self.radio_answer, text="Average Grade", value=3)

        # packing all of the objects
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
        gradebook.InputGrades(self.window)

    # Unpacks the GetGrades tab
    def forget(self):
        self.frame1.pack_forget()
        self.frame2.pack_forget()
        self.submit_button.pack_forget()
        self.submit_text.pack_forget()
        self.menu_button.pack_forget()

    # gives the lowest of the student's grades
    def find_min(self):
        name: str = self.entry_name.get().strip()

        with open("gradebook.csv", "r") as f:
            reader = csv.reader(f)
            for row in reader:
                if name == row[0]:
                    self.submit_text.config(text=f"{name}'s lowest grade is {min(row[1:5])}")

    # gives the highest of the students grades
    def find_max(self):
        name: str = self.entry_name.get().strip()
        maximum: int = 0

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

    # Gives the average of the student's grades
    def find_avg(self):
        name: str = self.entry_name.get().strip()

        with open("gradebook.csv", "r") as f:
            reader = csv.reader(f)
            for row in reader:
                if name == row[0]:
                    self.submit_text.config(text=f"{name}'s average is {row[5]}")

    def submit(self):
        radio: int = self.radio_answer.get()
        name: str = self.entry_name.get().strip()

        if radio == 1:
            self.find_min()
        elif radio == 2:
            self.find_max()
        elif radio == 3:
            self.find_avg()
