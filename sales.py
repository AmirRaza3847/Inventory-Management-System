from tkinter import *
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import os

class salesClass:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1100x550+220+130")
        self.root.title("Inventory Management System | Developed By Amir Raza")
        self.root.config(bg="white")
        self.root.focus_force()

        self.var_invoice = StringVar()

        # ================= TITLE =================
        title = Label(
            self.root,
            text="View Customer Bills",
            font=("goudy old style", 25, "bold"),
            bg="#184a45",
            fg="white"
        )
        title.place(x=0, y=0, relwidth=1, height=50)

        # ================= SEARCH =================
        lbl_invoice = Label(self.root, text="Invoice No.", font=("goudy old style", 15), bg="white")
        lbl_invoice.place(x=20, y=70)

        txt_invoice = Entry(self.root, textvariable=self.var_invoice,
                            font=("goudy old style", 15), bg="lightyellow")
        txt_invoice.place(x=140, y=70, width=200)

        btn_search = Button(self.root, text="Search", command=self.search_bill,
                            font=("goudy old style", 15),
                            bg="#2196f3", fg="white", cursor="hand2")
        btn_search.place(x=360, y=68, width=100, height=32)

        btn_clear = Button(self.root, text="Clear", command=self.clear,
                           font=("goudy old style", 15),
                           bg="#9e9e9e", fg="white", cursor="hand2")
        btn_clear.place(x=480, y=68, width=100, height=32)

        # ================= BILL LIST =================
        bill_frame = Frame(self.root, bd=3, relief=RIDGE)
        bill_frame.place(x=20, y=120, width=220, height=380)

        lbl_list = Label(bill_frame, text="Bills",
                         font=("goudy old style", 15, "bold"),
                         bg="#ffa500", fg="white")
        lbl_list.pack(fill=X)

        scroll_y = Scrollbar(bill_frame, orient=VERTICAL)
        self.bill_list = Listbox(
            bill_frame,
            font=("goudy old style", 12),
            yscrollcommand=scroll_y.set
        )
        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_y.config(command=self.bill_list.yview)
        self.bill_list.pack(fill=BOTH, expand=1)

        self.bill_list.bind("<<ListboxSelect>>", self.show_bill)

        # ================= BILL AREA =================
        bill_area = Frame(self.root, bd=3, relief=RIDGE)
        bill_area.place(x=260, y=120, width=420, height=380)

        lbl_bill = Label(bill_area, text="Customer Bill Area",
                         font=("goudy old style", 15, "bold"),
                         bg="#ffa500", fg="white")
        lbl_bill.pack(fill=X)

        scroll_y2 = Scrollbar(bill_area, orient=VERTICAL)
        self.txt_bill = Text(
            bill_area,
            font=("goudy old style", 12),
            bg="#fffacd",
            yscrollcommand=scroll_y2.set
        )
        scroll_y2.pack(side=RIGHT, fill=Y)
        scroll_y2.config(command=self.txt_bill.yview)
        self.txt_bill.pack(fill=BOTH, expand=1)

        # ================= (IMAGE PLACE) =================
        self.bill_photo=Image.open("images/store.jpg")
        self.bill_photo=self.bill_photo.resize((400,250),Image.Resampling.LANCZOS)
        self.bill_photo=ImageTk.PhotoImage(self.bill_photo)
        lbl_image=Label(self.root,image=self.bill_photo)
        lbl_image.place(x=690,y=140)

        self.load_bills()

    # ================= FUNCTIONS =================
    def load_bills(self):
        self.bill_list.delete(0, END)
        if not os.path.exists("bills"):
            os.mkdir("bills")

        for file in os.listdir("bills"):
            if file.endswith(".txt"):
                self.bill_list.insert(END, file)

    def show_bill(self, event):
        self.txt_bill.delete("1.0", END)
        selected = self.bill_list.curselection()
        if selected:
            file_name = self.bill_list.get(selected[0])
            with open(f"bills/{file_name}", "r") as f:
                self.txt_bill.insert(END, f.read())

    def search_bill(self):
        invoice = self.var_invoice.get().strip()
        if invoice == "":
            messagebox.showerror("Error", "Invoice No required", parent=self.root)
            return

        file_path = f"bills/{invoice}.txt"
        if os.path.exists(file_path):
            self.txt_bill.delete("1.0", END)
            with open(file_path, "r") as f:
                self.txt_bill.insert(END, f.read())
        else:
            messagebox.showerror("Error", "Bill not found", parent=self.root)

    def clear(self):
        self.var_invoice.set("")
        self.txt_bill.delete("1.0", END)
        self.load_bills()


if __name__ == "__main__":
    root = Tk()
    app = salesClass(root)
    root.mainloop()