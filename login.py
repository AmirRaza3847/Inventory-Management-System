from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
import sqlite3
import os

class Login_System:

    def __init__(self, root):
        self.root = root
        self.root.geometry("1350x700+0+0")
        self.root.title("Inventory Management System | Developed By Amir Raza")
        self.root.config(bg="#fafafa")

        # ================= VARIABLES =================
        self.var_user = StringVar()
        self.var_pass = StringVar()
        self.var_new_user = StringVar()
        self.var_new_pass = StringVar()
        self.var_question = StringVar()
        self.var_answer = StringVar()

        # ================= IMAGE =================
        img = Image.open("images/very.jpg")
        img = img.resize((350, 550))
        self.phone_image = ImageTk.PhotoImage(img)
        Label(self.root, image=self.phone_image, bd=0).place(x=200, y=50)

        # ================= LOGIN FRAME =================
        self.login_frame = Frame(self.root, bd=2, relief=RIDGE, bg="white")
        self.login_frame.place(x=650, y=90, width=350, height=460)

        Label(self.login_frame, text="Login System",
              font=("times new roman", 20, "bold"),
              bg="white").pack(pady=20)

        Label(self.login_frame, text="username",
              font=("times new roman", 14),
              bg="white").place(x=30, y=80)

        Entry(self.login_frame, textvariable=self.var_user,
              font=("times new roman", 14),
              bg="#f0f0f0").place(x=30, y=110, width=280)

        Label(self.login_frame, text="Password",
              font=("times new roman", 14),
              bg="white").place(x=30, y=160)

        Entry(self.login_frame, textvariable=self.var_pass,
              show="*", font=("times new roman", 14),
              bg="#f0f0f0").place(x=30, y=190, width=280)

        Button(self.login_frame, text="Log In",
               command=self.login,
               font=("times new roman", 15, "bold"),
               bg="#0099ff", fg="white").place(x=30, y=250, width=280, height=40)

        Button(self.login_frame, text="Forget Password?",
               command=self.forget_password_window,
               bg="white", fg="#0099ff", bd=0).place(x=110, y=300)

        Button(self.login_frame, text="Don't have an account? Sign Up",
               command=self.signup_window,
               bg="white", fg="#0099ff", bd=0).place(x=70, y=330)

    # ================= LOGIN FUNCTION =================
    def login(self):
        if self.var_user.get() == "" or self.var_pass.get() == "":
            messagebox.showerror("Error", "All fields are required")
            return

        con = sqlite3.connect("ims.db")
        cur = con.cursor()
        cur.execute("SELECT * FROM users WHERE username=? AND password=?",
                    (self.var_user.get(), self.var_pass.get()))
        row = cur.fetchone()
        con.close()

        if row is None:
            messagebox.showerror("Error", "Invalid username or Password")
        else:
            messagebox.showinfo("Success", "Login Successful")
            self.root.destroy()
           # import main   
            # inventory open hoga

    # ================= SIGNUP WINDOW =================
    def signup_window(self):
        self.signup = Toplevel(self.root)
        self.signup.title("Sign Up")
        self.signup.geometry("400x400+500+200")
        self.signup.config(bg="white")

        Label(self.signup, text="Create Account",
              font=("times new roman", 18, "bold"),
              bg="white").pack(pady=10)

        Entry(self.signup, textvariable=self.var_new_user,
              font=("times new roman", 14),
              bg="#f0f0f0").pack(pady=10, fill=X, padx=30)
        self.var_new_user.set("username")

        Entry(self.signup, textvariable=self.var_new_pass,
              show="*", font=("times new roman", 14),
              bg="#f0f0f0").pack(pady=10, fill=X, padx=30)
        self.var_new_pass.set("")

        Entry(self.signup, textvariable=self.var_question,
              font=("times new roman", 14),
              bg="#f0f0f0").pack(pady=10, fill=X, padx=30)
        self.var_question.set("Your pet name?")

        Entry(self.signup, textvariable=self.var_answer,
              font=("times new roman", 14),
              bg="#f0f0f0").pack(pady=10, fill=X, padx=30)

        Button(self.signup, text="Create Account",
               command=self.signup_save,
               font=("times new roman", 14, "bold"),
               bg="#4caf50", fg="white").pack(pady=20)

    def signup_save(self):
        con = sqlite3.connect("ims.db")
        cur = con.cursor()
        try:
            cur.execute(
                "INSERT INTO users(username,password,question,answer,role) VALUES(?,?,?,?,?)",
                (self.var_new_user.get(), self.var_new_pass.get(),
                 self.var_question.get(), self.var_answer.get(), "User"))
            con.commit()
            messagebox.showinfo("Success", "Account Created Successfully")
            self.signup.destroy()
        except:
            messagebox.showerror("Error", "username already exists")
        con.close()

    # ================= FORGET PASSWORD =================
    def forget_password_window(self):
        self.forget = Toplevel(self.root)
        self.forget.title("Forget Password")
        self.forget.geometry("400x300+500+250")
        self.forget.config(bg="white")

        Label(self.forget, text="Reset Password",
              font=("times new roman", 18, "bold"),
              bg="white").pack(pady=10)

        Entry(self.forget, textvariable=self.var_user,
              font=("times new roman", 14),
              bg="#f0f0f0").pack(pady=10, fill=X, padx=30)

        Entry(self.forget, textvariable=self.var_answer,
              font=("times new roman", 14),
              bg="#f0f0f0").pack(pady=10, fill=X, padx=30)

        Button(self.forget, text="Verify",
               command=self.reset_password,
               font=("times new roman", 14, "bold"),
               bg="#ff9800", fg="white").pack(pady=20)

    def reset_password(self):
        con = sqlite3.connect("ims.db")
        cur = con.cursor()
        cur.execute("SELECT * FROM users WHERE username=? AND answer=?",
                    (self.var_user.get(), self.var_answer.get()))
        row = cur.fetchone()

        if row is None:
            messagebox.showerror("Error", "Wrong details")
        else:
            self.root.destroy()
            os.system("python dashboard.py")
            cur.execute("UPDATE users SET password='1234' WHERE username=?",
                        (self.var_user.get(),))
            con.commit()
            messagebox.showinfo("Success", "Password reset to 1234")
            self.forget.destroy()
        con.close()


if __name__ == "__main__":
    root = Tk()
    obj = Login_System(root)
    root.mainloop()