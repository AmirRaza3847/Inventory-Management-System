from tkinter import *
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import sqlite3
import time
from datetime import datetime

class BillClass:
    def __init__(self, root):
        self.root = root
        self.cart_list=[]
        self.root.geometry("1350x700+0+0")
        self.root.title("Inventory Management System | Developed By Amir Raza")
        self.root.config(bg="white")
        
        # ================= TITLE =================
        img = Image.open("Images/imagesr.png")
        img = img.resize((50, 50))
        self.icon_title = ImageTk.PhotoImage(img)

        Label(
            self.root,
            text=" Inventory Management System",
            image=self.icon_title,
            compound=LEFT,
            font=("times new roman", 40, "bold"),
            bg="#010c48",
            fg="white",
            anchor="w",
            padx=20
        ).place(x=0, y=0, relwidth=1, height=70)

        Button(
            self.root,
            text="Logout",
            font=("times new roman", 15, "bold"),
            bg="yellow",
            cursor="hand2"
        ).place(x=1150, y=10, height=50, width=150)

        self.lbl_clock = Label(
            self.root,
            text="Welcome Inventory Management System\t\t Date: DD-MM-YYYY\t\t Time: HH:MM:SS",
            font=("times new roman", 15, "bold"),
            bg="#4d636d",
            fg="white"
        )
        self.lbl_clock.place(x=0, y=70, relwidth=1, height=30)
        self.update_clock()

        # ================= VARIABLES =================
        self.var_cname = StringVar()
        self.var_contact = StringVar()
        self.var_search = StringVar()

        # ================= PRODUCT FRAME =================
        ProductFrame1 = Frame(self.root, bd=4, relief=RIDGE, bg="white")
        ProductFrame1.place(x=6, y=110, width=410, height=550)

        Label(ProductFrame1, text="All Products",
              font=("goudy old style", 20, "bold"),
              bg="#262626", fg="white").pack(side=TOP, fill=X)

        ProductFrame2 = Frame(ProductFrame1, bd=2, relief=RIDGE, bg="white")
        ProductFrame2.place(x=2, y=42, width=398, height=90)

        Label(ProductFrame2, text="Search Product | By Name",
              font=("goudy old style", 15, "bold"),
              bg="white", fg="green").place(x=5, y=5)

        Label(ProductFrame2, text="Product Name",
              font=("goudy old style", 15, "bold"),
              bg="white").place(x=5, y=45)

        Entry(ProductFrame2, textvariable=self.var_search,
              font=("goudy old style", 15),
              bg="lightyellow").place(x=140, y=47, width=140)

        Button(ProductFrame2, text="Search",command=self.search,
               font=("goudy old style", 14),
               bg="#2196f3", fg="white").place(x=285, y=47, width=100, height=27)

        Button(ProductFrame2, text="Show All",command=self.show,
               font=("goudy old style", 14),
               bg="#083531", fg="white").place(x=285, y=10, width=100, height=25)

        ProductFrame3 = Frame(ProductFrame1, bd=3, relief=RIDGE)
        ProductFrame3.place(x=2, y=140, width=398, height=375)

        scrolly = Scrollbar(ProductFrame3, orient=VERTICAL)
        scrollx = Scrollbar(ProductFrame3, orient=HORIZONTAL)

        self.product_Table = ttk.Treeview(
            ProductFrame3,
            columns=("pid", "name", "price", "qty", "status"),
            yscrollcommand=scrolly.set,
            xscrollcommand=scrollx.set
        )

        scrollx.pack(side=BOTTOM, fill=X)
        scrolly.pack(side=RIGHT, fill=Y)
        scrollx.config(command=self.product_Table.xview)
        scrolly.config(command=self.product_Table.yview)

        for col, txt, w in [
            ("pid", "PID", 60),
            ("name", "Name", 100),
            ("price", "Price", 80),
            ("qty", "QTY", 60),
            ("status", "Status", 80)
        ]:
            self.product_Table.heading(col, text=txt)
            self.product_Table.column(col, width=w)

        self.product_Table["show"] = "headings"
        self.product_Table.pack(fill=BOTH, expand=1)
        self.product_Table.bind("<ButtonRelease-1>", self.get_data)

        Label(ProductFrame1,
              text="Note: Enter 0 Quantity to remove product from the cart",
              font=("goudy old style", 12),
              bg="white", fg="red", anchor="w").pack(side=BOTTOM, fill=X)

        # ================= CUSTOMER FRAME =================
        CustomerFrame = Frame(self.root, bd=4, relief=RIDGE, bg="white")
        CustomerFrame.place(x=420, y=110, width=530, height=80)

        Label(CustomerFrame, text="Customer Details",
              font=("goudy old style", 15),
              bg="lightgray").pack(side=TOP, fill=X)

        Label(CustomerFrame, text="Name",
              font=("goudy old style", 15),
              bg="white").place(x=5, y=40)

        Entry(CustomerFrame, textvariable=self.var_cname,
              font=("goudy old style", 13),
              bg="lightyellow").place(x=80, y=40, width=180)

        Label(CustomerFrame, text="Contact No",
              font=("goudy old style", 15),
              bg="white").place(x=270, y=40)

        Entry(CustomerFrame, textvariable=self.var_contact,
              font=("goudy old style", 13),
              bg="lightyellow").place(x=380, y=40, width=140)
        # ================= CAL / CART FRAME =================
        Cal_Cart_Frame = Frame(self.root, bd=2, relief=RIDGE, bg="white")
        Cal_Cart_Frame.place(x=420, y=190, width=530, height=360)

        # ================= CALCULATOR FRAME =================
        Cal_Frame = Frame(Cal_Cart_Frame, bd=2, relief=RIDGE, bg="white")
        Cal_Frame.place(x=5, y=10, width=268, height=340)

        self.var_cal_input = StringVar()

        Entry(Cal_Frame, textvariable=self.var_cal_input,
              font=("arial", 18, "bold"),
              bd=10, relief=GROOVE,
              justify=RIGHT).place(x=5, y=5, width=255, height=45)

        def cal_click(btn):
            if btn == "C":
                self.var_cal_input.set("")
            elif btn == "=":
                try:
                    self.var_cal_input.set(eval(self.var_cal_input.get()))
                except:
                    messagebox.showerror("Error", "Invalid Calculation")
                    self.var_cal_input.set("")
            else:
                self.var_cal_input.set(self.var_cal_input.get() + btn)

        btns = [
            ("7", 5, 60), ("8", 70, 60), ("9", 135, 60), ("/", 200, 60),
            ("4", 5, 115), ("5", 70, 115), ("6", 135, 115), ("*", 200, 115),
            ("1", 5, 170), ("2", 70, 170), ("3", 135, 170), ("-", 200, 170),
            ("0", 5, 225), ("C", 70, 225), ("=", 135, 225), ("+", 200, 225),
        ]

        for t, x, y in btns:
            bg = "#f0f0f0"
            fg = "black"
            if t == "=":
                bg, fg = "#4caf50", "white"
            elif t == "C":
                bg, fg = "#f44336", "white"

            Button(Cal_Frame, text=t, font=("arial", 14, "bold"),
                   bg=bg, fg=fg, cursor="hand2",
                   command=lambda v=t: cal_click(v)
                   ).place(x=x, y=y, width=60, height=45)

        # ================= CART FRAME =================
        Cart_Frame = Frame(Cal_Cart_Frame, bd=3, relief=RIDGE)
        Cart_Frame.place(x=280, y=8, width=245, height=342)

        self.cart_Title=Label(Cart_Frame, text="Cart \t Total Product: [0]",
              font=("goudy old style", 15),
              bg="lightgray")
        self.cart_Title.pack(side=TOP, fill=X)

        scrolly = Scrollbar(Cart_Frame, orient=VERTICAL)
        scrollx = Scrollbar(Cart_Frame, orient=HORIZONTAL)

        self.CartTable = ttk.Treeview(
            Cart_Frame,
            columns=("pid", "name", "price", "qty",),
            yscrollcommand=scrolly.set,
            xscrollcommand=scrollx.set
        )

        scrollx.pack(side=BOTTOM, fill=X)
        scrolly.pack(side=RIGHT, fill=Y)
        scrollx.config(command=self.CartTable.xview)
        scrolly.config(command=self.CartTable.yview)

        for col, txt, w in [
            ("pid", "PID", 40),
            ("name", "Name", 90),
            ("price", "Price", 90),
            ("qty", "QTY", 60),
        ]:
            self.CartTable.heading(col, text=txt)
            self.CartTable.column(col, width=w)

        self.CartTable["show"] = "headings"
        self.CartTable.pack(fill=BOTH, expand=1)

        # ================= ADD CART WIDGETS =================
        self.var_pid = StringVar()
        self.var_pname = StringVar()
        self.var_price = StringVar()
        self.var_qty = StringVar()
        self.var_stock = StringVar()

        Add_CartWidgetsFrame = Frame(self.root, bd=2, relief=RIDGE, bg="white")
        Add_CartWidgetsFrame.place(x=420, y=550, width=530, height=110)

        Label(Add_CartWidgetsFrame, text="Product Name",
              font=("times new roman", 15), bg="white").place(x=5, y=5)

        Entry(Add_CartWidgetsFrame, textvariable=self.var_pname,
              font=("times new roman", 15),
              bg="lightyellow", state="readonly").place(x=5, y=35, width=190, height=22)

        Label(Add_CartWidgetsFrame, text="Price per Qty",
              font=("times new roman", 15), bg="white").place(x=230, y=5)

        Entry(Add_CartWidgetsFrame, textvariable=self.var_price,
              font=("times new roman", 15),
              bg="lightyellow", state="readonly").place(x=230, y=35, width=150, height=22)

        Label(Add_CartWidgetsFrame, text="Quantity",
              font=("times new roman", 15), bg="white").place(x=390, y=5)

        Entry(Add_CartWidgetsFrame, textvariable=self.var_qty,
              font=("times new roman", 15),
              bg="lightyellow").place(x=390, y=35, width=120, height=22)

        self.lbl_inStock = Label(Add_CartWidgetsFrame,
                                 text="In Stock",
                                 font=("times new roman", 15),
                                 bg="white")
        self.lbl_inStock.place(x=5, y=70)

        Button(Add_CartWidgetsFrame, text="Clear",
               font=("times new roman", 15, "bold"),
               bg="lightgray", cursor="hand2").place(x=180, y=70, width=150, height=30)

        Button(Add_CartWidgetsFrame, text="ADD | Update Cart",command=self.add_update_cart, 
               font=("times new roman", 15, "bold"),
               bg="orange", cursor="hand2").place(x=340, y=70, width=180, height=30)
        # ================= BILLING AREA =================
        billFrame = Frame(self.root, bd=2, relief=RIDGE, bg="white")
        billFrame.place(x=953, y=110, width=395, height=410)

        Label(billFrame, text=" Customer Bill Area",
              font=("goudy old style", 20, "bold"),
              bg="red", fg="white").pack(side=TOP, fill=X)

        scrolly = Scrollbar(billFrame, orient=VERTICAL)
        scrolly.pack(side=RIGHT, fill=Y)

        self.txt_bill_area = Text(billFrame, yscrollcommand=scrolly.set)
        self.txt_bill_area.pack(fill=BOTH, expand=1)
        scrolly.config(command=self.txt_bill_area.yview)

        # ================= BILL BUTTONS =================
        billMenuFrame = Frame(self.root, bd=2, relief=RIDGE, bg="white")
        billMenuFrame.place(x=953, y=520, width=395, height=140)

        self.lbl_amount = Label(billMenuFrame, text="Bill Amount \n[0]",
                                 font=("goudy old style", 15, "bold"),
                                 bg="#3f51b5", fg="white")
        self.lbl_amount.place(x=2, y=5, width=120, height=70)

        self.lbl_discount = Label(billMenuFrame, text="Discount \n[5%]",
                                   font=("goudy old style", 15, "bold"),
                                   bg="#8bc34a", fg="white")
        self.lbl_discount.place(x=124, y=5, width=120, height=70)

        self.lbl_net_pay = Label(billMenuFrame, text="Net Pay\n[0]",
                                  font=("goudy old style", 15, "bold"),
                                  bg="#607d8b", fg="white")
        self.lbl_net_pay.place(x=246, y=5, width=160, height=70)

        Button(billMenuFrame, text="Print",
               font=("goudy old style", 15, "bold"),
               bg="#64CA10", fg="white",
               command=self.print_bill).place(x=2, y=80, width=120, height=50)

        Button(billMenuFrame, text="Clear All",
               font=("goudy old style", 15, "bold"),
               bg="#304947", fg="white",
               command=self.clear_all).place(x=124, y=80, width=120, height=50)

        Button(billMenuFrame, text="Generate/Save Bill",
               font=("goudy old style", 15, "bold"),
               bg="#009688", fg="white",
               command=self.generate_bill).place(x=246, y=80, width=160, height=50)

        #================ Footer =================
        footer = Label(self.root,
                       text="Inventory Management System | Developed by Amir Raza Sial\nFor Any technical issue Contact:+92xxxxxxxxxx",
                       font=("times new roman", 11),
                       bg="#4d636d", fg="white")
        footer.pack(side=BOTTOM, fill=X)

        # ================= INITIAL LOAD =================
        self.show()
        self.bill_top()  # now this is valid as method is inside class
        # ================= SHOW PRODUCTS =================
    def show(self):
        try:
            con = sqlite3.connect("ims.db")
            cur = con.cursor()
            cur.execute("SELECT pid,name,price,qty,status FROM product")
            rows = cur.fetchall()
            self.product_Table.delete(*self.product_Table.get_children())
            for row in rows:
                self.product_Table.insert("", END, values=row)
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)
        finally:
            con.close()

    # ================= SEARCH PRODUCT =================
    def search(self):
        try:
            con = sqlite3.connect("ims.db")
            cur = con.cursor()
            query = "SELECT pid,name,price,qty,status FROM product WHERE name LIKE ?"
            cur.execute(query, ('%' + self.var_search.get() + '%',))
            rows = cur.fetchall()
            self.product_Table.delete(*self.product_Table.get_children())
            for row in rows:
                self.product_Table.insert("", END, values=row)
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)
        finally:
            con.close()

    # ================= GET DATA FROM PRODUCT TABLE =================
    def get_data(self, ev):
        try:
            f = self.product_Table.focus()
            content = self.product_Table.item(f)
            row = content["values"]
            self.var_pid.set(row[0])
            self.var_pname.set(row[1])
            self.var_price.set(row[2])
            self.lbl_inStock.config(text=f"In Stock [{row[3]}]")
            self.var_stock.set(row[3])
            self.var_qty.set("1")
        except IndexError:
            pass

    # ================= ADD / UPDATE CART =================
    def add_update_cart(self):
        if self.var_pid.get() == "":
            messagebox.showerror("Error", "Please select product from the list", parent=self.root)
            return
        if self.var_qty.get() == "":
            messagebox.showerror("Error", "Quantity is Required", parent=self.root)
            return
        elif int(self.var_qty.get()) > int(self.var_stock.get()):
            messagebox.showerror("Error", " Invalid Quantity ", parent=self.root)
            return
        
        price_cal = float(self.var_price.get())
        cart_data = [self.var_pid.get(), self.var_pname.get(), price_cal, self.var_qty.get(), self.var_stock.get()]

        # ====== Update Cart =======
        present = "no"
        index_ = 0
        for row in self.cart_list:
            if self.var_pid.get() == row[0]:
                present = 'yes'
                break
            index_ += 1

        if present == 'yes':
            op = messagebox.askyesno('Confirm',
                                    "Product already present\nDo you want to update / Remove From the Cart List?",
                                    parent=self.root)
            if op:
                if self.var_qty.get() == "0":
                    self.cart_list.pop(index_)
                else:
                    self.cart_list[index_][3] = self.var_qty.get()
        else:
            self.cart_list.append(cart_data)

        self.show_cart()
        self.bill_updates()

    # ================= SHOW CART =================
    def show_cart(self):
        try:
            self.CartTable.delete(*self.CartTable.get_children())
            for row in self.cart_list:
                self.CartTable.insert("", END, values=row)
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)

    # ================= BILL UPDATES =================
    def bill_updates(self):
        bill_amnt = 0
        for row in self.cart_list:
            bill_amnt += (float(row[2]) * int(row[3]))
        net_pay = bill_amnt - ((bill_amnt * 5) / 100)

        self.lbl_amount.config(text=f'Bill Amount\n{bill_amnt:.2f}')
        self.lbl_net_pay.config(text=f'Net Pay\n{net_pay:.2f}')
        self.cart_Title.config(text=f"Cart \t Total Product: [{len(self.cart_list)}]")

        #===== Clock Funtion============

    def update_clock(self):
        now = datetime.now()
        date = now.strftime("%d-%m-%Y")
        time = now.strftime("%H:%M:%S")
        self.lbl_clock.config(
            text=f" Inventory Management System\t\t Date: {date}\t\t Time: {time}"
        )
        self.lbl_clock.after(1000, self.update_clock)
        # ================= BILL TOP =================
    def bill_top(self):
        invoice = int(time.strftime("%H%M%S")) + int(time.strftime("%d%m%Y"))
        bill_top_temp = f'''
\t\t IMS-Inventory Amir Raza 
\t\t Phone No.+93216303847 , jhang-125001
Customer Name: {self.var_cname.get()}
Ph no.: {self.var_contact.get()}
Bill No. {invoice}\t\t\tDate: {time.strftime("%d/%m/%Y")}
{'='*47}
Product Name\t\tQTY\tPrice
{'='*47}
'''
        self.txt_bill_area.delete('1.0', END)
        self.txt_bill_area.insert('1.0', bill_top_temp)

    # ================= BILL MIDDLE =================
    def bill_middle(self):
        for row in self.cart_list:
            pname = row[1]
            qty = row[3]
            price = float(row[2]) * int(qty)
            self.txt_bill_area.insert(END, f'{pname}\t\t{qty}\t{price}\n')

    # ================= BILL BOTTOM =================
    def bill_bottom(self):
        bill_amnt = 0
        for row in self.cart_list:
            bill_amnt += float(row[2]) * int(row[3])
        discount = (bill_amnt * 5) / 100
        net_pay = bill_amnt - discount

        self.txt_bill_area.insert(END, f"\n{'='*47}\n")
        self.txt_bill_area.insert(END, f"Bill Amount: {bill_amnt:.2f}\n")
        self.txt_bill_area.insert(END, f"Discount 5%: {discount:.2f}\n")
        self.txt_bill_area.insert(END, f"Net Pay: {net_pay:.2f}\n")
        self.txt_bill_area.insert(END, f"{'='*47}\n")
        self.txt_bill_area.insert(END, "\tThank you for shopping with us!\n")

    # ================= GENERATE BILL =================
    def generate_bill(self):
        if self.var_cname.get() == '' or self.var_contact.get() == '':
            messagebox.showerror("Error", "Customer Details are required", parent=self.root)
        elif len(self.cart_list) == 0:
            messagebox.showerror("Error", "Please add products to the cart!!!", parent=self.root)
        else:
            self.bill_top()
            self.bill_middle()
            self.bill_bottom()

    # ================= PRINT BILL =================
    def print_bill(self):
        bill_data = self.txt_bill_area.get('1.0', END)
        if bill_data.strip() == "":
            messagebox.showerror("Error", "No bill to print", parent=self.root)
            return
        try:
            filename = f'bill_{int(time.time())}.txt'
            with open(filename, 'w') as f:
                f.write(bill_data)
            messagebox.showinfo("Saved", f"Bill saved as {filename}", parent=self.root)
        except Exception as ex:
            messagebox.showerror("Error", f"Error saving bill: {str(ex)}", parent=self.root)

    # ================= CLEAR ALL =================
    def clear_all(self):
        self.var_cname.set("")
        self.var_contact.set("")
        self.cart_list.clear()
        self.show_cart()
        self.txt_bill_area.delete('1.0', END)
        self.lbl_amount.config(text="Bill Amount\n[0]")
        self.lbl_net_pay.config(text="Net Pay\n[0]")
        self.cart_Title.config(text="Cart \t Total Product: [0]")
if __name__ == "__main__":
    root = Tk()
    obj = BillClass(root)
    root.mainloop()