from tkinter import *
from tkinter import ttk, messagebox
import sqlite3

class productClass:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1100x500+220+130")
        self.root.title("Inventory Management System | Developed By Amir Raza")
        self.root.config(bg="white")
        self.root.focus_force()

        # ================= VARIABLES =================
        self.var_pid = StringVar()
        self.var_category = StringVar()
        self.var_supplier = StringVar()
        self.var_name = StringVar()
        self.var_price = StringVar()
        self.var_qty = StringVar()
        self.var_status = StringVar()
        self.var_searchby = StringVar()
        self.var_searchtxt = StringVar()

        # ================= DATABASE =================
        self.create_table()

        # ================= TITLE =================
        title = Label(self.root, text="Manage Product Details",
                      font=("goudy old style", 18, "bold"),
                      bg="#0f4d7d", fg="white")
        title.place(x=0, y=0, relwidth=1, height=40)

        # ================= LEFT FRAME =================
        lbl_category = Label(self.root, text="Category", bg="white",
                             font=("goudy old style", 15))
        lbl_category.place(x=30, y=60)
        txt_category = Entry(self.root, textvariable=self.var_category,
                             font=("goudy old style", 15), bg="lightyellow")
        txt_category.place(x=150, y=60, width=200)

        lbl_supplier = Label(self.root, text="Supplier", bg="white",
                             font=("goudy old style", 15))
        lbl_supplier.place(x=30, y=100)
        txt_supplier = Entry(self.root, textvariable=self.var_supplier,
                             font=("goudy old style", 15), bg="lightyellow")
        txt_supplier.place(x=150, y=100, width=200)

        lbl_name = Label(self.root, text="Name", bg="white",
                         font=("goudy old style", 15))
        lbl_name.place(x=30, y=140)
        txt_name = Entry(self.root, textvariable=self.var_name,
                         font=("goudy old style", 15), bg="lightyellow")
        txt_name.place(x=150, y=140, width=200)

        lbl_price = Label(self.root, text="Price", bg="white",
                          font=("goudy old style", 15))
        lbl_price.place(x=30, y=180)
        txt_price = Entry(self.root, textvariable=self.var_price,
                          font=("goudy old style", 15), bg="lightyellow")
        txt_price.place(x=150, y=180, width=200)

        lbl_qty = Label(self.root, text="QTY", bg="white",
                        font=("goudy old style", 15))
        lbl_qty.place(x=30, y=220)
        txt_qty = Entry(self.root, textvariable=self.var_qty,
                        font=("goudy old style", 15), bg="lightyellow")
        txt_qty.place(x=150, y=220, width=200)

        lbl_status = Label(self.root, text="Status", bg="white",
                           font=("goudy old style", 15))
        lbl_status.place(x=30, y=260)
        cmb_status = ttk.Combobox(self.root, textvariable=self.var_status,
                                  values=("Active", "Inactive"),
                                  state="readonly", justify=CENTER)
        cmb_status.place(x=150, y=260, width=200)
        cmb_status.current(0)

        # ================= BUTTONS =================
        Button(self.root, text="Save", command=self.add,
               bg="#2196f3", fg="white",
               font=("goudy old style", 15)).place(x=30, y=320, width=80)

        Button(self.root, text="Update", command=self.update,
               bg="#4caf50", fg="white",
               font=("goudy old style", 15)).place(x=120, y=320, width=80)

        Button(self.root, text="Delete", command=self.delete,
               bg="#f44336", fg="white",
               font=("goudy old style", 15)).place(x=210, y=320, width=80)

        Button(self.root, text="Clear", command=self.clear,
               bg="#607d8b", fg="white",
               font=("goudy old style", 15)).place(x=300, y=320, width=80)

        # ================= SEARCH FRAME =================
        searchFrame = LabelFrame(self.root, text="Search Product",
                                 font=("goudy old style", 12),
                                 bg="white", bd=2)
        searchFrame.place(x=420, y=50, width=650, height=70)

        cmb_search = ttk.Combobox(searchFrame, textvariable=self.var_searchby,
                                  values=("supplier", "name"),
                                  state="readonly")
        cmb_search.place(x=10, y=10, width=150)
        cmb_search.current(0)

        txt_search = Entry(searchFrame, textvariable=self.var_searchtxt,
                           font=("goudy old style", 15),
                           bg="lightyellow")
        txt_search.place(x=170, y=10, width=300)

        Button(searchFrame, text="Search", command=self.search,
               bg="#4caf50", fg="white",
               font=("goudy old style", 15)).place(x=480, y=8, width=120)

        # ================= TREEVIEW =================
        frame = Frame(self.root, bd=3, relief=RIDGE)
        frame.place(x=420, y=130, width=650, height=340)

        scrollx = Scrollbar(frame, orient=HORIZONTAL)
        scrolly = Scrollbar(frame, orient=VERTICAL)

        self.ProductTable = ttk.Treeview(
            frame,
            columns=("pid", "category", "supplier", "name", "price", "qty", "status"),
            xscrollcommand=scrollx.set,
            yscrollcommand=scrolly.set
        )

        scrollx.pack(side=BOTTOM, fill=X)
        scrolly.pack(side=RIGHT, fill=Y)
        scrollx.config(command=self.ProductTable.xview)
        scrolly.config(command=self.ProductTable.yview)

        for col in self.ProductTable["columns"]:
            self.ProductTable.heading(col, text=col.upper())
            self.ProductTable.column(col, width=100)

        self.ProductTable["show"] = "headings"
        self.ProductTable.pack(fill=BOTH, expand=1)
        self.ProductTable.bind("<ButtonRelease-1>", self.get_data)

        self.show()

    # ================= DATABASE =================
    def create_table(self):
        con = sqlite3.connect("ims.db")
        cur = con.cursor()
        cur.execute("""
        CREATE TABLE IF NOT EXISTS product(
            pid INTEGER PRIMARY KEY AUTOINCREMENT,
            category TEXT,
            supplier TEXT,
            name TEXT,
            price TEXT,
            qty TEXT,
            status TEXT
        )""")
        con.commit()
        con.close()

    # ================= CRUD FUNCTIONS =================
    def add(self):
        if self.var_name.get() == "":
            messagebox.showerror("Error", "Product Name required")
            return
        con = sqlite3.connect("ims.db")
        cur = con.cursor()
        cur.execute("INSERT INTO product(category,supplier,name,price,qty,status) VALUES (?,?,?,?,?,?)",
                    (self.var_category.get(), self.var_supplier.get(),
                     self.var_name.get(), self.var_price.get(),
                     self.var_qty.get(), self.var_status.get()))
        con.commit()
        con.close()
        self.show()
        self.clear()
        messagebox.showinfo("Success", "Product Added")

    def show(self):
        con = sqlite3.connect("ims.db")
        cur = con.cursor()
        cur.execute("SELECT * FROM product")
        rows = cur.fetchall()
        self.ProductTable.delete(*self.ProductTable.get_children())
        for row in rows:
            self.ProductTable.insert("", END, values=row)
        con.close()

    def get_data(self, ev):
        row = self.ProductTable.item(self.ProductTable.focus())["values"]
        self.var_pid.set(row[0])
        self.var_category.set(row[1])
        self.var_supplier.set(row[2])
        self.var_name.set(row[3])
        self.var_price.set(row[4])
        self.var_qty.set(row[5])
        self.var_status.set(row[6])

    def update(self):
        con = sqlite3.connect("ims.db")
        cur = con.cursor()
        cur.execute("""UPDATE product SET
            category=?, supplier=?, name=?, price=?, qty=?, status=?
            WHERE pid=?""",
            (self.var_category.get(), self.var_supplier.get(),
             self.var_name.get(), self.var_price.get(),
             self.var_qty.get(), self.var_status.get(),
             self.var_pid.get()))
        con.commit()
        con.close()
        self.show()
        messagebox.showinfo("Success", "Product Updated")

    def delete(self):
        con = sqlite3.connect("ims.db")
        cur = con.cursor()
        cur.execute("DELETE FROM product WHERE pid=?", (self.var_pid.get(),))
        con.commit()
        con.close()
        self.show()
        self.clear()
        messagebox.showinfo("Success", "Product Deleted")

    def clear(self):
        self.var_pid.set("")
        self.var_category.set("")
        self.var_supplier.set("")
        self.var_name.set("")
        self.var_price.set("")
        self.var_qty.set("")
        self.var_status.set("Active")

    def search(self):
        con = sqlite3.connect("ims.db")
        cur = con.cursor()
        query = "SELECT * FROM product WHERE " + self.var_searchby.get() + " LIKE ?"
        cur.execute(query, ('%' + self.var_searchtxt.get() + '%',))
        rows = cur.fetchall()
        self.ProductTable.delete(*self.ProductTable.get_children())
        for row in rows:
            self.ProductTable.insert("", END, values=row)
        con.close()


if __name__ == "__main__":
    root = Tk()
    obj = productClass(root)
    root.mainloop()