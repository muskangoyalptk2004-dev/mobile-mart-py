"""from tkinter import *
import ttkbootstrap as tb
from tkinter import messagebox
import sqlite3
import connection

def ordwin():
    # Main window
    ord = Toplevel()
    ord.state('zoomed')
    ord.title("Order and Cart Viewer")

    # --- Load data function ---
    def load_data():
        for row in tree.get_children():
            tree.delete(row)

        try:
            connection.cur.execute (
            SELECT 
                
                cart.productname,
                cart.quantity,
                cart.rate,
                cart.orderid,
                cusorder.name,
                cusorder.number,
                cusorder.date
            FROM cart
            JOIN cusorder ON cart.orderid = cusorder.id
            )

            rows = connection.cur.fetchall()

            for row in rows:
                tree.insert("", END, values=row)


        

            
            # con.close()

        except Exception as e:
            messagebox.showerror("Error", f"Something went wrong:\n{e}")

    # --- Treeview Setup ---
    treeframe = Frame(ord, height=150, width=900)
    treeframe.pack(pady=30, fill='x')

    cols = ( 'Product Name', 'Quantity', 'Rate', 'Order ID', 'Customer Name', 'Phone Number', 'Date')
    tree = tb.Treeview(treeframe, columns=cols, show='headings', height=25, bootstyle='info')

    for col in cols:
        tree.heading(col, text=col)
        tree.column(col, width=150, anchor='center')

    tree.pack(fill='both', expand=True, padx=20, pady=10)

    # Scrollbar
    vscroll = tb.Scrollbar(treeframe, orient='vertical', command=tree.yview)
    vscroll.pack(side='right', fill='y')
    tree.configure(yscrollcommand=vscroll.set)

    # --- Buttons ---
    btnframe = Frame(ord)
    btnframe.pack(pady=10)

    tb.Button(btnframe, text='Refresh', command=load_data, bootstyle='primary').pack(side=LEFT, padx=10)
    tb.Button(btnframe, text='Exit', command=ord.destroy, bootstyle='danger').pack(side=LEFT, padx=10)

    # Load data initially
    load_data()

    # Run the mainloop
    ord.mainloop()
# ordwin()"""

from tkinter import *
import ttkbootstrap as tb
from tkinter import messagebox
import sqlite3
import connection

def ordwin():
    ord = Toplevel()
    ord.state('zoomed')
    ord.title("Order and Cart Viewer")

    # ----------- Load Data Functions -------------
    def load_cart_data():
        for row in tree_cart.get_children():
            tree_cart.delete(row)
        try:
            connection.cur.execute("SELECT productname, quantity, rate, orderid FROM cart")
            rows = connection.cur.fetchall()
            for row in rows:
                tree_cart.insert("", END, values=row)
        except Exception as e:
            messagebox.showerror("Error", f"Error loading cart data:\n{e}")

    def load_customer_data():
        for row in tree_customer.get_children():
            tree_customer.delete(row)
        try:
            connection.cur.execute("SELECT id, name, number, date FROM cusorder")
            rows = connection.cur.fetchall()
            for row in rows:
                tree_customer.insert("", END, values=row)
        except Exception as e:
            messagebox.showerror("Error", f"Error loading customer data:\n{e}")

    # ----------- CART Treeview -------------
    cart_frame = LabelFrame(ord, text="Cart Details", font=('Arial', 12, 'bold'))
    cart_frame.pack(pady=20, fill='x')

    cart_cols = ('Product Name', 'Quantity', 'Rate', 'Order ID')
    tree_cart = tb.Treeview(cart_frame, columns=cart_cols, show='headings', height=10, bootstyle='info')
    for col in cart_cols:
        tree_cart.heading(col, text=col)
        tree_cart.column(col, anchor='center', width=150)
    tree_cart.pack(fill='x', padx=20, pady=10)

    cart_scroll = tb.Scrollbar(cart_frame, orient='vertical', command=tree_cart.yview)
    cart_scroll.pack(side='right', fill='y')
    tree_cart.configure(yscrollcommand=cart_scroll.set)

    # ----------- CUSTOMER Treeview -------------
    cust_frame = LabelFrame(ord, text="Customer Order Details", font=('Arial', 12, 'bold'))
    cust_frame.pack(pady=20, fill='x')

    cust_cols = ('Order ID', 'Customer Name', 'Phone Number', 'Date')
    tree_customer = tb.Treeview(cust_frame, columns=cust_cols, show='headings', height=10, bootstyle='success')
    for col in cust_cols:
        tree_customer.heading(col, text=col)
        tree_customer.column(col, anchor='center', width=150)
    tree_customer.pack(fill='x', padx=20, pady=10)

    cust_scroll = tb.Scrollbar(cust_frame, orient='vertical', command=tree_customer.yview)
    cust_scroll.pack(side='right', fill='y')
    tree_customer.configure(yscrollcommand=cust_scroll.set)

    # ----------- Buttons -------------
    btnframe = Frame(ord)
    btnframe.pack(pady=10)

    tb.Button(btnframe, text='Refresh', command=lambda: [load_cart_data(), load_customer_data()], bootstyle='primary').pack(side=LEFT, padx=10)
    tb.Button(btnframe, text='Exit', command=ord.destroy, bootstyle='danger').pack(side=LEFT, padx=10)

    # Load data initially
    load_cart_data()
    load_customer_data()

    ord.mainloop()
# ordwin()