from tkinter import *
import ttkbootstrap as tb
from tkinter import messagebox
import connection


def stock_report_window():
    win = Toplevel()
    win.title('Stock Report')
    win.state('zoomed')
    win.config(bg='white smoke')

    def load_data():
        tree.delete(*tree.get_children())
        LOW_STOCK_LIMIT =2

        # Fetch opening stock from product table
        connection.cur.execute("SELECT productid, productname, quantity FROM product")
        products = connection.cur.fetchall()

        for pid, name, qty in products:
            # Calculate total sales for the product from cart table
            connection.cur.execute("SELECT SUM(quantity) FROM cart WHERE productid = ?", (pid,))
            result = connection.cur.fetchone()
            sold = result[0] if result[0] else 0
            available = qty - sold

            tags = ('lowstock',) if available <= LOW_STOCK_LIMIT else ()

            tree.insert('', END, values=(pid, name, qty, sold, available), tags=tags)

    # Heading
    tb.Label(win, text='Stock Report', font=('Arial', 25, 'bold')).pack(pady=10)

    # Treeview
    treeframe = Frame(win,height=150,width=900)
    treeframe.pack(pady=30,fill='x')
    cols = ('Product ID', 'Product Name', 'Opening Stock', 'Total Sales', 'Available Stock')
    tree = tb.Treeview(treeframe, columns=cols, show='headings', height=25, bootstyle='info')
    for col in cols:
        tree.heading(col, text=col)
        tree.column(col, width=200, anchor='center')
    tree.pack(fill='both', expand=True, padx=20, pady=10)
    vscroll=tb.Scrollbar(treeframe, orient='vertical',command=tree.yview)
    vscroll.pack(side='right',fill='y')
    tree.configure(yscrollcommand=vscroll.set)
    tree.tag_configure('lowstock', background='tomato', foreground='white')


    tb.Button(win, text='Refresh', command=load_data, bootstyle='primary').pack(pady=10)
    tb.Button(win, text='Exit', command=win.destroy, bootstyle='primary').pack(pady=10)
    load_data()
    win.mainloop()
# stock_report_window()