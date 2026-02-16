from tkinter import *
import ttkbootstrap as tb
from tkinter import messagebox
import sqlite3
import connection

def win():
    # Main window
    ord = Tk()
    ord.state('zoomed')
    ord.title("Order and Cart Viewer")

    # --- Load data function ---
    def load_data():
        for row in tree.get_children():
            tree.delete(row)

        try:
            connection.cur.execute ("""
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
            """)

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
# ordwin()