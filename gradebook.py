from tkinter import *


class Gradebook:
    def __init__(self, window):
        self.window = window
        self.label_name = Label(self.window, text="Name")
        self.entry_name = Entry(self.window, width=30)

        self.label_name.pack(side=LEFT)
