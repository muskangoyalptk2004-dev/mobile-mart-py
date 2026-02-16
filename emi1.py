from tkinter import *
import ttkbootstrap as tb
from tkinter import messagebox
import connection
from PIL import Image, ImageTk
# from emi1 import view
# import view


def view():
    view = Toplevel()
    view.geometry(('1000x400'))
    view.title('productemi')
    
    def populatetable():
            tree.delete(*tree.get_children())
            r = 'select * from product_emi'
            result=connection.cur.execute(r)
            for row in result:
                tree.insert('',END,iid=row[0],values=(row[0],row[1],row[2],row[3],row[4],row[5],row[6],row[7],row[8]))
    
    treeframe = Frame(view,height=400,width=900)
    treeframe.pack(pady=30,fill='x')
    cols = ('id','Name', 'price', 'downpayment', 'emiduration', 'interest', 'description', 'emimonth',' totalpayable')
    tree = tb.Treeview(treeframe,column=cols,show='headings',height=15,bootstyle='primary')
    for col in cols:
        tree.heading(col,text=col)
        tree.column(col,width=100,anchor='center')
    tree.pack(pady=10,fill='x',padx=20)
    vscroll = tb.Scrollbar(treeframe,orient='vertical',command=tree.yview)
    vscroll.pack(side='right',fill='y')
    tree.configure(yscrollcommand=vscroll.set)
    populatetable()
    
    


def view_cus():
    view1 = Toplevel()
    view1.geometry(('1000x400'))
    view1.title('productemi')
    
    def populatetable():
            tree.delete(*tree.get_children())
            r = 'SELECT cusname, dob, aadhar, pan, number FROM cus_emi'
            result=connection.cur.execute(r)
            for row in result:
                tree.insert('',END,iid=row[0],values=(row[0],row[1],row[2],row[3],row[4],row[5]))
    
    treeframe1 = Frame(view1,height=400,width=900)
    treeframe1.pack(pady=30,fill='x')
    cols = ('cusname','dob', 'aadhar', 'pan', 'number')
    tree = tb.Treeview(treeframe1,column=cols,show='headings',height=15,bootstyle='info')
    for col in cols:
        tree.heading(col,text=col)
        tree.column(col,width=100,anchor='center')
    tree.pack(pady=10,fill='x',padx=20)
    vscroll = tb.Scrollbar(treeframe1,orient='vertical',command=tree.yview)
    vscroll.pack(side='right',fill='y')
    tree.configure(yscrollcommand=vscroll.set)
        
    populatetable()
    


def finwin():
# ----------------------- Main Window -----------------------
    fin = Toplevel()
    fin.state('zoomed')
    fin.title('Finance EMI Calculator')
    fin.config(bg='seashell3')

    
    # ----------------------- Title -----------------------
    mob_title = tb.Label(fin, text='Mobile EMI Calculator', bootstyle='cosmo',
                        relief='raised', width=20, font=('Arial', 25, 'italic', 'bold'))
    mob_title.place(x=70, y=5)

    def calculate_emi():
        try:
            P = float(mob_price_entry.get()) - float(mob_dpay_entry.get())  # principal
            R = float(mob_rate_entry.get()) / (12 * 100)  # monthly interest
            N = int(mob_duration_entry.get())  # number of months

            emi = (P * R * (1 + R)**N) / ((1 + R)**N - 1)
            total = emi * N

            emi_month_entry.delete(0, END)
            emi_month_entry.insert(0, f"{emi:.2f}")

            emi_total_entry.delete(0, END)
            emi_total_entry.insert(0, f"{total:.2f}")

        except Exception as e:
            messagebox.showerror("Input Error", f"Invalid input: {e}")


    def clear_all():
        for entry in [mob_name_entry, mob_price_entry, mob_dpay_entry, mob_duration_entry,
                    mob_rate_entry, mob_des_entry, emi_month_entry, emi_total_entry,
                    cus_name_entry, cus_dob_entry, cus_adhar_entry, cus_pan_entry, cus_num_entry]:
            entry.delete(0, END)



    # ----------------------- Product Frame -----------------------
    mob_frame = LabelFrame(fin, text=' Product details', bg='blue',fg='lightblue', width=500, height=370)
    mob_frame.place(x=10, y=50)

    # Product Labels & Entries
    tb.Label(mob_frame, text='Model Name    :', width=17, font=('Arial', 15, 'bold'), bootstyle='cosmo').place(x=20, y=30)
    mob_name_entry = Entry(mob_frame, font=('Arial', 15))
    mob_name_entry.place(x=180, y=30)

    tb.Label(mob_frame, text='Mobile Price            :', width=17, font=('Arial', 15, 'bold'), bootstyle='cosmo').place(x=20, y=80)
    mob_price_entry = Entry(mob_frame, font=('Arial', 15))
    mob_price_entry.place(x=180, y=80)

    tb.Label(mob_frame, text='Downpayment :', width=17, font=('Arial', 15, 'bold'), bootstyle='cosmo').place(x=20, y=130)
    mob_dpay_entry = Entry(mob_frame, font=('Arial', 15))
    mob_dpay_entry.place(x=180, y=130)

    tb.Label(mob_frame, text='EMI Duration :', width=17, font=('Arial', 15, 'bold'), bootstyle='cosmo').place(x=20, y=180)
    mob_duration_entry = Entry(mob_frame, font=('Arial', 15))
    mob_duration_entry.place(x=180, y=180)

    tb.Label(mob_frame, text='Interest rate  :', width=17, font=('Arial', 15, 'bold'), bootstyle='cosmo').place(x=20, y=230)
    mob_rate_entry = Entry(mob_frame, font=('Arial', 15))
    mob_rate_entry.place(x=180, y=230)

    tb.Label(mob_frame, text='Description   :', width=17, font=('Arial', 15, 'bold'), bootstyle='cosmo').place(x=20, y=280)
    mob_des_entry = Entry(mob_frame, font=('Arial', 15))
    mob_des_entry.place(x=180, y=280)

    tb.Label(mob_frame, text='                 EMI RESULT ', relief='raised',
            width=30, font=('Arial', 15, 'bold'), bootstyle='cosmo').place(x=10, y=320)

    # ----------------------- EMI Frame -----------------------
    EMI_frame = LabelFrame(fin, text='EMI Details', bg='grey', width=500, height=100)
    EMI_frame.place(x=10, y=450)

    tb.Label(EMI_frame, text='EMI/Month       :', width=17, font=('Arial', 15, 'bold'), bootstyle='cosmo').place(x=20, y=10)
    emi_month_entry = Entry(EMI_frame, font=('Arial', 15))
    emi_month_entry.place(x=190, y=10)

    tb.Label(EMI_frame, text='Total Payable  :', width=17, font=('Arial', 15, 'bold'), bootstyle='cosmo').place(x=20, y=50)
    emi_total_entry = Entry(EMI_frame, font=('Arial', 15))
    emi_total_entry.place(x=190, y=50)

    def submit_product_data():
        data = (mob_name_entry.get(),mob_price_entry.get(),mob_dpay_entry.get(),mob_duration_entry.get(),mob_rate_entry.get(),mob_des_entry.get(),emi_month_entry.get(),emi_total_entry.get())

        try:
            connection.cur.execute('INSERT INTO product_emi(Name, price, downpayment, emiduration, interest, description, emimonth, totalpayable) VALUES (?, ?, ?, ?,?,?,?, ?)', data)
            connection.con.commit()
                
            messagebox.showinfo('Success', 'Added to productemi',parent=fin)
                
        except Exception as e:
            print(e)
            messagebox.showerror('Error', 'Error in productemi insertion',parent=fin)


    # ----------------------- Customer Frame -----------------------
    cus_title = tb.Label(fin, text='     Customer Details', bootstyle='cosmo',
                        relief='raised', width=20, font=('Arial', 25, 'italic', 'bold'))
    cus_title.place(x=580, y=5)

    cus_frame = LabelFrame(fin, text='Customer Details', bg='grey', width=600, height=300)
    cus_frame.place(x=570, y=60)

    tb.Label(cus_frame, text='Customer Name        :', width=25, font=('Arial', 15, 'bold'), bootstyle='cosmo').place(x=20, y=30)
    cus_name_entry = Entry(cus_frame, font=('Arial', 15))
    cus_name_entry.place(x=260, y=30)

    tb.Label(cus_frame, text='Customer DOB         :', width=25, font=('Arial', 15, 'bold'), bootstyle='cosmo').place(x=20, y=80)
    cus_dob_entry = Entry(cus_frame, font=('Arial', 15))
    cus_dob_entry.place(x=260, y=80)

    tb.Label(cus_frame, text='Customer Aadhar No :', width=25, font=('Arial', 15, 'bold'), bootstyle='cosmo').place(x=20, y=130)
    cus_adhar_entry = Entry(cus_frame, font=('Arial', 15))
    cus_adhar_entry.place(x=260, y=130)

    tb.Label(cus_frame, text='Customer PAN No    :', width=25, font=('Arial', 15, 'bold'), bootstyle='cosmo').place(x=20, y=180)
    cus_pan_entry = Entry(cus_frame, font=('Arial', 15))
    cus_pan_entry.place(x=260, y=180)

    tb.Label(cus_frame, text='Custome Number    :', width=25, font=('Arial', 15, 'bold'), bootstyle='cosmo').place(x=20, y=230)
    cus_num_entry = Entry(cus_frame, font=('Arial', 15))
    cus_num_entry.place(x=260, y=230)

    def submit_customer_data():

        data1 = (cus_name_entry.get(),cus_dob_entry.get(),cus_adhar_entry.get(),cus_pan_entry.get(),cus_num_entry.get())

        try:
            connection.cur.execute('INSERT INTO cus_emi(cusname, dob, aadhar, pan, number) VALUES ( ?,?,?,?, ?)', data1)
            connection.con.commit()
                
            messagebox.showinfo('Success', 'Added to customeremi',parent=fin)
                
        except Exception as e:
            print(e)
            messagebox.showerror('Error', 'Error in customeremi insertion',parent=fin)


    # ----------------------- Functions -----------------------
    

    # ----------------------- Buttons -----------------------
    tb.Button(fin, text='Clear', bootstyle='success').place(x=20, y=570)
    tb.Button(fin, text='Submit', bootstyle='success',command=submit_product_data).place(x=90, y=570)
    tb.Button(fin, text='View', bootstyle='info',command=view).place(x=170, y=570)
    tb.Button(fin, text='Calculate EMI', bootstyle='primary', command=calculate_emi).place(x=250, y=570)
    tb.Button(fin, text='Clear', bootstyle='success', command=clear_all).place(x=20, y=570)

    tb.Button(fin, text='Clear', bootstyle='success').place(x=600, y=380)
    tb.Button(fin, text='Submit', bootstyle='success',command=submit_customer_data).place(x=670, y=380)
    tb.Button(fin, text='View', bootstyle='info',command=view_cus).place(x=750, y=380)

    tb.Button(fin, text='Back', bootstyle='info',command=fin.destroy).place(x=750, y=430)



    fin.mainloop()
finwin()
