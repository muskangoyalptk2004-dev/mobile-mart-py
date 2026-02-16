
from tkinter import *
import connection
from PIL import Image, ImageTk 
from tkinter import messagebox
import ttkbootstrap as tb

bash = Tk()
bash.state("zoomed")
bash.title("Dashboard")
bash.config(bg='mint cream')


def show_total_products():
    try:
        connection.cur.execute("SELECT COUNT(*) FROM product")
        total = connection.cur.fetchone()[0]  
        # fetchone
        # [0] single row fetch
    except Exception as e:
        print(e)
        messagebox.showerror("Database Error", "Unable to fetch product count", parent=bash)
        return

    

    tb.Label(bash, text="📦 Total Products Entered", font=('Arial', 18, 'bold'), background='mint cream').pack(pady=10)
    tb.Label(bash, text=f"{total}", font=('Arial', 30), foreground='green', background='mint cream').pack()
    # bash.mainloop()

# 👉 Call the function directly — opens popup on startup
show_total_products()

def show_customers():
    try:
        connection.cur.execute("SELECT COUNT(*) FROM customers")
        total1 = connection.cur.fetchone()[0]
    except Exception as e:
        print(e)
        messagebox.showerror("Database Error", "Unable to fetch customer count", parent=bash)
        return

    button = Button(bash,text="📦 Total Products Customers", font=('Arial', 18, 'bold'))
    button.place(x=20,y=50)
    label = Label(bash,text=f"{total1}")
    label.place(x=30,y=70)

show_customers()



bash.mainloop()