from tkinter import *
from tkinter import ttk, messagebox
import sqlite3

class supplierClass:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1100x500+220+130")
        self.root.title("Inventory Management System | Developed By Amir Raza")
        self.root.config(bg="#f3f3f3")
        self.root.focus_force()

        # ================= VARIABLES =================
        self.var_invoice = StringVar()
        self.var_name = StringVar()
        self.var_contact = StringVar()
        self.var_searchtxt = StringVar()

        # ================= DATABASE =================
        self.create_table()

        # ================= TITLE =================
        title = Label(self.root, text="Supplier Details",
                      font=("goudy old style", 18, "bold"),
                      bg="#0f4d7d", fg="white")
        title.place(x=0, y=0, relwidth=1, height=50)

        # ================= LEFT FRAME =================
        lbl_invoice = Label(self.root, text="Invoice No.",
                            font=("goudy old style", 15),
                            bg="#f3f3f3")
        lbl_invoice.place(x=50, y=80)

        txt_invoice = Entry(self.root, textvariable=self.var_invoice,
                            font=("goudy old style", 15),
                            bg="lightyellow")
        txt_invoice.place(x=180, y=80, width=250)

        lbl_name = Label(self.root, text="Name",
                         font=("goudy old style", 15),
                         bg="#f3f3f3")
        lbl_name.place(x=50, y=130)

        txt_name = Entry(self.root, textvariable=self.var_name,
                         font=("goudy old style", 15),
                         bg="lightyellow")
        txt_name.place(x=180, y=130, width=250)

        lbl_contact = Label(self.root, text="Contact",
                            font=("goudy old style", 15),
                            bg="#f3f3f3")
        lbl_contact.place(x=50, y=180)

        txt_contact = Entry(self.root, textvariable=self.var_contact,
                            font=("goudy old style", 15),
                            bg="lightyellow")
        txt_contact.place(x=180, y=180, width=250)

        lbl_desc = Label(self.root, text="Description",
                         font=("goudy old style", 15),
                         bg="#f3f3f3")
        lbl_desc.place(x=50, y=230)

        self.txt_desc = Text(self.root,
                             font=("goudy old style", 15),
                             bg="lightyellow")
        self.txt_desc.place(x=180, y=230, width=300, height=100)

        # ================= BUTTONS =================
        btn_save = Button(self.root, text="Save", command=self.add,
                          font=("goudy old style", 15),
                          bg="#2196f3", fg="white", cursor="hand2")
        btn_save.place(x=180, y=360, width=100, height=30)

        btn_update = Button(self.root, text="Update", command=self.update,
                            font=("goudy old style", 15),
                            bg="#4caf50", fg="white", cursor="hand2")
        btn_update.place(x=290, y=360, width=100, height=30)

        btn_delete = Button(self.root, text="Delete", command=self.delete,
                            font=("goudy old style", 15),
                            bg="#f44336", fg="white", cursor="hand2")
        btn_delete.place(x=400, y=360, width=100, height=30)

        btn_clear = Button(self.root, text="Clear", command=self.clear,
                           font=("goudy old style", 15),
                           bg="#607d8b", fg="white", cursor="hand2")
        btn_clear.place(x=510, y=360, width=100, height=30)

        # ================= SEARCH =================
        lbl_search = Label(self.root, text="Invoice No.",
                           font=("goudy old style", 15),
                           bg="#f3f3f3")
        lbl_search.place(x=650, y=80)

        txt_search = Entry(self.root, textvariable=self.var_searchtxt,
                           font=("goudy old style", 15),
                           bg="lightyellow")
        txt_search.place(x=780, y=80, width=180)

        btn_search = Button(self.root, text="Search", command=self.search,
                            font=("goudy old style", 15),
                            bg="#29AA49", fg="white", cursor="hand2")
        btn_search.place(x=970, y=78, width=100, height=30)

        # ================= TABLE =================
        sup_frame = Frame(self.root, bd=3, relief=RIDGE)
        sup_frame.place(x=600, y=130, width=480, height=300)

        scrollx = Scrollbar(sup_frame, orient=HORIZONTAL)
        scrolly = Scrollbar(sup_frame, orient=VERTICAL)

        self.SupplierTable = ttk.Treeview(
            sup_frame,
            columns=("invoice", "name", "contact", "desc"),
            xscrollcommand=scrollx.set,
            yscrollcommand=scrolly.set
        )

        scrollx.pack(side=BOTTOM, fill=X)
        scrolly.pack(side=RIGHT, fill=Y)
        scrollx.config(command=self.SupplierTable.xview)
        scrolly.config(command=self.SupplierTable.yview)

        self.SupplierTable.heading("invoice", text="Invoice No.")
        self.SupplierTable.heading("name", text="Name")
        self.SupplierTable.heading("contact", text="Contact")
        self.SupplierTable.heading("desc", text="Description")

        self.SupplierTable["show"] = "headings"

        self.SupplierTable.column("invoice", width=100)
        self.SupplierTable.column("name", width=120)
        self.SupplierTable.column("contact", width=100)
        self.SupplierTable.column("desc", width=150)

        self.SupplierTable.pack(fill=BOTH, expand=1)
        self.SupplierTable.bind("<ButtonRelease-1>", self.get_data)

        self.show()

    # ================= DATABASE =================
    def create_table(self):
        con = sqlite3.connect("ims.db")
        cur = con.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS supplier(
                invoice TEXT PRIMARY KEY,
                name TEXT,
                contact TEXT,
                description TEXT
            )
        """)
        con.commit()
        con.close()

    # ================= CRUD =================
    def add(self):
        if self.var_invoice.get() == "":
            messagebox.showerror("Error", "Invoice No required", parent=self.root)
            return
        con = sqlite3.connect("ims.db")
        cur = con.cursor()
        try:
            cur.execute("INSERT INTO supplier VALUES (?,?,?,?)", (
                self.var_invoice.get(),
                self.var_name.get(),
                self.var_contact.get(),
                self.txt_desc.get("1.0", END).strip()
            ))
            con.commit()
            messagebox.showinfo("Success", "Supplier Added", parent=self.root)
            self.show()
        except:
            messagebox.showerror("Error", "Invoice already exists", parent=self.root)
        con.close()

    def show(self):
        con = sqlite3.connect("ims.db")
        cur = con.cursor()
        cur.execute("SELECT * FROM supplier")
        rows = cur.fetchall()
        self.SupplierTable.delete(*self.SupplierTable.get_children())
        for row in rows:
            self.SupplierTable.insert("", END, values=row)
        con.close()

    def get_data(self, ev):
        row = self.SupplierTable.item(self.SupplierTable.focus())["values"]
        self.var_invoice.set(row[0])
        self.var_name.set(row[1])
        self.var_contact.set(row[2])
        self.txt_desc.delete("1.0", END)
        self.txt_desc.insert(END, row[3])

    def update(self):
        con = sqlite3.connect("ims.db")
        cur = con.cursor()
        cur.execute("""
            UPDATE supplier SET
            name=?, contact=?, description=?
            WHERE invoice=?
        """, (
            self.var_name.get(),
            self.var_contact.get(),
            self.txt_desc.get("1.0", END).strip(),
            self.var_invoice.get()
        ))
        con.commit()
        con.close()
        self.show()
        messagebox.showinfo("Success", "Supplier Updated", parent=self.root)

    def delete(self):
        con = sqlite3.connect("ims.db")
        cur = con.cursor()
        cur.execute("DELETE FROM supplier WHERE invoice=?", (self.var_invoice.get(),))
        con.commit()
        con.close()
        self.show()
        self.clear()

    def clear(self):
        self.var_invoice.set("")
        self.var_name.set("")
        self.var_contact.set("")
        self.txt_desc.delete("1.0", END)

    def search(self):
        con = sqlite3.connect("ims.db")
        cur = con.cursor()
        cur.execute("SELECT * FROM supplier WHERE invoice LIKE ?", ('%' + self.var_searchtxt.get() + '%',))
        rows = cur.fetchall()
        self.SupplierTable.delete(*self.SupplierTable.get_children())
        for row in rows:
            self.SupplierTable.insert("", END, values=row)
        con.close()


if __name__ == "__main__":
    root = Tk()
    obj = supplierClass(root)
    root.mainloop()