from tkinter import *
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import sqlite3

class CategoryClass:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1100x550+220+130")
        self.root.title("Inventory Management System | Developed By Amir Raza")
        self.root.config(bg="white")
        self.root.focus_force()

        # ================= VARIABLES =================
        self.var_cat_id = StringVar()
        self.var_name = StringVar()

        # ================= DATABASE =================
        self.create_db()

        # ================= TITLE =================
        title = Label(
            self.root,
            text="Manage Product Category",
            font=("goudy old style", 28, "bold"),
            bg="#184a45",
            fg="white",
            bd=3,
            relief=RIDGE
        )
        title.pack(side=TOP, fill=X, padx=10, pady=10)

        # ================= LEFT SECTION =================
        lbl_name = Label(
            self.root,
            text="Enter Category Name",
            font=("goudy old style", 22),
            bg="white"
        )
        lbl_name.place(x=50, y=100)

        txt_name = Entry(
            self.root,
            textvariable=self.var_name,
            font=("goudy old style", 18),
            bg="lightyellow"
        )
        txt_name.place(x=50, y=150, width=300, height=35)

        btn_add = Button(
            self.root,
            text="ADD",
            command=self.add,
            font=("goudy old style", 15, "bold"),
            bg="#4caf50",
            fg="white",
            cursor="hand2"
        )
        btn_add.place(x=370, y=150, width=150, height=35)

        btn_delete = Button(
            self.root,
            text="DELETE",
            command=self.delete,
            font=("goudy old style", 15, "bold"),
            bg="red",
            fg="white",
            cursor="hand2"
        )
        btn_delete.place(x=530, y=150, width=150, height=35)

        # ================= RIGHT SECTION (TREEVIEW) =================
        tree_frame = Frame(self.root, bd=3, relief=RIDGE)
        tree_frame.place(x=700, y=100, width=380, height=100)

        scroll_y = Scrollbar(tree_frame, orient=VERTICAL)
        scroll_y.pack(side=RIGHT, fill=Y)

        self.CategoryTable = ttk.Treeview(
            tree_frame,
            columns=("cid", "name"),
            yscrollcommand=scroll_y.set
        )

        scroll_y.config(command=self.CategoryTable.yview)

        self.CategoryTable.heading("cid", text="C ID")
        self.CategoryTable.heading("name", text="Category Name")
        self.CategoryTable["show"] = "headings"

        self.CategoryTable.column("cid", width=80, anchor=CENTER)
        self.CategoryTable.column("name", width=250)

        self.CategoryTable.pack(fill=BOTH, expand=1)
        self.CategoryTable.bind("<ButtonRelease-1>", self.get_data)

        self.show()

        # ================= IMAGES =================
        self.load_images()

    # ================= DATABASE =================
    def create_db(self):
        con = sqlite3.connect("ims.db")
        cur = con.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS category(
                cid INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT
            )
        """)
        con.commit()
        con.close()

    # ================= ADD =================
    def add(self):
        if self.var_name.get() == "":
            messagebox.showerror("Error", "Category Name Required", parent=self.root)
            return

        con = sqlite3.connect("ims.db")
        cur = con.cursor()
        cur.execute("INSERT INTO category(name) VALUES(?)", (self.var_name.get(),))
        con.commit()
        con.close()

        self.show()
        self.var_name.set("")
        messagebox.showinfo("Success", "Category Added Successfully", parent=self.root)

    # ================= SHOW =================
    def show(self):
        con = sqlite3.connect("ims.db")
        cur = con.cursor()
        cur.execute("SELECT * FROM category")
        rows = cur.fetchall()

        self.CategoryTable.delete(*self.CategoryTable.get_children())
        for row in rows:
            self.CategoryTable.insert("", END, values=row)

        con.close()

    # ================= GET DATA =================
    def get_data(self, event):
        selected = self.CategoryTable.focus()
        data = self.CategoryTable.item(selected, "values")

        if data:
            self.var_cat_id.set(data[0])
            self.var_name.set(data[1])

    # ================= DELETE =================
    def delete(self):
        if self.var_cat_id.get() == "":
            messagebox.showerror("Error", "Select Category First", parent=self.root)
            return

        con = sqlite3.connect("ims.db")
        cur = con.cursor()
        cur.execute("DELETE FROM category WHERE cid=?", (self.var_cat_id.get(),))
        con.commit()
        con.close()

        self.show()
        self.var_cat_id.set("")
        self.var_name.set("")
        messagebox.showinfo("Success", "Category Deleted Successfully", parent=self.root)

    # ================= IMAGES =================
    def load_images(self):
        img1 = Image.open("images/cat.jpg")
        img1 = img1.resize((480, 230), Image.LANCZOS)
        self.photo1 = ImageTk.PhotoImage(img1)

        lbl_img1 = Label(self.root, image=self.photo1, bd=2, relief=RAISED)
        lbl_img1.place(x=50, y=260)

        img2 = Image.open("images/category.jpg")
        img2 = img2.resize((480, 230), Image.LANCZOS)
        self.photo2 = ImageTk.PhotoImage(img2)

        lbl_img2 = Label(self.root, image=self.photo2, bd=2, relief=RAISED)
        lbl_img2.place(x=580, y=260)


# ================= MAIN =================
if __name__ == "__main__":
    root = Tk()
    app = CategoryClass(root)
    root.mainloop()
