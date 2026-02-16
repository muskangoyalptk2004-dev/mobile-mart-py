from tkinter import*
import connection
from PIL import Image, ImageTk 
from tkinter import messagebox
import ttkbootstrap as tb

def signwin():
    win = Toplevel()
    win.geometry('800x600')
    win.title('Royal telecom')
    win.config(bg='white')
    win.state('zoomed')

    bgimg = Image.open('images/new2.jpg')
    bgimg = bgimg.resize((800,700))
    bgimg = ImageTk.PhotoImage(bgimg)
    bglabel = Label(win,image = bgimg)
    bglabel.place(x=0,y=0)
    win.bgimg = bgimg   # keep reference

   

    fgimg1 = Image.open('images/fgimg9.png')
    fgimg1 = fgimg1.resize((350,350))
    fgimg1 = ImageTk.PhotoImage(fgimg1)
    fglabel1 = Label(win,image=fgimg1)
    fglabel1.place(x=880,y=350)
    win.fgimg1 = fgimg1   # keep reference

    l = Label(win,text='ROYAL TELECOM',width=20,font=('SlateGray4',20,'underline'),fg='black')
    l.place(x=875,y=50)


    def register():
        ownerid=entry.get()
        email=entry2.get()
        password=entry1.get()
        if ownerid == "" or ownerid.lower() == "owner id":
            messagebox.showerror("Error", "Please enter a valid Owner ID",parent=win)
            return
        if email == "" or email.lower() == "enter email":
            messagebox.showerror("Error", "Please enter a valid Email",parent=win)
            return
        if password == "" or password.lower() == "password":
            messagebox.showerror("Error", "Please enter a Password",parent=win)
            return

        data=(ownerid,email,password)
        print(data)

        try:
            q="insert into signup([ownerid],email,password) values (?,?,?)"
            connection.cur.execute(q, data)
            connection.con.commit()     #commit s used to save data
            messagebox.showinfo("Success","Signup successful",parent=win)

        except Exception as e:
            print(e)
            messagebox.showerror('Error','Error in insertion',parent=win)

    def on_entry_click(e):
        if entry.get()=='owner id':
            entry.delete(0,'end')
            entry.config(bootstyle='primary')

    def on_focus_out(e):
        if entry.get()=='':
            entry.insert(0,'owner id')
            entry.config(bootstyle='primary')

    entry = tb.Entry(win,bootstyle='primary',font=('Arial',15))


    entry.insert(0,'owner id')      #initial placeholder
    entry.bind('<FocusIn>',on_entry_click)      #widget.bind('<FocusIn>,function_name)
    entry.bind('<FocusOut>',on_focus_out)       #widget.bind('<eventType>',function_name)
    entry.place(x=880,y=100)

    def on_entryclick(p):
        if entry1.get()=='Password':
            entry1.delete(0,'end')
            entry1.config(bootstyle='primary',show='*')

    def on_focusout(p):
        if entry1.get()=='':
            entry1.insert(0,'Password')
            entry1.config(bootstyle='primary',show='')
    entry1= tb.Entry(win,bootstyle='primary',font=('Arial',15))

    entry1.insert(0,'Password')
    entry1.bind('<FocusIn>',on_entryclick)
    entry1.bind('<FocusOut>',on_focusout)
    entry1.place(x=880,y=150)

    def on_emailclick(e):
        if entry2.get()=='Enter Email':
            entry2.delete(0,'end')
            entry2.config(bootstyle='primary')

    def on_focusout1(e):
        if entry2.get()=='':
            entry2.insert(0,'Enter Email')
            entry2.config(bootstyle='primary')
    entry2 = tb.Entry(win,bootstyle='primary',font=('Arial',15))

    entry2.insert(0,'Enter Email')
    entry2.bind('<FocusIn>',on_emailclick)
    entry2.bind('<FocusOut>',on_focusout1)
    entry2.place(x=880,y=200)



    button = Button(win,text='SIGN UP',font=('Arial',13),width=8,height=1,command=register)
    button.place(x=880,y=250)


    btn = Button(win,text='SIGNOUT',font=('Arial',13),command=win.destroy,height=1,width=8)
    btn.place(x=1000,y=250)

    btn1 = Button(win,text='Aready had an account',font=('Arial',12,'underline'),fg='white',bg='black',command=win.destroy)
    btn1.place(x=880,y=300)
    win.mainloop()

