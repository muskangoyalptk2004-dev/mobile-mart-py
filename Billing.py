from tkinter import *
import ttkbootstrap as tb
from tkinter import messagebox
from tkinter.messagebox import showinfo
import connection
from customers import cuswin
from datetime import datetime
import os
import tempfile

def billwin():
    bill = Toplevel()
    bill.title('Billing System')
    bill.geometry('800x700')
    bill.state('zoomed')
    bill.config(bg='linen')
    total_bill = 0  # Declare in enclosing scope

    l = Label(bill, text='    BILLING SYSTEM   ', font=('Arial', 20, 'bold'), relief='raised',
              bg='lightgray', fg='black', width=25)
    l.pack()

    #-------------- Customer Details Frame --------------------------
    lf = tb.LabelFrame(bill, text=' Customer details', bootstyle='primary', width=1250, height=70, padding=10)
    lf.place(x=40, y=46)

    Label(lf, text='Customer Name', font=('Arial', 12, 'bold'), fg='black').place(x=10, y=10)
    Label(lf, text='Number', font=('Arial', 12, 'bold'), fg='black').place(x=400, y=10)
    Label(lf, text='Email', font=('Arial', 12, 'bold'), fg='black').place(x=700, y=10)

    entry_name = Entry(lf, font=('Arial', 12), fg='black')
    entry_name.place(x=160, y=10)

    entry_num = Entry(lf, font=('Arial', 12), fg='black')
    entry_num.place(x=480, y=10)

    entry_mail = Entry(lf, font=('Arial', 12), fg='black')
    entry_mail.place(x=750, y=10)

    def cus_search():
        num = entry_num.get()
        data = (num,)
        try:
            q = 'SELECT * FROM customers WHERE number = ?'
            result = connection.cur.execute(q, data)
            res = result.fetchone()
            if res:
                entry_name.delete(0, END)
                entry_mail.delete(0, END)
                entry_name.insert(0, res[1])
                entry_mail.insert(0, res[3])
            else:
                messagebox.showerror('Error', 'Customer not found',parent=bill)
        except Exception as e:
            print(e)

    def clr_customer():
        entry_name.delete(0, END)
        entry_num.delete(0, END)
        entry_mail.delete(0, END)

    tb.Button(lf, text='Search', width=8, bootstyle='success', command=cus_search).place(x=940, y=10)
    tb.Button(lf, text='Add', width=8, bootstyle='success', command=cuswin).place(x=1015, y=10)
    tb.Button(lf, text='Clear', width=8, bootstyle='success', command=clr_customer).place(x=1090, y=10)

    #-------------- Product Details Frame --------------------------
    lf1 = tb.LabelFrame(bill, text=' Product Details ', width=600, height=500, padding=10, bootstyle='primary')
    lf1.place(x=40, y=140)

    Label(lf1, text='Product Id', font=('Arial', 15, 'bold'), fg='black').place(x=10, y=25)
    entry_pid = Entry(lf1, font=('Arial', 14), fg='black')
    entry_pid.place(x=190, y=27)

    def search():
        productid = entry_pid.get()
        data = (productid,)
        try:
            p = 'SELECT * FROM product WHERE productid = ?'
            result = connection.cur.execute(p, data)
            res = result.fetchone()
            if res:
                entry_pname.delete(0, END)
                entry_prate.delete(0, END)
                entry_pname.insert(0, res[1])
                entry_prate.insert(0, res[2])
            else:
                messagebox.showerror("Error", "Product not found",parent=bill)
        except Exception as e:
            print(e)

    tb.Button(lf1, text='Search', width=10, bootstyle='success', command=search).place(x=430, y=27)

    Label(lf1, text='Product Name', font=('Arial', 15, 'bold'), fg='black').place(x=10, y=90)
    entry_pname = Entry(lf1, font=('Arial', 14), fg='black')
    entry_pname.place(x=193, y=90)

    Label(lf1, text='Product Rate', font=('Arial', 15, 'bold'), fg='black').place(x=10, y=160)
    entry_prate = Entry(lf1, font=('Arial', 14), fg='black')
    entry_prate.place(x=193, y=162)

    Label(lf1, text='Product Quantity', font=('Arial', 15, 'bold'), fg='black').place(x=10, y=230)
    entry_pquantity = Spinbox(lf1, from_=1, to=100, font=('Arial', 14))
    entry_pquantity.place(x=193, y=232)

    #-------------- Billing Frame --------------------------
    lf2 = tb.LabelFrame(bill, text=' Billing ', width=640, height=500, bootstyle='primary')
    lf2.place(x=650, y=140)

    text = Text(lf2, font=('Arial', 14))
    text.place(x=0, y=0)

    def bill_text():
        text.insert(1.0, " " * 40 + "Royal Telecom\n")
        text.insert(5.1, '\nBill Number\n')
        text.insert(6.1, '\nCustomer Name\n')
        text.insert(7.1, '\nNumber\n')
        text.insert(10.1, '\n' + '-' * 120 + '\n')
        text.insert("end", f"{'Product Name':<30}{'Rate':<25}{'Quantity':<30}{'Total':<20}\n")
        text.insert('end', '-' * 120 + '\n')

    def add_to_cart():
        nonlocal total_bill
        p_name = entry_pname.get()
        p_rate = entry_prate.get()
        p_quantity = entry_pquantity.get()
        p_id = entry_pid.get()

        if not p_name or not p_id or not p_rate or not p_quantity:
            messagebox.showerror('Error', 'Please fill all product fields', parent=bill)
            return

        try:
            rate = float(p_rate)
            quantity = int(p_quantity)
        except ValueError:
            messagebox.showerror('Error', 'Rate must be numeric and quantity must be integer', parent=bill)
            return

        
        total = quantity * rate
        data = (p_id, p_name, p_quantity, p_rate, "0")

        try:
            connection.cur.execute('INSERT INTO cart(productid, productname, quantity, rate, orderid) VALUES (?, ?, ?, ?, ?)', data)
            connection.con.commit()
            total_bill += total
            showinfo('Success', 'Added to cart',parent=bill)
            text.insert("end", f"{p_name:<30}{p_rate:<25}{p_quantity:<30}{total:<30.2f}\n")
        except Exception as e:
            print(e)
            messagebox.showerror('Error', 'Error in cart insertion',parent=bill)

    def generate_bill():
        nonlocal total_bill
        if total_bill == 0:
            messagebox.showerror("Error", "Total can't be zero",parent=bill)
            return

        """gst_rate = 0.18
        gst_amount = total_bill * gst_rate
        grand_total = total_bill + gst_amount"""

        base_price = total_bill / 1.18
        gst_amount = total_bill - base_price
        grand_total = total_bill 
        #base = total_bill - entry_prate.get()*(18/100)
        text.insert('end', '\n' + '*' * 60 + '\n')
        text.insert('end', f'{"Subtotal (₹)":<30}{base_price:<30.2f}\n')
        text.insert('end', f'{"GST (18%) (₹)":<30}{gst_amount:<30.2f}\n')
        text.insert('end', f'{"Grand Total (₹)":<30}{grand_total:<30.2f}\n')
        text.insert('end', '*' * 60 + '\n')

    def add_to_order():
        nonlocal total_bill
        name = entry_name.get()
        number = entry_num.get()
        email = entry_mail.get()
        date = datetime.now().strftime('%d-%m-%Y %H:%M:%S')

        if not name or not number or not email:
            messagebox.showerror('Error', 'Please fill all customer fields', parent=bill)
            return

        try:
            connection.cur.execute('INSERT INTO cusorder(name, number, date, total) VALUES (?, ?, ?, ?)',
                                   (name, number, date, total_bill))
            bill_number = connection.cur.lastrowid
            connection.cur.execute('UPDATE cart SET orderid = ? WHERE orderid = ?', (bill_number, "0"))
            connection.con.commit()

            showinfo('Success', 'Order placed',parent=bill)
            text.insert(5.25, f': {name}')
            text.insert('8.0', f'Date: {date}\n')
            text.insert(3.25, f': {bill_number}')
            text.insert(7.25, f' : {number}')
        except Exception as e:
            print(e)
            messagebox.showerror('Error', 'Error in order insertion',parent=bill)

    def clr_all():
        text.delete("1.0", END)
        bill_text()

    def clr_product():
        entry_pid.delete(0, END)
        entry_prate.delete(0, END)
        entry_pname.delete(0, END)
        entry_pquantity.delete(0, END)

    def print_bill():
        billno = entry_pid.get()
        file_path = "bills1/" + str(billno) + ".txt"
        if file_path:
            with open(file_path, 'w', encoding='utf-8') as file:
                file.write(text.get('1.0', 'end'))

            temp_file = tempfile.mktemp('.txt')
            with open(temp_file, 'w', encoding='utf-8') as f:
                f.write(text.get('1.0', 'end'))
            os.startfile(temp_file, 'print')

    # Button placements
    bill_text()
    tb.Button(bill, text='Clear', bootstyle='success', width=13, command=clr_all).place(x=1250, y=130)
    tb.Button(lf, text='Submit', bootstyle='success', command=add_to_order).place(x=1170, y=10)
    tb.Button(lf1, text='Submit', width=15, bootstyle='success', command=add_to_cart).place(x=10, y=300)
    tb.Button(lf1, text='Generate Bill', width=15, bootstyle='success', command=generate_bill).place(x=200, y=300)
    tb.Button(lf1, text='Clear', width=15, bootstyle='success', command=clr_product).place(x=10, y=370)
    # tb.Button(lf1, text='Save', width=15, bootstyle='success').place(x=200, y=370)
    tb.Button(lf1, text='Exit', width=15, bootstyle='success', command=bill.destroy).place(x=200, y=370)
    tb.Button(bill, text='Print', width=13, bootstyle='primary', command=print_bill).place(x=1250, y=650)

    bill.mainloop()


# billwin()