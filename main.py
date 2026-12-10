from gradebook import *

def main():
    window = Tk()
    window.title("Gradebook")
    window.geometry("300x400")
    window.resizable(width=False, height=False)

    InputGrades(window)
    window.mainloop()


if __name__ == '__main__':
    main()