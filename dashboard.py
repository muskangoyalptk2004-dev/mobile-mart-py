

from tkinter import *
from PIL import Image, ImageTk
import ttkbootstrap as tb
from tkinter import messagebox
import connection
from customers import cuswin
from product import prowin
from Billing import billwin
from stock2 import stock_report_window
from finance1 import finwin
from manageord import ordwin
from plot import plotwin
from plot2 import pltwin

def dashfn():
    dash = Toplevel()
    dash.state('zoomed')
    dash.title('Mobile Dashboard')

    # Background Image
    bgimg = Image.open('images/color.jpg')
    bgimg = bgimg.resize((2000, 900))
    bgimg = ImageTk.PhotoImage(bgimg)
    bglabel = Label(dash, image=bgimg)
    bglabel.image = bgimg  # Keep reference
    bglabel.place(x=0, y=0)

    # Sales Analysis Button
    btn_plot = tb.Button(dash, text='Sales Analysis',bootstyle='primary', command=plotwin)
    btn_plot.place(x=1400, y=100)

    btn1_plot = tb.Button(dash, text='Monthly Sales Analysis',bootstyle='primary' , command=pltwin)
    btn1_plot.place(x=1400, y=160)

    # ---------- Show Total Products ----------
    try:
        connection.cur.execute("SELECT COUNT(*) FROM product")
        total_products = connection.cur.fetchone()[0]
    except Exception as e:
        print(e)
        messagebox.showerror("Database Error", "Unable to fetch product count", parent=dash)
        total_products = 0

    # ---------- Show Total Customers ----------
    try:
        connection.cur.execute("SELECT COUNT(*) FROM customers")
        total_customers = connection.cur.fetchone()[0]
    except Exception as e:
        print(e)
        messagebox.showerror("Database Error", "Unable to fetch customer count", parent=dash)
        total_customers = 0

    # Labels for Product & Customer count
    tb.Label(dash, text="📦 Total Products Entered:", font=('Arial', 18, 'bold'), background='mint cream').place(x=700, y=60)
    tb.Label(dash, text=f"{total_products}", font=('Arial', 28), foreground='green', background='mint cream').place(x=850, y=120)

    tb.Label(dash, text="👤 Total Customers Entered:", font=('Arial', 18, 'bold'), background='mint cream').place(x=700, y=200)
    tb.Label(dash, text=f"{total_customers}", font=('Arial', 28), foreground='green', background='mint cream').place(x=850, y=260)
    f = Frame(dash,height=600,width=370)
    f.place(x=75,y=85)
    # Button styling
    btn_width = 30
    btn_padding = (20, 10)

    # Directly place buttons on the left
    button_y = 80  # starting y position
    y_gap = 60     # space between buttons

    tb.Button(f, text='Product Management', width=btn_width, bootstyle='info', padding=btn_padding, command=prowin).place(x=45, y=button_y)
    tb.Button(f, text='Stock Management', width=btn_width, bootstyle='dark', padding=btn_padding, command=stock_report_window).place(x=45, y=button_y + y_gap)
    tb.Button(f, text='Finance Management', width=btn_width, bootstyle='warning', padding=btn_padding, command=finwin).place(x=45, y=button_y + y_gap*2)
    tb.Button(f, text='Order And Cart Viewer', width=btn_width, bootstyle='secondary', padding=btn_padding, command=ordwin).place(x=45, y=button_y + y_gap*3)
    tb.Button(f, text='Payment and Billing', width=btn_width, bootstyle='success', padding=btn_padding, command=billwin).place(x=45, y=button_y + y_gap*4)
    tb.Button(f, text='Customer Management', width=btn_width, bootstyle='danger', padding=btn_padding, command=cuswin).place(x=45, y=button_y + y_gap*5)
    tb.Button(f, text='Exit', width=btn_width, bootstyle='info', padding=btn_padding, command=dash.destroy).place(x=40, y=button_y + y_gap*6)

    dash.mainloop()
