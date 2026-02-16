"""import matplotlib
import matplotlib.pyplot as plt
from tkinter import *
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import connection  # Your DB connection module

def pltwin():
    mon = Toplevel()
    mon.title('Monthly Sales Analysis - Line Chart')
    # mon.state('zoomed')
    mon.geometry('600x500')

    # SQL query to get month and quantity
    q = 
        SELECT 
            strftime('%m', 
                substr(cusorder.date, 7, 4) || '-' ||  
                substr(cusorder.date, 4, 2) || '-' ||  
                substr(cusorder.date, 1, 2) ||         
                substr(cusorder.date, 11)              
            ) AS month,
            SUM(cart.quantity)
        FROM cart
        JOIN cusorder ON cart.id = cusorder.id
        GROUP BY month
        ORDER BY month
    
    res = connection.cur.execute(q)
    rows = res.fetchall()

    months = [int(row[0]) for row in rows]
    quantities = [row[1] for row in rows]

    # Month labels
    month_names = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
                   'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    labels = [month_names[m - 1] for m in months]

    # Create figure
    fig = Figure(figsize=(10, 6), dpi=100)
    ax = fig.add_subplot(111)

    # Line chart with markers
    ax.plot(months, quantities, marker='o', markersize=8, color='royalblue', linewidth=2)
    
    # Fill under the line for effect
    ax.fill_between(months, quantities, color='skyblue', alpha=0.3)

    # Titles & labels
    ax.set_title("Monthly Sales Trend", fontsize=18, fontweight='bold', color='navy')
    ax.set_xlabel("Month", fontsize=12)
    ax.set_ylabel("Quantity Sold", fontsize=12)

    # Custom ticks
    ax.set_xticks(months)
    ax.set_xticklabels(labels)
    
    # Grid
    ax.grid(True, linestyle='--', alpha=0.6)

    # Show values on points
    for i, qty in zip(months, quantities):
        ax.text(i, qty + 0.5, str(qty), ha='center', fontsize=10, fontweight='bold', color='darkgreen')

    fig.tight_layout()

    # Embed in Tkinter
    canvas = FigureCanvasTkAgg(fig, master=mon)
    canvas.draw()
    canvas.get_tk_widget().pack(fill=BOTH, expand=True)

    mon.mainloop()
# pltwin()"""
import matplotlib
import matplotlib.pyplot as plt
from tkinter import *
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import connection  # Your DB connection module

def pltwin():
    mon = Toplevel()
    mon.title('Monthly Sales Analysis - Line Chart')
    mon.geometry("1200x800")  # Fixed smaller window size
    # mon.state('zoomed')
    # SQL query to get month and quantity
    q = """
        SELECT 
            strftime('%m', 
                substr(cusorder.date, 7, 4) || '-' ||  
                substr(cusorder.date, 4, 2) || '-' ||  
                substr(cusorder.date, 1, 2) ||         
                substr(cusorder.date, 11)              
            ) AS month,
            SUM(cart.quantity)
        FROM cart
        JOIN cusorder ON cart.id = cusorder.id
        GROUP BY month
        ORDER BY month
    """
    res = connection.cur.execute(q)
    rows = res.fetchall()

    months = [int(row[0]) for row in rows]
    quantities = [row[1] for row in rows]

    # Month labels
    month_names = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
                   'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    labels = [month_names[m - 1] for m in months]

    # Create smaller figure
    fig = Figure(figsize=(7, 4), dpi=100)
    ax = fig.add_subplot(111)

    # Line chart with markers
    ax.plot(months, quantities, marker='o', markersize=6, color='royalblue', linewidth=2)
    ax.fill_between(months, quantities, color='skyblue', alpha=0.3)

    # Titles & labels
    ax.set_title("Monthly Sales Trend", fontsize=14, fontweight='bold', color='navy')
    ax.set_xlabel("Month", fontsize=10)
    ax.set_ylabel("Quantity Sold", fontsize=10)

    # Custom ticks
    ax.set_xticks(months)
    ax.set_xticklabels(labels)
    
    # Grid
    ax.grid(True, linestyle='--', alpha=0.6)

    # Show values
    for i, qty in zip(months, quantities):
        ax.text(i, qty + 0.3, str(qty), ha='center', fontsize=9, fontweight='bold', color='darkgreen')

    fig.tight_layout()

    # Embed in Tkinter
    canvas = FigureCanvasTkAgg(fig, master=mon)
    canvas.draw()
    canvas.get_tk_widget().pack(fill=BOTH, expand=True)

    mon.mainloop()
