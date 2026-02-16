import ttkbootstrap as tb

app = tb.Window(themename="flatly")

# create a custom style
style = tb.Style()
style.configure("Custom.TLabelframe", background="lightblue")
style.configure("Custom.TLabelframe.Label", background="lightblue")  # for the label text area

# apply the style
lf = tb.LabelFrame(app, text="My Frame", width=300, height=200, style="Custom.TLabelframe")
lf.pack(padx=20, pady=20)

lf.pack_propagate(False)

app.mainloop()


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
        query = "UPDATE customers SET name=?, number=?, email=?, address=? WHERE id=?"
        connection.cur.execute(query, (name, number, email, address, selected))
        connection.con.commit()
        populatetable()
        messagebox.showinfo("Success", "Customer updated", parent=cus)
    except Exception as e:
        print(e)
        messagebox.showerror("Error", "Could not update", parent=cus)


def add_to_bill():
    productid = entry_pid.get()
    productname = entry_pname.get()
    rate = entry_prate.get()
    quantity = entry_pquantity.get()
    orderid = "ORD001"  # Optional: Generate this dynamically later

    if not productid or not productname or not rate or not quantity:
        messagebox.showerror("Error", "Please fill all product details")
        return

    try:
        total = float(rate) * int(quantity)
        data = (productid, productname, quantity, rate, orderid)

        q = 'INSERT INTO cart(productid, productname, quantity, rate, orderid) VALUES (?, ?, ?, ?, ?)'
        connection.cur.execute(q, data)
        connection.con.commit()

        messagebox.showinfo("Success", "Item added to cart")

        # Also add to text area
        line = f"{productname:<25}{rate:<15}{quantity:<15}{total:<10}\n"
        text.insert(END, line)

    except Exception as e:
        print(e)
        messagebox.showerror("Error", "Error in insertion")




"def generate_bill():
    try:
        order_id = "order001"
        
        # Clear the text area
        text.delete("1.0", "end")

        # Header
        text.tag_configure("center", justify='center', font=('Arial', 16, 'bold'))
        text.insert("1.0", "Royal Telecom\n", "center")
        text.insert("end", "\n")
        
        # Customer info
        cname = entry_name.get()
        cnum = entry_num.get()
        text.insert("end", f"Customer Name : {cname}\n")
        text.insert("end", f"Phone Number  : {cnum}\n")
        text.insert("end", "-" * 70 + "\n")

        # Table Header
        text.insert("end", f"{'Product Name':<25}{'Rate':<15}{'Quantity':<10}{'Total':<10}\n")
        text.insert("end", "-" * 70 + "\n")

        # Fetch cart data
        q = "SELECT productname, rate, quantity FROM cart WHERE orderid = ?"
        result = connection.cur.execute(q, (order_id,))
        rows = result.fetchall()

        grand_total = 0
        for row in rows:
            pname, rate, qty = row
            total = int(rate) * int(qty)
            grand_total += total
            text.insert("end", f"{pname:<25}{rate:<15}{qty:<10}{total:<10}\n")

        # Footer
        text.insert("end", "-" * 70 + "\n")
        text.insert("end", f"{'':<50}Grand Total : {grand_total}\n")

    except Exception as e:
        print(e)
        messagebox.showerror("Error", "Could not generate bill")


