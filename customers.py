from tkinter import *
import ttkbootstrap as tb
from tkinter import messagebox
import connection
from PIL import Image, ImageTk 
def cuswin():
    cus = Toplevel()
    cus.title('Customer managment')
    cus.state('zoomed')
    # cus.config(bg='seashell2')

    #------------------------populate table-----------------------------
    def populatetable():
        tree.delete(*tree.get_children())
        r = 'select * from customers'
        result=connection.cur.execute(r)
        for row in result:
            tree.insert('',END,iid=row[0],values=(row[0],row[1],row[2],row[3],row[4]))

    #-----------------defining register to getdata into the db--------------------
    def register():
        name = entry_name.get()
        number = entry_number.get()
        email = entry_mail.get()
        address = entry_address.get()
        if name == '' or name.lower()=='enter customer name':
            messagebox.showerror('Error','please enter valid name',parent=cus)
            return
        if number == '' or number.lower()=='enter mobile number':
            messagebox.showerror('Error','please enter a valid number',parent=cus)
            return
        try:
            int(number)
        except ValueError:
            messagebox.showerror('Error','number must be in integer',parent=cus) 
            return   
        if email == '' or email.lower() == ('enter email'):
            messagebox.showerror('Error','please enter valid email',parent=cus)
            return

        
        if address == '' or address.lower()=='enter customer address':
            messagebox.showerror('Error','enter address',parent=cus)
            return
        data = (name,number,email,address)   
        print(data)
        try:
            r = 'insert into customers(name,number,email,address) values(?,?,?,?)'
            connection.cur.execute(r,data)
            connection.con.commit()
            messagebox.showinfo('Success','Customer details added successfully',parent=cus)
            populatetable()
        
        except Exception as e:
            print(e)
            messagebox.showerror('Error','Error in insertion',parent=cus)
            


    #------------------------------labels------------------------------------

    l = tb.Label(cus,text=' Customer  Management  ',bootstyle="cosmo",width=23,font=('Arial',30,'italic','bold'))
    l.place(x=650,y=400)

    l1 = tb.Label(cus,text='Customer Name',bootstyle='cyborg',font=('Arial',20))
    l1.place(x=10,y=400)

    l2 = tb.Label(cus,text='Mobile Number',bootstyle='cyborg',font=('Arial',20))
    l2.place(x=10,y=450)

    l3 = tb.Label(cus,text='Email ',bootstyle='cyborg',font=('Arial',20))
    l3.place(x=10,y=500)

    l4 = tb.Label(cus,text='Address',bootstyle='cyborg',font=('Arial',20))
    l4.place(x=10,y=550)
    #----------------------------Entries------------------------------------------

    def on_cusname(e):
        if entry_name.get()=='Enter Customer Name':
            entry_name.delete(0,'end')
            entry_name.config(bootstyle='cyborg')

    def on_cusout(e):
        if entry_name.get()=='':
            entry_name.insert(0,'Enter Customer Name')
            entry_name.config(bootstyle='cyborg')

    entry_name = tb.Entry(cus,font=('Arial',15),bootstyle='primary')
    entry_name.insert(0,'Enter Customer Name')
    entry_name.bind('<FocusIn>',on_cusname)
    entry_name.bind('<FocusOut>',on_cusout)
    entry_name.place(x=250,y=400)

    def on_cusnum(e):
        if entry_number.get()=='Enter Mobile Number':
            entry_number.delete(0,'end')
            entry_number.config(bootstyle='cyborg')

    def on_numout(e):
        if entry_number.get()=='':
            entry_number.insert(0,'Enter Mobile Number')
            entry_number.config(bootstyle='cyborg')

    entry_number = tb.Entry(cus,font=('Arial',15),bootstyle='primary')
    entry_number.insert(0,'Enter Mobile Number')
    entry_number.bind('<FocusIn>',on_cusnum)
    entry_number.bind('<FocusOut>',on_numout)
    entry_number.place(x=250,y=450)

    def on_cusmail(e):
        if entry_mail.get()=='Enter Email':
            entry_mail.delete(0,'end')
            entry_mail.config(bootstyle='cyborg')

    def on_mailout(e):
        if entry_mail.get()=='':
            entry_mail.insert(0,'Enter Email')
            entry_mail.config(bootstyle='cyborg')

    entry_mail = tb.Entry(cus,font=('Arial',15),bootstyle='primary')
    entry_mail.insert(0,'Enter Email')
    entry_mail.bind('<FocusIn>',on_cusmail)
    entry_mail.bind('<FocusOut>',on_mailout)
    entry_mail.place(x=250,y=500)

    def on_address(e):
        if entry_address.get()=='Enter Customer Address':
            entry_address.delete(0,'end')
            entry_address.config(bootstyle='cyborg')

    def on_addressout(e):
        if entry_address.get()=='':
            entry_address.insert(0,'Enter Customer Address')
            entry_address.config(bootstyle='cyborg')

    entry_address = tb.Entry(cus,font=('Arial',15),bootstyle='primary')
    entry_address.insert(0,'Enter Customer Address')
    entry_address.bind('<FocusIn>',on_address)
    entry_address.bind('<FocusOut>',on_addressout)
    entry_address.place(x=250,y=550)
    #----------------------search entry--------------------------
    def on_search(e):
        if entry_search.get()=='Enter something for search':
            entry_search.delete(0,'end')
            entry_search.config(fg='black')

    def on_searchout(e):
        if entry_search.get()=='':
            entry_search.insert(0,'Enter something for search')
            entry_search.config(fg='grey')
    entry_search = tb.Entry(cus,font=("Arial",10),width=25,bootstyle='info')
    entry_search.insert(0,'Enter something for search') 
    entry_search.bind('<FocusIn>',on_search)
    entry_search.bind('<FocusOut>',on_searchout)
    entry_search.place(x=630,y=0)
    
    #-----------------------search fn---------------------
    def search():
        s = entry_search.get().lower()
        treeselect=[]
        for row in tree.get_children():
            if s in tree.item(row)['values']:
                treeselect.append(row)
        if treeselect:
            tree.selection_set(treeselect) 
        else:
            messagebox.showwarning('Caution','Not Found',parent=cus)   

     
    #-------------------search button---------------------
    button=tb.Button(cus,text='Search',bootstyle='success',width=10,command=search)
    button.place(x=830,y=0)

    #---------------------------refresh----------------------------
    button1 = tb.Button(cus,text='Refresh',bootstyle='success',width=10,command=populatetable)
    button1.place(x=920,y=0)

    #--------------------customer treeview---------------------
    treeframe = Frame(cus,height=300,width=900)
    treeframe.pack(pady=30,fill='x')
    cols = ('id','name','number','email','address')
    tree = tb.Treeview(treeframe,column=cols,show='headings',height=15,bootstyle='primary')
    for col in cols:
        tree.heading(col,text=col)
        tree.column(col,width=100,anchor='center')
    tree.pack(pady=10,fill='x',padx=20)
    vscroll = tb.Scrollbar(treeframe,orient='vertical',command=tree.yview)
    vscroll.pack(side='right',fill='y')
    tree.configure(yscrollcommand=vscroll.set)
    
    populatetable()


    #------------------------delete fn------------------------------
    def selected_delete():
        selected=tree.focus()
        if selected:
            try:
                query='delete from customers where id=?'
                connection.cur.execute(query,(selected,))
                connection.con.commit()
                messagebox.showinfo('Success','row deleted successfuly',parent=cus)
                populatetable()
            except Exception as e:
                print(e)
                messagebox.showerror('Error','unable to delete')
        else:
            messagebox.showwarning('Selection error','please select the row to delete',parent=cus)
    
    #---------------------------clear-----------------------------
    def clr():
            entry_name.delete(0,'end')
            entry_number.delete(0,'end')
            entry_mail.delete(0,'end')
            entry_address.delete(0,'end')

    


    #--------------------------------------------------------------
    def fill_entries_from_selection(e):
        selected = tree.focus()
        if selected:
            data = tree.item(selected)['values']
            entry_name.delete(0, 'end')
            entry_name.insert(0, data[1])
            entry_number.delete(0, 'end')
            entry_number.insert(0, data[2])
            entry_mail.delete(0, 'end')
            entry_mail.insert(0, data[3])
            entry_address.delete(0, 'end')
            entry_address.insert(0, data[4])
    tree.bind("<<TreeviewSelect>>", fill_entries_from_selection)

    def update_data():
        selected = tree.focus()
        if not selected:
            messagebox.showerror("Error", "Please select a row to update", parent=cus)
            return
    
        name = entry_name.get()
        number = entry_number.get()
        email = entry_mail.get()
        address = entry_address.get()
        try:
            int(number)
        except ValueError:
            messagebox.showerror("Error", "Phone number must be numeric", parent=cus)
            return
        if '@' not in email or '.' not in email:
            messagebox.showerror("Error", "Enter a valid email address", parent=cus)
            return

        
        try:
            query = "UPDATE customers SET name=?, number=?, email=?, address=? WHERE id=?"
            connection.cur.execute(query, (name, number, email, address, selected))
            connection.con.commit()
            populatetable()
            messagebox.showinfo("Success", "Customer updated", parent=cus)
        except Exception as e:
            print(e)
            messagebox.showerror("Error", "Could not update", parent=cus)

    #----------------------Buttons---------------------------------

    btn = tb.Button(cus,text='Submit',bootstyle='success',width=10,command=register)
    btn.place(x=250,y=600)

    btn1 = tb.Button(cus,text='Delete',bootstyle='success',width=10,command=selected_delete)
    btn1.place(x=380,y=600)

    btn2 = tb.Button(cus,text='Update',bootstyle='success',width=10,command=update_data)
    btn2.place(x=536,y=0)

    btn3 = tb.Button(cus,text='Clear',bootstyle='success',width=10,command=clr)
    btn3.place(x=380,y=640)

    btn3 = tb.Button(cus,text='Exit',bootstyle='success',width=10,command=cus.destroy)
    btn3.place(x=250,y=640)
    cus.mainloop()
# cuswin()