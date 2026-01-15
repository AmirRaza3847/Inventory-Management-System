from tkinter import*
from PIL import Image,ImageTk #pip install pillow
from employee import employeeClass
from supplier import supplierClass 
from category import CategoryClass
from product import productClass
from sales import salesClass
from billing import BillClass
from datetime import datetime

class IMS:
    def  __init__(self,root):
        self.root=root
        self.root.geometry("1350x700+0+0")
        self.root.title("Inventory Management System | Developed By Amir Raza")
        self.root.config(bg="white")

        #===title===
        img = Image.open("Images/imagesr.png")
        img = img.resize((50, 50)) 
        self.icon_title = ImageTk.PhotoImage(img)
        title=Label(
            self.root,
            text="Login Inventory Management System",
            image=self.icon_title,
            compound=LEFT,
            font=("times new roman",40,"bold"),
            bg="#010c48",
            fg="white",
            anchor="w",
            padx=20
        ).place(x=0,y=0,relwidth=1,height=70)

        #===btn_logout===
        btn_logout=Button(
            self.root,
            text="logout",
            font=("times new roman",15,"bold"),
            bg="yellow",
            cursor="hand2"
        ).place(x=1150,y=10,height=50,width=150)

        #================ CLOCK =================
        self.lbl_clock = Label(
            self.root,
            font=("times new roman", 15, "bold"),
            bg="#4d636d",
            fg="white"
        )
        self.lbl_clock.place(x=0, y=70, relwidth=1, height=30)
        self.update_clock()
        #========================================

        #===Left Menu===
        self.MenuLogo=Image.open("images/menu.png")
        self.MenuLogo=self.MenuLogo.resize((200,200),Image.Resampling.LANCZOS)
        self.MenuLogo=ImageTk.PhotoImage(self.MenuLogo)
        
        LeftMenu=Frame(self.root,bd=2,relief=RIDGE,bg="white")
        LeftMenu.place(x=0,y=102,width=200,height=565)

        lbl_menulogo = Label(LeftMenu, image=self.MenuLogo)
        lbl_menulogo.pack(side=TOP,fill=X)

        self.icon_side = PhotoImage(file="Images/side.png")
        self.icon_side = self.icon_side.subsample(8,8) 

        lbl_Menu=Label(
            LeftMenu,
            text="Menu",
            font=("times new roman",20),
            bg="#009688"
        ).pack(side=TOP,fill=X)

        btn_employee=Button(
            LeftMenu,
            text="Employee",
            command=self.employee,
            image=self.icon_side,
            compound=LEFT,
            padx=5,
            anchor="w",
            font=("times new roman",20,"bold"),
            bg="white",
            bd=3,
            cursor="hand2"
        ).pack(side=TOP,fill=X)

        btn_supplier=Button(
            LeftMenu,
            text="Supplier",
            command=self.supplier,
            image=self.icon_side,
            compound=LEFT,
            padx=5,
            anchor="w",
            font=("times new roman",20,"bold"),
            bg="white",
            bd=3,
            cursor="hand2"
        ).pack(side=TOP,fill=X)

        btn_category=Button(
            LeftMenu,
            text="Category",
            command=self.category,
            image=self.icon_side,
            compound=LEFT,
            padx=5,
            anchor="w",
            font=("times new roman",20,"bold"),
            bg="white",
            bd=3,
            cursor="hand2"
        ).pack(side=TOP,fill=X)

        btn_product=Button(
            LeftMenu,
            text="Products",
            command=self.product,
            image=self.icon_side,
            compound=LEFT,
            padx=5,
            anchor="w",
            font=("times new roman",20,"bold"),
            bg="white",
            bd=3,
            cursor="hand2"
        ).pack(side=TOP,fill=X)

        btn_sales=Button(
            LeftMenu,
            text="Sales",
            command=self.sales,
            image=self.icon_side,
            compound=LEFT,
            padx=5,
            anchor="w",
            font=("times new roman",20,"bold"),
            bg="white",
            bd=3,
            cursor="hand2"
        ).pack(side=TOP,fill=X)

        btn_bill=Button(
            LeftMenu,
            text="Bill",
            command=self.billing,
            image=self.icon_side,
            compound=LEFT,
            padx=5,
            anchor="w",
            font=("times new roman",20,"bold"),
            bg="white",
            bd=3,
            cursor="hand2"
        ).pack(side=TOP,fill=X)

        #===Content===
        self.lbl_employee=Label(
            self.root,
            text="Total Employee\n[ 5 ]",
            bd=5,
            relief=RIDGE,
            bg="#33bbf9",
            fg="white",
            font=("goudy old style",20,"bold")
        )
        self.lbl_employee.place(x=300,y=120,height=150,width=300)

        self.lbl_supplier=Label(
            self.root,
            text="Total Supplier\n[ 3 ]",
            bd=5,
            relief=RIDGE,
            bg="#ff2722",
            fg="white",
            font=("goudy old style",20,"bold")
        )
        self.lbl_supplier.place(x=650,y=120,height=150,width=300)
 
        self.lbl_catogery=Label(
            self.root,
            text="Total Catogery\n[ 4 ]",
            bd=5,
            relief=RIDGE,
            bg="#009688",
            fg="white",
            font=("goudy old style",20,"bold")
        )
        self.lbl_catogery.place(x=1000,y=120,height=150,width=300)

        self.lbl_product=Label(
            self.root,
            text=" Total Product\n[ 6 ]",
            bd=5,
            relief=RIDGE,
            bg="#607d8b",
            fg="white",
            font=("goudy old style",20,"bold")
        )
        self.lbl_product.place(x=300,y=300,height=150,width=300)

        self.lbl_sales=Label(
            self.root,
            text="Total Sales\n[ 3 ]",
            bd=5,
            relief=RIDGE,
            bg="#ffc107",
            fg="white",
            font=("goudy old style",20,"bold")
        )
        self.lbl_sales.place(x=650,y=300,height=150,width=300)

        #===footer===
        lbl_footer = Label(
            self.root,
            text=r"IMS-Inventory Management System | Developed By Amir Raza Amrana Sial\For any Technical Issue Contact:+923216303847",
            font=("times new roman",12,"bold"),
            bg="#4d636d",
            fg="white"
        ).pack(side=BOTTOM, fill=X)

    #============= CLOCK FUNCTION =============
    def update_clock(self):
        now = datetime.now()
        date = now.strftime("%d-%m-%Y")
        time = now.strftime("%H:%M:%S")
        self.lbl_clock.config(
            text=f" Inventory Management System\t\t Date: {date}\t\t Time: {time}"
        )
        self.lbl_clock.after(1000, self.update_clock)
    #==========================================

    def employee(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=employeeClass(self.new_win)

    def supplier(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=supplierClass(self.new_win)

    def category(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=CategoryClass(self.new_win)

    def product(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=productClass(self.new_win)

    def sales(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=salesClass(self.new_win)

    def billing(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=BillClass(self.new_win)


if __name__=="__main__": 
    root=Tk()
    obj=IMS(root)
    root.mainloop()