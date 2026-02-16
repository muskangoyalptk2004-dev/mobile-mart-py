from tkinter import *
import ttkbootstrap as tb
from tkinter import messagebox
import connection

def prowin():

    pro = Toplevel()
    pro.title('product managment')
    pro.state('zoomed')
    pro.config(bg='lightyellow2')

    l = tb.Label(pro,text=' PRODUCT  MANAGEMENT  ',bootstyle="cosmo",width=25,font=('Arial',30,'italic','bold'))
    l.place(x=600,y=500)

    #----------------------populate table-------------------------------------

    def populate_table():
        tree.delete(*tree.get_children())
        q = "select * from product"
        result=connection.cur.execute(q)
        for row in result:
            tree.insert('',END,iid=row[0],values=(row[0],row[1],row[2],row[3],row[4],row[5]))

    #--------------------defining register to get data into the db-----------------------

    def register_1():
        productname = entry_product.get()
        price = entry1.get()
        quantity = entry2.get()
        description = entry_des.get()
        productid = entry_productid.get()
        if productname == "" or productname.lower() == "enter product name":
                messagebox.showerror("Error", "Please enter a valid product name",parent=pro)
                return
        if price == "" or price.lower() == "enter price":
            messagebox.showerror('Error','please enter valid price',parent=pro)
            return
        try:
            float(price)
        except ValueError:
            messagebox.showerror('Error','price must be in numeric',parent=pro)
            return
        if quantity == "" or quantity.lower()=='enter quantity':
            messagebox.showerror('Error','please enter valid quantity',parent=pro)
            return
        try:
            int(quantity)
        except ValueError:
            messagebox.showerror('Error','quantity must be in integer',parent=pro)
            return
        if productid == "" or productid.lower()=='enter product id':
            messagebox.showerror('Error','please enter valid product id',parent=pro)
            return
        try:
            int(productid)
        except ValueError:
            messagebox.showerror('Error','id must be in integer',parent=pro)
            return

        data = (productname,price,quantity,description,productid)
        print(data)
        try:
            p='insert into product(productname,price,quantity,description,productid) values(?,?,?,?,?)'
            connection.cur.execute(p, data)
            connection.con.commit()     #commit s used to save data
            messagebox.showinfo("Success","product added successfully",parent=pro)
            populate_table()        #calling populate table to get these data into the treeview
        except Exception as e:
            print(e)
            messagebox.showerror('Error','Error in insertion',parent=pro)

    #----------------product-------------------------

    l1 = tb.Label(pro,text=' Product Name ',font=('Arial',15),bootstyle='cosmo')
    l1.place(x=10,y=420)

    label = tb.Label(pro,text='Product Id',font=('Arial',15),bootstyle='cosmo')
    label.place(x=20,y=620)

    def on_product(e):
        if entry_productid.get()=="Enter Product Id":
            entry_productid.delete(0,'end')
            entry_productid.config(bootstyle='cosmo')

    def on_pout(e):
        if entry_productid.get()=='':
            entry_productid.insert(0,'Enter Product Id')
            entry_productid.config(bootstyle='cosmo')

    entry_productid = tb.Entry(pro,font=('Arial',15),bootstyle='info')
    entry_productid.insert(0,'Enter Product Id')
    entry_productid.bind('<FocusIn>',on_product)
    entry_productid.bind('<FocusOut>',on_pout)
    entry_productid.place(x=180,y=620)

    def on_entry_click(e):
        if entry_product.get()=='Enter Product Name':
            entry_product.delete(0,'end')
            entry_product.config(bootstyle='cosmo')

    def on_focus_out(e):
        if entry_product.get()=='':
            entry_product.insert(0,'Enter Product Name')
            entry_product.config(bootstyle='cosmo')
    entry_product = tb.Entry(pro,font=('Arial',15),bootstyle="info")


    entry_product.insert(0,'Enter Product Name')      
    entry_product.bind('<FocusIn>',on_entry_click)      
    entry_product.bind('<FocusOut>',on_focus_out)       
    entry_product.place(x=180,y=420)

    #-------------------price--------------------------

    l2 = tb.Label(pro,text='Price',font=('Arial',15),bootstyle='cosmo')
    l2.place(x=20,y=470)

    def on_entryclick(e):
        if entry1.get()=='Enter Price':
            entry1.delete(0,'end')
            entry1.config(bootstyle='primary')

    def focus_out(e):
        if entry1.get()=='':
            entry1.insert(0,'Enter Price')
            entry1.config(bootstyle='primary')
    entry1 = tb.Entry(pro,font=('Arial',15),bootstyle="info")

    entry1.insert(0,'Enter Price')
    entry1.bind('<FocusIn>',on_entryclick)
    entry1.bind('<FocusOut>',focus_out)
    entry1.place(x=180,y=470)
    #------------------------quantity---------------------------

    l3 = tb.Label(pro,text='Quantity',font=('Arial',15),bootstyle='cosmo')
    l3.place(x=20,y=520)

    def entry(e):
        if entry2.get()=='Enter Quantity':
            entry2.delete(0,'end')
            entry2.config(bootstyle='primary')
    def out(e):
        if entry2.get()=='':
            entry2.insert(0,'Enter Quantity')
            entry2.config(bootstyle='primary')

    entry2 = tb.Spinbox(pro,from_=1,to=100,font=('Arial',15),bootstyle="info")

    entry2.insert(0,'Enter Quantity')
    entry2.bind('<FocusIn>',entry)
    entry2.bind('<FocusOut>',out)
    entry2.place(x=180,y=520)

    #---------------------decription----------------------------

    l4 = tb.Label(pro,text='Description',font=('Arial',15),bootstyle='cosmo')
    l4.place(x=20,y=570)
    def des(e):
        if entry_des.get()=='Enter Description':
            entry_des.delete(0,'end')
            entry_des.config(bootstyle='primary')

    def on_des(e):
        if entry_des.get()=='':
            entry_des.insert(0,'Enter Description')
            entry_des.config(bootstyle='primary')
    entry_des = tb.Entry(pro,font=("Arial",15),bootstyle='info')
    entry_des.insert(0,'Enter Description')
    entry_des.bind('<FocusIn>',des)
    entry_des.bind('<FocusOut>',on_des)

    entry_des.place(x=180,y=570)
    #-----------------------search entry---------------------------------
    def on_search(e):
        if entry_search.get()=='Enter something for search':
            entry_search.delete(0,'end')
            entry_search.config(bootstyle='primary')

    def on_searchout(e):
        if entry_search.get()=='':
            entry_search.insert(0,'Enter something for search')
            entry_search.config(bootstyle='primary')
    entry_search = tb.Entry(pro,font=("Arial",10),width=25,bootstyle='info')
    entry_search.insert(0,'Enter something for search') 
    entry_search.bind('<FocusIn>',on_search)
    entry_search.bind('<FocusOut>',on_searchout)
    entry_search.place(x=620,y=0)
    #------------------------search fn---------------------------------------
    def search_product():
        s = entry_search.get().lower()      #it reads the search term from entry_search
        treeselect=[]
        for row in tree.get_children():     #loops through all rows of the tree
            if s in tree.item(row)['values']:   #if the search term s exactly matches any value in the row, it adds the row to a selection list
                treeselect.append(row)
            
        if treeselect:
            tree.selection_set(treeselect)  #highlights those rows with tree.selection_set(treeselect)
        else:
                messagebox.showwarning('cautuion','not found',parent=pro)

    #-------------------------delete fn------------------------------------

    def delete_selected():
        selected = tree.focus() #to focus on the selected item
        if selected:
            try:
                query='delete from product where id=?'
                connection.cur.execute(query,(selected,))
                connection.con.commit()
                messagebox.showinfo('Success','selected row deleted successfuly',parent=pro)
                populate_table()
            except Exception as e:
                print(e)
                messagebox.showerror('Error','unable to delete',parent=pro)
        else:
            messagebox.showwarning('Selection error','please select any row to be deleted',parent=pro)

    #------------------------clear-------------------------------------------------
    def clr():
        entry_product.delete(0,'end')
        entry1.delete(0,'end')
        entry_des.delete(0,'end')
        entry2.delete(0,'end')
        entry_productid.delete(0,'end')

    
    
    #---------------------- creating Treeview---------------------------------------
    treeframe = Frame(pro,height=150,width=900)
    treeframe.pack(pady=30,fill='x')
    cols = ("id","productname","price","quantity","description","productid")
    tree = tb.Treeview(treeframe,column=cols,show='headings',height=16,bootstyle='danger')
    for col in cols:
        tree.heading(col,text=col)
        tree.column(col,width=100,anchor='center')
    
    tree.pack(pady=5,fill='x',padx=10)
    vscroll=tb.Scrollbar(treeframe, orient='vertical',command=tree.yview)
    vscroll.pack(side='right',fill='y')
    tree.configure(yscrollcommand=vscroll.set)
    
    populate_table()   # calling populate function

    def fill_entries_from_selection(e):
        selected = tree.focus()
        if selected:
            data=tree.item(selected)['values']
            entry_product.delete(0,'end')
            entry_product.insert(0,data[1])
            entry_productid.delete(0,'end')
            entry_productid.insert(0,data[5])
            
            entry1.delete(0,'end')
            entry1.insert(0,data[2])
            entry2.delete(0,'end')
            entry2.insert(0,data[3])
            entry_des.delete(0,'end')
            entry_des.insert(0,data[4])
    tree.bind("<<TreeviewSelect>>", fill_entries_from_selection)

    def update_data():
        selected = tree.focus()
        if not selected:
            messagebox.showerror("Error", "Please select a row to update", parent=pro)
            return
        productid =entry_productid.get()
        productname=entry_product.get()
        price=entry1.get()
        quantity=entry2.get()
        description=entry_des.get()
        
        try:
            int(productid)
        except ValueError:
            messagebox.showerror('Error','product id must be in integer', parent=pro)
            return

        try:
            int(price)
        except ValueError:
            messagebox.showerror('Error','price must be in numeric', parent=pro)
            return

        try:
            int(quantity)
        except ValueError:
            messagebox.showerror('error','quantity must be in integer', parent=pro)
            return       
        
        try:
            query = "UPDATE product SET productid=?, productname=?, price=?, quantity=?, description=? WHERE id=?"
            connection.cur.execute(query, (productid, productname, price, quantity, description, selected))
            connection.con.commit()
            populate_table()
            messagebox.showinfo("Success", "Product updated", parent=pro)
        except Exception as e:
            print(e)
            messagebox.showerror("Error", "Could not update", parent=pro)



    

    #--------------------creating buttons for our window---------------------------

    btn_submit = tb.Button(pro, text="Submit", bootstyle="success", command=register_1,width=8)
    btn_submit.place(x=180, y=670)

    btn1 = tb.Button(pro,text='Exit',bootstyle='success',command=pro.destroy,width=8)
    btn1.place(x=260,y=670)

    btn3 = tb.Button(pro,text=' Delete  ',bootstyle='success',command=delete_selected)
    btn3.place(x=970,y=0)

    btn4 = tb.Button(pro,text=' Update  ',bootstyle='success',command=update_data)
    btn4.place(x=540,y=0)

    btn5 = tb.Button(pro,text='    Search ',bootstyle='success',command=search_product)
    btn5.place(x=820,y=0)

    button = tb.Button(pro,text='Refresh',bootstyle='success',command=populate_table)
    button.place(x=900,y=0)

    btn6 = tb.Button(pro,text='Clear',bootstyle='success',command=clr,width=8)
    btn6.place(x=340,y=670)

    pro.mainloop()

# prowin()
