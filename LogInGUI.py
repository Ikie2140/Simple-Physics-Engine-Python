import tkinter as tk;

class LogInGUI:
    logname = "STAFF001"
    password = "admin123"

    root = tk.Tk()
    root.title("Log In")
    label = tk.Label(root, text = "LOG IN")
    label.pack()



    def runLogIn():
        root.mainloop()
    

    