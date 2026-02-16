"""from tkinter import * 
from PIL import Image, ImageTk
import ttkbootstrap as tb
import connection
from tkinter import messagebox
from signup import signwin
import dashboard

app = tb.Window(themename='cosmo')
app.title('login')
app.geometry('800x700')
app.state('zoomed')

bgimg=Image.open('images/color.jpg')
bgimg=bgimg.resize((1400,900))
bgimg=ImageTk.PhotoImage(bgimg)
bglabel2 = Label(app,image = bgimg)
bglabel2.place(x=0,y=0)

l = tb.LabelFrame(app,text='Welcome To Royal Telecom',width=100,height=400,bootstyle="dark")
l.pack(padx=50,pady=40,fill='both',expand=True)

fgimg1 = Image.open('images/goyal.jpg')
fgimg1 = fgimg1.resize((250,270))
fgimg1 = ImageTk.PhotoImage(fgimg1)
fglabel1 = Label(l,image = fgimg1)
fglabel1.place(x=300,y=100)

def userlogin():
    print("login")
    ownerid=entry.get()
    password=entry1.get()
    if ownerid == "Owner id" or password == "Password":
        messagebox.showwarning("Error", "Please enter both Owner id and Password.",parent=app)
    else:
        data=(ownerid,password)
        print(data)
        try:
            q="select * from signup where ownerid=? and password=?"
            result=connection.cur.execute(q,data)
            print(result)
            res = result.fetchone()
            print(res)
            if res:
                messagebox.showinfo("Success","Login done",parent=app)
                dashboard.dashfn()
            else:
                messagebox.showwarning("Error","Invalid ownerid or password",parent=app)
        except Exception as e:
            print(e)
            messagebox.showerror("Error","error",parent=app)    

label=tb.Label(l,text='     Welcome',bootstyle='primary',width=25,font=('Arial',20))
label.place(x=580,y=100)

label=tb.Label(l,text='   Your Account',bootstyle='primary',width=25,font=('Arial',20))
label.place(x=570,y=140)

def on_click(e):
    if entry.get()=='Owner id':
        entry.delete(0,'end')
        entry.config(bootstyle='primary')


def on_focus(e):
    if entry.get()=='':
        entry.insert(0,'Owner id')
        entry.config(bootstyle='primary')

entry = tb.Entry(l,bootstyle='primary',font=('Arial',15))

entry.insert(0,'Owner id')
entry.bind('<FocusIn>',on_click)
entry.bind('<FocusOut>',on_focus)
entry.place(x=580,y=190)

def on_pass(e):
    if entry1.get()=='Password':
        entry1.delete(0,'end')
        entry1.config(bootstyle='primary',show='*')

def on_focuspass(e):
    if entry1.get()=='':
        entry1.insert(0,'Password')
        entry1.config(bootstyle='primary',show='')

entry1 = tb.Entry(l,bootstyle='primary',font=('Arial',15))
entry1.insert(0,'Password')
entry1.bind('<FocusIn>',on_pass)
entry1.bind('<FocusOut>',on_focuspass)
entry1.place(x=580,y=240)

btn = tb.Button(l,text='No Account Yet',bootstyle='primary',command=signwin)
btn.place(x=580,y=285)

btn1 = tb.Button(l,text='LOGIN',bootstyle='primary',command=userlogin)
btn1.place(x=580,y=330)

btn2 = tb.Button(l,text=' LOGOUT ',command=app.destroy,bootstyle='danger')
btn2.place(x=650,y=330)


app.mainloop()"""
from tkinter import * 
from PIL import Image, ImageTk
import ttkbootstrap as tb
import connection
from tkinter import messagebox
from signup import signwin
import dashboard

app = tb.Window(themename='cosmo')
app.title('login')
app.geometry('800x700')
app.state('zoomed')

# Background image
bgimg = Image.open('images/color.jpg')
bgimg = bgimg.resize((1910, 900))
bgimg = ImageTk.PhotoImage(bgimg)
bglabel2 = Label(app, image=bgimg)
bglabel2.place(x=0, y=0)

# Smaller LabelFrame
l = tb.LabelFrame(app, text='Welcome To Royal Telecom', width=600, height=500, bootstyle="dark")
l.place(relx=0.5, rely=0.5, anchor='center')  # Centered

# Foreground image
fgimg1 = Image.open('images/goyal.jpg')
fgimg1 = fgimg1.resize((100, 100))  # smaller image for new layout
fgimg1 = ImageTk.PhotoImage(fgimg1)
fglabel1 = Label(l, image=fgimg1)
fglabel1.place(x=30, y=30)

# Login logic
def userlogin():
    print("login")
    ownerid = entry.get()
    password = entry1.get()
    if ownerid == "Owner id" or password == "Password":
        messagebox.showwarning("Error", "Please enter both Owner id and Password.", parent=app)
    else:
        data = (ownerid, password)
        print(data)
        try:
            q = "select * from signup where ownerid=? and password=?"
            result = connection.cur.execute(q, data)
            print(result)
            res = result.fetchone()
            print(res)
            if res:
                messagebox.showinfo("Success", "Login done", parent=app)
                dashboard.dashfn()
            else:
                messagebox.showwarning("Error", "Invalid ownerid or password", parent=app)
        except Exception as e:
            print(e)
            messagebox.showerror("Error", "error", parent=app)

# Labels
label = tb.Label(l, text='Welcome', bootstyle='primary', font=('Arial', 15))
label.place(x=180, y=30)

label = tb.Label(l, text='Your Account', bootstyle='primary', font=('Arial', 15))
label.place(x=180, y=60)

# Entry placeholders
def on_click(e):
    if entry.get() == 'Owner id':
        entry.delete(0, 'end')
        entry.config(bootstyle='primary')

def on_focus(e):
    if entry.get() == '':
        entry.insert(0, 'Owner id')
        entry.config(bootstyle='primary')

entry = tb.Entry(l, bootstyle='primary', font=('Arial', 12))
entry.insert(0, 'Owner id')
entry.bind('<FocusIn>', on_click)
entry.bind('<FocusOut>', on_focus)
entry.place(x=180, y=100)

# Password entry
def on_pass(e):
    if entry1.get() == 'Password':
        entry1.delete(0, 'end')
        entry1.config(bootstyle='primary', show='*')

def on_focuspass(e):
    if entry1.get() == '':
        entry1.insert(0, 'Password')
        entry1.config(bootstyle='primary', show='')

entry1 = tb.Entry(l, bootstyle='primary', font=('Arial', 12))
entry1.insert(0, 'Password')
entry1.bind('<FocusIn>', on_pass)
entry1.bind('<FocusOut>', on_focuspass)
entry1.place(x=180, y=140)

# Buttons
btn = tb.Button(l, text='No Account Yet', bootstyle='primary', command=signwin)
btn.place(x=180, y=180)

btn1 = tb.Button(l, text='LOGIN', bootstyle='primary', command=userlogin)
btn1.place(x=180, y=220)

btn2 = tb.Button(l, text='LOGOUT', command=app.destroy, bootstyle='danger')
btn2.place(x=270, y=220)

app.mainloop()
