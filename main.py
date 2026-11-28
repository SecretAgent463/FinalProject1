from gradebook import *

def main():
    window = Tk()
    window.title("Gradebook")
    window.geometry("300x300")
    window.resizable(width=False, height=False)

    Gradebook(window)
    window.mainloop()


if __name__ == '__main__':
    main()