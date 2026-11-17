import tkinter as tk;

# class LogInGUI:
#     logname = "STAFF001"
#     password = "admin123"
#     root = tk.Tk()
#     root.title("Log In")
#     label = tk.Label(root, text = "LOG IN")
#     label.pack()

#     def runLogIn():
#         root.mainloop()
    
class LogInGUI(Tk tk):
    def __init__ (self):
        super().__init__()
        self.title("LOG IN")
        self.geometry("900x560")
        self.build_ui()
        self.refresh()
        self.auto_refresh()