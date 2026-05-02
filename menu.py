# menu.py

# Import necessary libraries
from tkinter import *
import tkinter.messagebox as messagebox

class Dashboard:
    def __init__(self, root):
        self.root = root
        self.root.title('Facebook Auto Bot Dashboard')
        self.root.geometry('500x600')

        self.create_login_screen()

    def create_login_screen(self):
        self.login_frame = Frame(self.root)
        self.login_frame.pack(pady=20)

        self.label_username = Label(self.login_frame, text='Username:')
        self.label_username.grid(row=0, column=0)
        self.entry_username = Entry(self.login_frame)
        self.entry_username.grid(row=0, column=1)

        self.label_password = Label(self.login_frame, text='Password:')
        self.label_password.grid(row=1, column=0)
        self.entry_password = Entry(self.login_frame, show='*')
        self.entry_password.grid(row=1, column=1)

        self.btn_login = Button(self.login_frame, text='Login', command=self.login)
        self.btn_login.grid(row=2, columnspan=2)

    def login(self):
        username = self.entry_username.get()
        password = self.entry_password.get()
        if username == 'playd4162-del' and password == 'password':
            self.login_frame.destroy()
            self.create_main_menu()
        else:
            messagebox.showerror('Error', 'Invalid Credentials')

    def create_main_menu(self):
        self.menu_frame = Frame(self.root)
        self.menu_frame.pack(pady=20)

        self.label_menu = Label(self.menu_frame, text='Main Menu', font=('Arial', 18))
        self.label_menu.grid(row=0, column=0, columnspan=2)

        options = [
            'Auto Engagement',
            'Media Scraping',
            'Profile Analytics',
            'Auto Follow',
            'Auto Message',
            'Story Viewer',
            'Targeting',
            'Scheduling',
            'Settings Management',
            'Option 10',
            'Option 11',
            'Option 12',
            'Option 13',
            'Option 14',
            'Option 15',
        ]

        for index, option in enumerate(options):
            btn = Button(self.menu_frame, text=option, command=lambda opt=option: self.select_option(opt))
            btn.grid(row=index + 1, column=0, padx=10, pady=5)

    def select_option(self, option):
        messagebox.showinfo('Selected Option', f'You selected: {option}')

if __name__ == '__main__':
    root = Tk()
    app = Dashboard(root)
    root.mainloop()