
import matplotlib
import matplotlib.pyplot as plt
import numpy as np
from tkinter import *
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import connection  
def plotwin():
    
    window = Toplevel()
    window.geometry("600x500")
    window.state('zoomed')
    window.title("Product Bar Graph")
    def plot():
        fig = Figure(figsize=(10, 6), dpi=100)
        ax = fig.add_subplot(111)

        xlist = []
        ylist = []

        # SQL query to fetch product names and their count from your database
        q = 'SELECT productname, COUNT(*) FROM cart GROUP BY productname'
        res = connection.cur.execute(q)
        rows = res.fetchall()

        for row in rows:
            xlist.append(row[0])
            ylist.append(row[1])

        x = np.array(xlist)
        y = np.array(ylist)

        ax.set_title('Sales Analysis')
        ax.set_xlabel("Product Name")
        ax.set_ylabel("Quantity")

        ax.bar(x, y, color=['#AEC6CF', '#77DD77', '#FFB347', '#B39EB5'])

        canvas = FigureCanvasTkAgg(fig, master=window)
        canvas.draw()
        canvas.get_tk_widget().place(x=50, y=50)

    

    plot()

#window.mainloop()
plotwin()