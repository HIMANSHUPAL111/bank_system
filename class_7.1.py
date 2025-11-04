from tkinter import Tk,Label,Frame,Entry,Button,messagebox,END,Toplevel,Text,simpledialog,filedialog
from tkinter.ttk import Combobox,Style,Treeview,Scrollbar
import time
from PIL import Image,ImageTk # pip install pillow on cmd or terimal
import random
import generator
import sqlite3
import mailing
from tkcalendar import Calendar
from datetime import date
import os,shutil
import re

generator.generate_tables()

list_logos=['logo.jpg','logo1.jpg','logo2.png',
            'logo3.jpg','logo4.jpg','logo5.png']

#create root window
root=Tk()

#making  root window 
root.state('zoomed')
root.resizable(width=False,height=False)
root.configure(bg='powder blue')


#To update time after each 1 sec
def update_time():
    dt=time.strftime("%A,%d-%b-%y %r") # add emoji time or clock
    lbl_dt.config(text=dt)
    root.after(1000,update_time)


def update_logo():
    logo=random.choice(list_logos)
    img=Image.open(logo).resize((300,150))
    img_pil=ImageTk.PhotoImage(img,master=root)
    lbl_logo.configure(image=img_pil)
    lbl_logo.image=img_pil
    root.after(1000,update_logo)

def fp_frame():
    def call_main_frame():
        frm.destroy()
        main_frame()

    frm=Frame(root,highlightbackground='black',highlightthickness=2)
    frm.configure(bg='#98FF98')
    frm.place(relx=0,rely=.15,relwidth=1,relheight=.75)

    lbl_wel=Label(frm,text='🔑ACN',font=('arial',20,'bold'),bg='red',fg='white')
    lbl_wel.place(relx=.3,rely=.1)

    btn_back=Button(frm,text='🔙',bg='beige',command=call_main_frame,
                       font=('arial',22,'bold'),bd=5)
    btn_back.place(relx=0,rely=0)

    lbl_acn=Label(frm,text='🔑ACN',font=('arial',20,'bold'),
                  bg='brown',fg='white')
    lbl_acn.place(relx=.3,rely=.1)

    e_acn=Entry(frm,font=('arial',20,'bold'),bd=5)
    e_acn.place(relx=.4,rely=.1)
    e_acn.focus()

    lbl_email=Label(frm,text='Email',font=('arial',20,'bold'),
                    bg='brown',fg='white')
    lbl_email.place(relx=.3,rely=.2)

    e_email=Entry(frm,font=('arial',20,'bold'),bd=5)
    e_email.place(relx=.4,rely=.2)
    
    lbl_adhar=Label(frm,text='Adhar',font=('arial',20,'bold'),
                    bg='brown',fg='white')
    lbl_adhar.place(relx=.3,rely=.3)

    e_adhar=Entry(frm,font=('arial',20,'bold'),bd=5)
    e_adhar.place(relx=.4,rely=.3)
 
    btn_otp=Button(frm,text='Send otp',bg='powder blue',
                       font=('arial',15,'bold'),bd=5)
    btn_otp.place(relx=.45,rely=.4)

    btn_reset=Button(frm,text='Reset',bg='powder blue',
                       font=('arial',15,'bold'),bd=5)
    btn_reset.place(relx=.55,rely=.4)

def customer_frame(cust_tup):
    frm=Frame(root,highlightbackground='black',highlightthickness=2)   # create customer frame container
    frm.configure(bg='lavender')             # configure background color
    frm.place(relx=0,rely=.17,relwidth=1,relheight=.74)  # position frame under top area

    def logout():
        frm.destroy()                       # NOTE: missing parentheses - this references the function but does not call; should be frm.destroy()
        main_frame()                       # navigate back to main login frame

# view details window
    def viewdetails():
                                                                            
        ifrm = Frame(frm, highlightbackground='black', highlightthickness=2)     # Create inner frame for view details section with black border
        ifrm.place(relx=.1, rely=.18, relwidth=.8, relheight=.7)                 # Position the inner frame within customer frame 
        ifrm.configure(bg='white')                                               # Set background color to white       
        lbl_title = Label(ifrm, text='🔍 Customer Account Details', 
                        font=('arial', 16, 'bold'), fg='purple', bg='white')        # Create title label for the view details section
       
        lbl_title.pack(pady=10)                                                      # Pack title with vertical padding

        # Fetch customer data from database
        conobj = sqlite3.connect(database='bankap.sqlite')  # Connect to SQLite database
        curobj = conobj.cursor()  # Create cursor object for executing queries
        query = 'select * from account where acno=?'  # SQL query to select all account details
        curobj.execute(query, (cust_tup[0],))  # Execute query with account number parameter
        tup = curobj.fetchone()  # Fetch the first row of results
        conobj.close()  # Close database connection
        details_frame = Frame(ifrm, bg='white')      # Create a frame for better organization of details
        details_frame.pack(pady=20, padx=50, fill='both', expand=True)  # Pack details frame with padding and allow it to expand
    # Format details with proper alignment - create list of tuples (label, value)

        details_data = [
            ("Account Number:", tup[0]),  
            ("Customer Name:", tup[1]),   
            ("Email:", tup[5]),          
            ("Mobile:", tup[6]),         
            ("Balance:", f"₹{tup[7]:,.2f}"),  
            ("Address:", tup[8]),        
            ("Aadhar:", tup[3]),          
            ("PAN:", tup[4]),             
            ("Date of Birth:", tup[9]),  
            ("Account Open Date:", tup[10]),  
            ("Account Type:", tup[11])   
        ]

        # Display details in a formatted way using grid layout
        for i, (label, value) in enumerate(details_data):  # Loop through each detail with index
            # Create label for field name (left column)
            lbl_field = Label(details_frame, text=label, font=('arial', 12, 'bold'), 
                            bg='white', fg='darkblue', anchor='w', width=18)
            # Place label in grid - row i, column 0, left-aligned with padding
            lbl_field.grid(row=i, column=0, sticky='w', pady=5, padx=(0, 10))
            
            # Create label for field value (right column)
            lbl_value = Label(details_frame, text=value, font=('arial', 12), 
                            bg='white', fg='black', anchor='w', width=30)
            # Place value in grid - row i, column 1, left-aligned with padding
            lbl_value.grid(row=i, column=1, sticky='w', pady=5)

        # Add a close button to exit the view details screen
        btn_close = Button(ifrm, text='Close', bg='red', fg='white', 
                        font=('arial', 12, 'bold'), bd=3,
                        command=lambda: ifrm.destroy())  # Lambda function to destroy the inner frame
        # Pack close button with vertical padding
        btn_close.pack(pady=20)
# edit details window
    def editdetails():
        ifrm=Frame(frm,highlightbackground='black',highlightthickness=2)   # create inner frame for edit details
        ifrm.place(relx=.1,rely=.18,relwidth=.8,relheight=.7)             # position it
        ifrm.configure(bg='white')               # set white background

        lbl_title=Label(ifrm,text='This is edit details Screen...',font=('arial',13,'bold'),fg='purple',bg='white')   # label for edit area
        lbl_title.pack()   # pack into the frame

        def reset_details():         # for reset the deatils from reset button
            e_name.delete(0,END)    # clear name entry
            e_email.delete(0,END)   # clear email entry
            e_mob.delete(0,END)     # clear mobile entry
            e_pass.delete(0,END)    # clear password entry
            e_adhar.delete(0,END)   # clear adhar entry
            e_pan.delete(0,END)     # clear pan entry
            e_adr.delete(0,END)     # clear address entry
            e_name.delete(0,END)    # clear name entry again (redundant)

        conobj=sqlite3.connect(database='bankap.sqlite')  # connect to database
        curobj=conobj.cursor()  # create cursor
        query='select * from account where acno=?'  # query to get current account details
        curobj.execute(query,(cust_tup[0],))  # execute query
        tup=curobj.fetchone()  # fetch result
        conobj.close()  # close connection

        def edit_db():
            uname=e_name.get()                # read name from entry
            uemail=e_email.get()              # read email from entry
            umob=e_mob.get()                  # read mobile number
            uadr=e_adr.get()                  # read address
            uadhar=e_adhar.get()              # read adhar input
            upan=e_pan.get()                  # read PAN input
            upass=e_pass.get()                # read password

            conobj=sqlite3.connect(database='bankap.sqlite')  # open DB connection
            curobj=conobj.cursor()                            # get cursor
            query='update account set name=?,password=?,adhar=?,mob=?,email=?,pan=?,adr=? where acno=?'  # update query with placeholders
            curobj.execute(query,(uname,upass,uadhar,umob,uemail,upan,uadr,cust_tup[0]))  # execute update
            conobj.commit()                                   # commit transaction
            conobj.close()                                    # close DB connection

            messagebox.showinfo('Edit Details','Details updated successfully')  # inform user of success
            
        # name field
        lbl_name=Label(ifrm,text='Name',font=('arial',13,'bold'),bg='white')  # label for name
        lbl_name.place(relx=.1,rely=.1)      # place label
        e_name=Entry(ifrm,bd=5,font=('arial',15))  # entry for name
        e_name.focus()                        # focus on name
        e_name.place(relx=.1,rely=.16)       # place entry

        # email field
        lbl_email=Label(ifrm,text='Email',font=('arial',15,'bold'),bg='white')  # label for email
        lbl_email.place(relx=.1,rely=.3)     # place label
        e_email=Entry(ifrm,bd=5,font=('arial',15))  # entry for email
        e_email.place(relx=.1,rely=.37)      # place entry

        # mobile number
        lbl_mob=Label(ifrm,text='Mob',font=('arial',15,'bold'),bg='white')  # label for mobile
        lbl_mob.place(relx=.1,rely=.5)       # place label
        e_mob=Entry(ifrm,bd=5,font=('arial',15))  # entry for mobile
        e_mob.place(relx=.1,rely=.57)        # place entry

        # address field
        lbl_adr=Label(ifrm,text='Adress',font=('arial',15,'bold'),bg='white')  # label for address
        lbl_adr.place(relx=.5,rely=.5)       # place label
        e_adr=Entry(ifrm,bd=5,font=('arial',15))  # entry address
        e_adr.place(relx=.5,rely=.57)        # place entry

        # adhar field
        lbl_adhar=Label(ifrm,text='Adhar',font=('arial',13,'bold'),bg='white')  # label aadhar
        lbl_adhar.place(relx=.5,rely=.1)     # place label
        e_adhar=Entry(ifrm,bd=5,font=('arial',15))  # entry aadhar
        e_adhar.place(relx=.5,rely=.16)      # place entry

        # pan field
        lbl_pan=Label(ifrm,text='PAN',font=('arial',15,'bold'),bg='white')  # label pan
        lbl_pan.place(relx=.5,rely=.3)       # place label
        e_pan=Entry(ifrm,bd=5,font=('arial',15))  # entry pan
        e_pan.place(relx=.5,rely=.37)        # place entry

        # pass field
        lbl_pass=Label(ifrm,text='Pass',font=('arial',15,'bold'),bg='white')  # label password
        lbl_pass.place(relx=.1,rely=.7)      # place label
        e_pass=Entry(ifrm,bd=5,font=('arial',15))  # entry password
        e_pass.place(relx=.1,rely=.75)       # place entry

        # Pre-populate fields with current data
        e_name.insert(0,tup[1])    # insert current name
        e_email.insert(0,tup[5])   # insert current email
        e_mob.insert(0,tup[6])     # insert current mobile
        e_pan.insert(0,tup[4])     # insert current pan
        e_adhar.insert(0,tup[3])   # insert current adhar
        e_adr.insert(0,tup[8])     # insert current address
        e_pass.insert(0,tup[2])    # insert current password

        # save and reset buttons
        btn_update=Button(ifrm,bd=5,font=('arial',15),text='Update',bg='powder blue',command=edit_db)  # Update button triggers edit_db()
        btn_update.place(relx=.51,rely=.72)  # place Update button
        btn_reset=Button(ifrm,bd=5,font=('arial',15),text='Reset',bg='powder blue',command=reset_details)  # Reset button
        btn_reset.place(relx=.61,rely=.72)  # place Reset button

    def deposits():
        ifrm=Frame(frm,highlightbackground='black',highlightthickness=2)   # create deposit inner frame
        ifrm.place(relx=.1,rely=.18,relwidth=.8,relheight=.7)             # position
        ifrm.configure(bg='white')               # white background

        def deposit_db():
            uamt=float(e_amt.get())  # get deposit amount from entry
            conobj=sqlite3.connect(database='bankap.sqlite')  # connect to database
            curobj=conobj.cursor()  # create cursor
            query='select bal from account where acno=?'  # query to get current balance
            curobj.execute(query,(cust_tup[0],))  # execute query
            ubal=curobj.fetchone()[0]  # fetch current balance
            conobj.close()  # close connection

            conobj=sqlite3.connect(database='bankap.sqlite')  # reconnect to database
            curobj=conobj.cursor()  # create cursor
            query1='update account set bal=bal+? where acno=?'  # update query to add amount to balance
            query2='insert into txn_history values(?,?,?,?,?,?)'  # insert query for transaction history
            curobj.execute(query1,(uamt,cust_tup[0]))  # execute balance update
            curobj.execute(query2,(None,cust_tup[0],uamt,'CR.',ubal+uamt,time.strftime("%d-%m-%Y %r")))  # execute transaction history insert
            conobj.commit()  # commit transaction
            conobj.close()  # close connection
            messagebox.showinfo("Deposit",f"Amount {uamt} deposited ,Updated Bal : {ubal+uamt}")  # show success message

        lbl_title=Label(ifrm,text='This is deposits Screen...',font=('arial',13,'bold'),fg='purple',bg='white')   # deposit title
        lbl_title.pack()   # pack it

        lbl_amt=Label(ifrm,text='Amount',font=('arial',15,'bold'),fg='purple',bg='white')   # amount label
        lbl_amt.place(relx=.32,rely=.2)   # place label

        e_amt=Entry(ifrm,bd=5,font=('arial',15,'bold'))  # entry for amount
        e_amt.place(relx=.4,rely=.2)  # place entry

        btn_deposit=Button(ifrm,bd=5,font=('arial',15),text='Deposit',bg='powder blue',command=deposit_db)  # deposit button
        btn_deposit.place(relx=.45,rely=.34)  # place button

    def withdraw():
        ifrm=Frame(frm,highlightbackground='black',highlightthickness=2)   # create withdraw inner frame
        ifrm.place(relx=.1,rely=.18,relwidth=.8,relheight=.7)             # position
        ifrm.configure(bg='white')               # white bg

        lbl_title=Label(ifrm,text='This is withdraw Screen...',font=('arial',13,'bold'),fg='purple',bg='white')   # withdraw title
        lbl_title.pack()   # pack label

        def withdraw_db():
            uamt=float(e_amt.get())  # get withdrawal amount
            conobj=sqlite3.connect(database='bankap.sqlite')  # connect to database
            curobj=conobj.cursor()  # create cursor
            query='select bal from account where acno=?'  # query to get current balance
            curobj.execute(query,(cust_tup[0],))  # execute query
            ubal=curobj.fetchone()[0]  # fetch current balance
            conobj.close()  # close connection
            if ubal>=uamt:  # check if sufficient balance
                conobj=sqlite3.connect(database='bankap.sqlite')  # reconnect to database
                curobj=conobj.cursor()  # create cursor
                query1='update account set bal=bal-? where acno=?'  # update query to subtract amount
                query2='insert into txn_history values(?,?,?,?,?,?)'  # insert query for transaction history
                curobj.execute(query1,(uamt,cust_tup[0]))  # execute balance update
                curobj.execute(query2,(None,cust_tup[0],uamt,'DB.',ubal-uamt,time.strftime("%d-%m-%Y %r")))  # execute transaction history insert
                conobj.commit()  # commit transaction
                conobj.close()  # close connection
                messagebox.showinfo("Withdraw",f"Amount {uamt} withdrawn ,Updated Bal : {ubal-uamt}")  # show success message
            else:
                messagebox.showerror("Withdraw",f"Insufficient Bal: {ubal}")  # show error message

        lbl_amt=Label(ifrm,text='Amount',font=('arial',15,'bold'),fg='purple',bg='white')   # amount label
        lbl_amt.place(relx=.32,rely=.2)   # place label

        e_amt=Entry(ifrm,bd=5,font=('arial',15,'bold'))  # entry for amount
        e_amt.place(relx=.4,rely=.2)  # place entry

        btn_withdraw=Button(ifrm,bd=5,font=('arial',15),text='Withdraw',bg='powder blue',command=withdraw_db)  # withdraw button
        btn_withdraw.place(relx=.45,rely=.34)  # place button

    def transfer():
        ifrm=Frame(frm,highlightbackground='black',highlightthickness=2)   # create transfer inner frame
        ifrm.place(relx=.1,rely=.18,relwidth=.8,relheight=.7)             # position
        ifrm.configure(bg='white')               # set bg white

        lbl_title=Label(ifrm,text='This is transfer amount Screen...',font=('arial',13,'bold'),fg='purple',bg='white')   # title
        lbl_title.pack()   # pack it

        def transfer_db():
            toacn=e_to.get()  # get recipient account number
            uamt=float(e_amt.get())  # get transfer amount
            conobj=sqlite3.connect(database='bankap.sqlite')  # connect to database
            curobj=conobj.cursor()  # create cursor
            query='select * from account where acno=?'  # query to check if recipient account exists
            curobj.execute(query,(toacn,))  # execute query
            to_details=curobj.fetchone()  # fetch recipient details
            conobj.close()  # close connection
            if to_details==None:  # check if recipient account exists
                messagebox.showerror("Transfer",f"To ACN does not exist:{toacn}")  # show error message
                return

            conobj=sqlite3.connect(database='bankap.sqlite')  # reconnect to database
            curobj=conobj.cursor()  # create cursor
            query='select bal from account where acno=?'  # query to get sender's balance
            curobj.execute(query,(cust_tup[0],))  # execute query
            ubal=curobj.fetchone()[0]  # fetch sender's balance
            conobj.close()  # close connection
            if ubal>=uamt:  # check if sufficient balance
                conobj=sqlite3.connect(database='bankap.sqlite')  # reconnect to database
                curobj=conobj.cursor()  # create cursor
                query1='update account set bal=bal-? where acno=?'  # update sender's balance
                query2='update account set bal=bal+? where acno=?'  # update recipient's balance
                query3='insert into txn_history values(?,?,?,?,?,?)'  # insert sender's transaction history
                query4='insert into txn_history values(?,?,?,?,?,?)'  # insert recipient's transaction history

                curobj.execute(query1,(uamt,cust_tup[0]))  # execute sender balance update
                curobj.execute(query2,(uamt,toacn))  # execute recipient balance update
                curobj.execute(query3,(None,cust_tup[0],uamt,'DB.',ubal-uamt,time.strftime("%d-%m-%Y %r")))  # execute sender transaction insert
                curobj.execute(query4,(None,toacn,uamt,'CR.',ubal+uamt,time.strftime("%d-%m-%Y %r")))  # execute recipient transaction insert

                conobj.commit()  # commit transaction
                conobj.close()  # close connection
                messagebox.showinfo("Transfer",f"Amount {uamt} Transfered ,Updated Bal : {ubal-uamt}")  # show success message
            else:
                messagebox.showerror("Transfer",f"Insufficient Bal: {ubal}")  # show error message

        lbl_to=Label(ifrm,text='To ACN',font=('arial',15,'bold'),fg='purple',bg='white')   # recipient account label
        lbl_to.place(relx=.32,rely=.2)   # place label

        e_to=Entry(ifrm,bd=5,font=('arial',15,'bold'))  # entry for recipient account
        e_to.place(relx=.4,rely=.2)  # place entry

        lbl_amt=Label(ifrm,text='Amount',font=('arial',15,'bold'),fg='purple',bg='white')   # amount label
        lbl_amt.place(relx=.32,rely=.3)   # place label

        e_amt=Entry(ifrm,bd=5,font=('arial',15,'bold'))  # entry for amount
        e_amt.place(relx=.4,rely=.3)  # place entry

        btn_transfer=Button(ifrm,bd=5,font=('arial',15),text='Transfer',bg='powder blue',command=transfer_db)  # transfer button
        btn_transfer.place(relx=.45,rely=.45)  # place button

    def statements():
        ifrm=Frame(frm,highlightbackground='black',highlightthickness=2)   # create statements inner frame
        ifrm.place(relx=.1,rely=.18,relwidth=.8,relheight=.7)             # position
        ifrm.configure(bg='white')               # set bg white

        lbl_title=Label(ifrm,text='This is statement Screen...',font=('arial',13,'bold'),fg='purple',bg='white')   # title for statements
        lbl_title.pack()   # pack it

        conobj=sqlite3.connect(database='bankap.sqlite')  # connect to database
        curobj=conobj.cursor()  # create cursor
        query='select * from txn_history where acno=?'  # query to get transaction history
        curobj.execute(query,(cust_tup[0],))  # execute query
        txn_data=curobj.fetchall()  # fetch all transactions
        conobj.close()  # close connection

        tv=Treeview(ifrm)  # create treeview for displaying transactions
        tv.place(relx=.1,rely=.1,relwidth=.8,relheight=.8)  # place treeview

        style=Style()  # create style object
        style.configure("Treeview.Heading", font=('Arial',10,'bold'),foreground='brown')  # configure treeview heading style

        sb1=Scrollbar(ifrm,orient='vertical',command=tv.yview)  # create vertical scrollbar
        sb1.place(relx=.9,rely=.1,relheight=.4)  # place vertical scrollbar
        tv.configure(yscrollcommand=sb1.set)  # configure treeview to use vertical scrollbar

        sb2=Scrollbar(ifrm,orient='horizontal',command=tv.xview)  # create horizontal scrollbar
        sb2.place(relx=.47,rely=.9,relheight=.05)  # place horizontal scrollbar
        tv.configure(xscrollcommand=sb2.set)  # configure treeview to use horizontal scrollbar

        tv['columns']=('txn date','txn amount','txn type','updated bal','txnid')  # define treeview columns
        tv.column('txn date',width=250,anchor='c')  # configure transaction date column
        tv.column('txn amount',width=150,anchor='c')  # configure transaction amount column
        tv.column('txn type',width=150,anchor='c')  # configure transaction type column
        tv.column('updated bal',width=150,anchor='c')  # configure updated balance column
        tv.column('txnid',width=150,anchor='c')  # configure transaction id column

        tv.heading('txn date',text='txn date')  # set transaction date column heading
        tv.heading('txn amount',text='txn amount')  # set transaction amount column heading
        tv.heading('txn type',text='txn type')  # set transaction type column heading
        tv.heading('updated bal',text='updated bal')  # set updated balance column heading
        tv.heading('txnid',text='txnid')  # set transaction id column heading

        tv['show']='headings'  # configure treeview to show only headings

        for row in txn_data:  # iterate through transaction data
            tv.insert("","end",values=(row[5],row[2],row[3],row[4],row[0]))  # insert transaction data
            tv.insert("","end",values=('','','','',''))  # insert empty row for spacing
            
    def update_pic():
        filepath=filedialog.askopenfilename()  # open file dialog to select image
        shutil.copy(filepath,f'{cust_tup[0]}.jpg')  # copy selected image to account number named file
        img_profile=Image.open(f'{cust_tup[0]}.jpg').resize((120,120))   # open and resize profile image
        img_profilepil=ImageTk.PhotoImage(img_profile,master=root)    # convert to PhotoImage bound to root
        lbl_profilepic=Label(frm,image=img_profilepil)             # label widget to hold profile image
        lbl_profilepic.image=img_profilepil                        # retain reference to avoid GC
        lbl_profilepic.place(relx=0, rely=0.04)                   # place profile pic slightly down from top-left

    # Customer dashboard widgets
    lbl_wel=Label(frm,text=f'Welcome,{cust_tup[1]}',font=('arial',13,'bold'),bg='lavender')  # welcome label
    lbl_wel.place(relx=0,rely=0)  # place label at top-left of frame

    btn_logout=Button(frm,text='Logout',bg='powder blue',font=('arial',13,'bold'),bd=5,command=logout)  # logout button
    btn_logout.place(relx=.95,rely=.0)  # place at top-right of the frame

    # Profile picture
    if os.path.exists(f'{cust_tup[0]}.jpg'):  # check if custom profile picture exists
        img_profile=Image.open(f'{cust_tup[0]}.jpg').resize((120,120))  # open custom profile picture
    else:
        img_profile=Image.open('default.jpg').resize((120,120))   # open and resize default profile image   
    img_profilepil=ImageTk.PhotoImage(img_profile,master=root)    # convert to PhotoImage bound to root
    lbl_profilepic=Label(frm,image=img_profilepil)             # label widget to hold profile image
    lbl_profilepic.image=img_profilepil                        # retain reference to avoid GC
    lbl_profilepic.place(relx=0, rely=0.04)                   # place profile pic slightly down from top-left

    btn_update_pic=Button(frm,text='➕',bg='powder blue',command=update_pic,font=('arial',6,'bold'),bd=5)  # small button to update picture
    btn_update_pic.place(relx=.07,rely=.24)    # position this tiny button near profile pic

    # Customer menu buttons
    btn__details=Button(frm,text='View Details',bg='powder blue',font=('arial',10,'bold'),bd=5,width=13,command=viewdetails)  # view details button
    btn__details.place(relx=0,rely=.3)    # place down the left side

    btn__edit=Button(frm,text='Edit Details',bg='white',font=('arial',10,'bold'),bd=5,width=13,command=editdetails)  # edit details button
    btn__edit.place(relx=0,rely=.38)  # place below view details

    btn__deposit=Button(frm,text='Deposit Amt',bg='green',fg='white',font=('arial',10,'bold'),bd=5,width=13,command=deposits)  # deposit button
    btn__deposit.place(relx=0,rely=.46)  # place below edit

    btn__withdraw=Button(frm,text='Withdraw Amt',bg='red',fg='white',font=('arial',10,'bold'),bd=5,width=13,command=withdraw)  # withdraw button
    btn__withdraw.place(relx=0,rely=.54)   # position

    btn__transfer=Button(frm,text='Transfer Amt',bg='white',fg='red',font=('arial',10,'bold'),bd=5,width=13,command=transfer)  # transfer button
    btn__transfer.place(relx=0,rely=.62)  # position

    btn__statement=Button(frm,text='Bank Statement',bg='powder blue',fg='white',font=('arial',10,'bold'),bd=5,width=13,command=statements)  # statement button
    btn__statement.place(relx=0,rely=.7)  # position

def admin_frame():
    frm=Frame(root,highlightbackground='black',highlightthickness=2)
    frm.configure(bg='pink')
    frm.place(relx=0,rely=.15,relwidth=1,relheight=.75)

    def logout():
        frm.destroy()
        main_frame()

    def open():
        ifrm=Frame(frm,highlightbackground='black',highlightthickness=2)
        ifrm.place(relx=.1,rely=.17,relwidth=.8,relheight=.7)
        ifrm.configure(bg='white')

        def reset():
            e_name.delete(0,END)  # clear name entry
            e_email.delete(0,END)  # clear email entry
            e_mob.delete(0,END)  # clear mobile entry
            e_adr.delete(0,END)  # clear address entry
            e_adhar.delete(0,END)  # clear adhar entry
            e_pan.delete(0,END)  # clear pan entry
            e_dob.delete(0,END)  # clear dob entry

        
        def save():
            uname=e_name.get()
            uemail=e_email.get()
            umob=e_mob.get()
            uadr=e_adr.get()
            uadhar=e_adhar.get()
            upan=e_pan.get()
            udob=e_dob.get()
            ubal=0
            upass=generator.generate_password()
            uopendate=time.strftime("%d-%b-%Y %r")

            conobj=sqlite3.connect(database='bankap.sqlite')
            curobj=conobj.cursor()
            query='insert into account values(?,?,?,?,?,?,?,?,?,?,?)'
            curobj.execute(query,(None,uname,upass,uadhar,upan,uemail,umob,ubal,uadr,udob,uopendate))
            conobj.commit()
            conobj.close()
            messagebox.showinfo('Account','Account opened successfully')
            e_name.delete(0,"end")
            e_name.focus()
            
            e_email.delete(0,"end")
            e_mob.delete(0,"end")
            e_pan.delete(0,"end")
            e_adhar.delete(0,"end")
            e_adr.delete(0,"end")
            e_dob.delete(0,"end")

            conobj=sqlite3.connect(database='bankap.sqlite')
            curobj=conobj.cursor()
            query='select max(acno) from account'
            curobj.execute(query)
            uacn=curobj.fetchone()[0]
            usub="Account Opened in ABC Bank"
            utext=f'''Dear {uname},
            We have successfully opened your account in our bank.
            Your ACN={uacn}
            Your Pass={upass}

            Thanks,
            ABC Bank,Noida
            '''
            try:
                mailing.send_acn_cred(uemail,usub,utext)
                messagebox.showinfo("Account","Credential has been sent to your mail")
            except:
                msg='''Something went wrong
                Kindly check internet connectivity or mail id'''
                messagebox.showerror("Account",msg)

        lbl_title=Label(ifrm,text='This open account screen',
                        font=('arial',20,'bold'),bg='white',fg='#FFA500')
        lbl_title.pack()

        lbl_name=Label(ifrm,text='Name',font=('arial',15),bg='white')
        lbl_name.place(relx=.1,rely=.1)

        e_name=Entry(ifrm,bd=5,font=('arial',15))
        e_name.focus()
        e_name.place(relx=.1,rely=.15)

        lbl_email=Label(ifrm,text='Email',font=('arial',15),bg='white')
        lbl_email.place(relx=.1,rely=.3)

        e_email=Entry(ifrm,bd=5,font=('arial',15))
        e_email.place(relx=.1,rely=.35)

        lbl_mob=Label(ifrm,text='Mob',font=('arial',15),bg='white')
        lbl_mob.place(relx=.1,rely=.5)

        e_mob=Entry(ifrm,bd=5,font=('arial',15))
        e_mob.place(relx=.1,rely=.55)

        lbl_adr=Label(ifrm,text='Adr',font=('arial',15),bg='white')
        lbl_adr.place(relx=.1,rely=.7)

        e_adr=Entry(ifrm,bd=5,font=('arial',15))
        e_adr.place(relx=.1,rely=.75)

        lbl_adhar=Label(ifrm,text='Adhar',font=('arial',15),bg='white')
        lbl_adhar.place(relx=.5,rely=.1)

        e_adhar=Entry(ifrm,bd=5,font=('arial',15))
        e_adhar.place(relx=.5,rely=.15)

        lbl_pan=Label(ifrm,text='PAN',font=('arial',15),bg='white')
        lbl_pan.place(relx=.5,rely=.3)

        e_pan=Entry(ifrm,bd=5,font=('arial',15))
        e_pan.place(relx=.5,rely=.35)

        lbl_dob=Label(ifrm,text='DOB',font=('arial',15),bg='white')
        lbl_dob.place(relx=.5,rely=.5)

        e_dob=Entry(ifrm,bd=5,font=('arial',15))
        e_dob.place(relx=.5,rely=.55)

        def open_calendar():
            top=Toplevel(ifrm)                 # create a small popup window to show calendar
            top.title('select date')           # set title for popup
            top.geometry("250x250+740+290")    # position and size the popup
            top.grab_set() # Make the calendar modal (blocks other windows)  # make popup modal

            # create a Calendar widget defaulting to today's date
            cal=Calendar(top,selectmode='day',year=date.today().year,month=date.today().month,day=date.today().day,
                         date_pattern='dd-mm-yyyy')
            cal.pack(pady=10)                  # pack the calendar into popup

            # Function to get the selected date and put into e_dob
            def pick_date():
                selected = cal.get_date()      # read selected date from calendar
                e_dob.delete(0,"end")          # clear dob entry
                e_dob.insert(0,selected)       # insert selected date into dob entry
                top.destroy()                  # close the calendar popup

            Button(top, text="Select",command=pick_date).pack(pady=5)  # button inside popup to confirm selection

        btn=Button(ifrm,text='📅',command=open_calendar)  # small calendar button next to dob entry
        btn.place(relx=.69,rely=.571)

        btn_save=Button(ifrm,bd=5,font=('arial',15),text='Save',bg='powder blue',command=save)
        btn_save.place(relx=.5,rely=.65)

        btn_reset=Button(ifrm,bd=5,font=('arial',15),text='Reset',bg='powder blue',command=reset)
        btn_reset.place(relx=.6,rely=.65)

    
    def close():
        ifrm=Frame(frm,highlightbackground='black',highlightthickness=2)
        ifrm.place(relx=.1,rely=.17,relwidth=.8,relheight=.7)
        ifrm.configure(bg='white')

        def send_otp():
            uacn=e_acn.get()  # get account number input (entry defined below)
            conobj=sqlite3.connect(database='bankap.sqlite')  # open DB connection
            curobj=conobj.cursor()  # create cursor
            query='select name,email,password from account where acno=?'  # query to find record by acno only
            curobj.execute(query,(uacn,))  # execute param query with tuple
            row=curobj.fetchone()  # fetch one result
            if row==None:
                messagebox.showerror('View','Record not found')  # no record: show error
            else:
                otp=generator.generate_otp()  # generate OTP
                utext=f'''Dear {row[0]},
            Kindly share  otp {otp} with bank to close your account in our bank.
            

            Thanks,
            CITY Bank,Harsh Vihar
            '''  # compose email body with OTP
                conobj.close()  # close DB connection
            try:
                mailing.send_close_otp(row[1],"otp to close account",utext)  # send OTP to the customer's email
                messagebox.showinfo('Account',"otp has been sent to customer mail")  # info that OTP sent
                attempt=1
                while attempt<=3:
                    uotp=simpledialog.askstring("OTP",'Enter OTP')  # prompt user to enter OTP
                    if str(otp)==uotp:  # if OTP matches
                        conobj=sqlite3.connect(database='bankap.sqlite')  # open DB again
                        curobj=conobj.cursor()
                        query="delete from account where acno=?"  # deletion query
                        curobj.execute(query,(uacn,))  # execute to delete account
                        conobj.commit()  # commit deletion
                        conobj.close()  # close DB
                        messagebox.showinfo("close","Account closed!")  # inform success
                        break
                    else:
                        messagebox.showerror('close','invalid otp')  # invalid OTP message
                        attempt+=1
                        if attempt==4:
                            messagebox.showerror('close','max attempts completed , you need to resend otp')  # max attempts reached

            except:
                msg='''Something went wrong
                kindly check internet connectivity or mail id
                '''  # generic error if sending fails
                messagebox.showerror('Account',msg)  # show the error message

        lbl_title=Label(ifrm,text='This close account screen',
                        font=('arial',20,'bold'),bg='white',fg='#FFA500')
        lbl_title.pack()
 
        lbl_acn=Label(ifrm,text='ACN',
                        font=('arial',20,'bold'),bg='purple',fg='white')
        lbl_acn.place(relx=.3,rely=.2)

        e_acn=Entry(ifrm,font=('arial',20,'bold'),bd=5)
        e_acn.place(relx=.4,rely=.2)
        e_acn.focus()

        btn_otp=Button(ifrm,text='Send OTP',bg='powder blue', command=send_otp,
                       font=('arial',15,'bold'),bd=5)
        btn_otp.place(relx=.5,rely=.4)


    def view():
        ifrm=Frame(frm,highlightbackground='black',highlightthickness=2)
        ifrm.place(relx=.1,rely=.17,relwidth=.8,relheight=.7)
        ifrm.configure(bg='white')

        lbl_title=Label(ifrm,text='This view account screen',
                        font=('arial',20,'bold'),bg='white',fg='#FFA500')
        lbl_title.pack()

        lbl_acn=Label(ifrm,text='ACN',
                        font=('arial',20,'bold'),bg='purple',fg='white')
        lbl_acn.place(relx=.3,rely=.2)

        e_acn=Entry(ifrm,font=('arial',20,'bold'),bd=5)
        e_acn.place(relx=.4,rely=.2)
        e_acn.focus()
        
        # function to show account info in a popup
        def view_customer():
            uacn = e_acn.get().strip()  # read acno and strip whitespace
            if uacn == "":
                messagebox.showerror("Error", "Please enter account number")  # require input
                return

            conobj = sqlite3.connect(database='bankap.sqlite')  # open DB
            curobj = conobj.cursor()
            curobj.execute('SELECT * FROM account WHERE acno=?', (uacn,))  # fetch account row
            row = curobj.fetchone()
            conobj.close()  # close DB after fetch

            if row is None:
                messagebox.showerror('View', '❌ Record not found')  # no record found
                return

            msg = f"""
{'Name':15} : {row[1]}
{'Balance':15} : {row[7]}
{'Mobile':15} : {row[6]}
{'Email':15} : {row[5]}
{'Open Date':15} : {row[10]}
{'Aadhar':15} : {row[3]}
{'PAN':15} : {row[4]}
{'D.O.B':15} : {row[9]}
{'Address':15} : {row[8]}
"""  # formatted multi-line message showing account details

            # open new Toplevel window to display details
            top = Toplevel()
            top.title(f"Customer Details — ACN {uacn}")  # set title including account number
            top.geometry("420x350+600+280")  # set geometry / position for the popup

            text = Text(top, font=("Courier New", 11), bg="#f8f8f8", relief="flat")  # create a Text widget for fixed-width text
            text.insert("1.0", msg)  # insert message at line 1 char 0
            text.config(state="disabled")  # make the text widget read-only
            text.pack(padx=10, pady=10)  # pack with padding

        btn_view=Button(ifrm,text='View',bg='powder blue',command=view_customer,
                       font=('arial',15,'bold'),bd=5)
        btn_view.place(relx=.7,rely=.2)


    lbl_wel=Label(frm,text='welcome Admin',font=('arial',20,'bold'),bg='#E8DAEF')
    lbl_wel.place(relx=0,rely=0)

    btn_logout=Button(frm,text='Logout',bg='powder blue',
                      font=('arial',15,'bold'),bd=5,command=logout)
    btn_logout.place(relx=.94,rely=.0)

    btn_logout.place(relx=.93,rely=0)

    btn_open=Button(frm,text='Open Account',bg='green',
                       font=('arial',15,'bold'),bd=5,fg='white',command=open,)
    btn_open.place(relx=.25,rely=.1)

    btn_close=Button(frm,text='Close Account',bg='red',
                       font=('arial',15,'bold'),bd=5,fg='white',command=close,)
    btn_close.place(relx=.45,rely=.1)

    btn_view=Button(frm,text='View Account',bg='blue',
                       font=('arial',15,'bold'),bd=5,fg='white',command=view,)
    btn_view.place(relx=.65,rely=.1)
    

def main_frame():
    def refresh_captch():
        nonlocal gen_captch
        gen_captch=generator.generate_captcha()
        lbl_captch.config(text=gen_captch)
    
    def call_fp_frame():
        frm.destroy()
        fp_frame() 

    def reset_login():
        e_acn.delete(0, END)  # clear account number entry
        e_pass.delete(0, END)  # clear password entry
        e_captcha.delete(0, END)  # clear captcha entry
        cb_user.current(0)        # reset combobox to "Customer"
        refresh_captch()          # generate new captcha when reset pressed

   # login button function
    def login():
        utype=cb_user.get()                         # read user type from combobox
        uacn=e_acn.get()  # get account number
        upass=e_pass.get()  # get password
        ucaptcha=e_captcha.get()  # get captcha

        if len(uacn)==0:  # validate account number not empty
            messagebox.showerror("Login","ACN can't be empty")
            return
        
        if len(upass)==0:  # validate password not empty
            messagebox.showerror("Login","Pass can't be empty")
            return

        if ucaptcha!=gen_captch.replace(' ',''):  # validate captcha (remove spaces for comparison)
            messagebox.showerror("Login","Invalid Captcha")
            return

        if utype=='Admin' and uacn=='-1' and upass=='Admin':  # check admin credentials
            frm.destroy()  # destroy login frame
            admin_frame()  # open admin dashboard
        elif utype=='Customer':  # check customer login
            conobj=sqlite3.connect(database='bankap.sqlite')  # connect to database
            curobj=conobj.cursor()  # create cursor
            query='select * from account where acno=? and password=?'  # query to verify customer
            curobj.execute(query,(uacn,upass))  # execute query
            tup=curobj.fetchone()  # fetch result
            conobj.close()  # close connection
            if tup==None:  # check if customer exists
                messagebox.showerror("Login",'Invalid ACN/Pass')  # show error
            else:
                frm.destroy()  # destroy login frame
                customer_frame(tup)  # open customer dashboard
        else:
            messagebox.showerror('Login','Invalid user type')  # error if unexpected value

    frm=Frame(root,highlightbackground='black',highlightthickness=2)
    frm.configure(bg='yellow')
    frm.place(relx=0,rely=.15,relwidth=1,relheight=.75)


    e_acn=Entry(frm,font=('arial',20,'bold'),bd=5)
    e_acn.place(relx=.4,rely=.1)
    e_acn.focus()

    lbl_acn=Label(frm,text='🔑ACN',font=('arial',20,'bold'),bg='red',fg='white')
    lbl_acn.place(relx=.3,rely=.1)

    lbl_pass=Label(frm,text='  Pass ',font=('arial',20,'bold'),bg='red',fg='white')
    lbl_pass.place(relx=.3,rely=.2)

    e_pass=Entry(frm,font=('arial',20,'bold'),bd=5,show='*')
    e_pass.place(relx=.4,rely=.2)

    lbl_pass=Label(frm,text=' User  ',font=('arial',20,'bold'),bg='red',fg='white')
    lbl_pass.place(relx=.3,rely=.3)

    cb_user=Combobox(frm,values=['Customer','Admin'],font=('arial',20,'bold'))
    cb_user.current(0)
    cb_user.place(relx=.4,rely=.3)


    gen_captch=generator.generate_captcha()
    lbl_captch=Label(frm,text=gen_captch,width=15,font=('Comic Sans MS',20,'bold')
                     ,bg='purple',fg='white')
    lbl_captch.place(relx=.4,rely=.4)
    
    lbl_user_captch=Label(frm,text='Captcha',font=('arial',20,'bold'),
                          bg='red',fg='white')
    lbl_user_captch.place(relx=.3,rely=.5)

    e_captcha=Entry(frm,font=('arial',20,'bold'),bd=5)
    e_captcha.place(relx=.4,rely=.5)

    btn_refresh=Button(frm,text='🔄',bg='powder blue',
                       font=('arial',15),command=refresh_captch)
    btn_refresh.place(relx=.6,rely=.4)

    btn_login=Button(frm,text='Login',bg='powder blue',
                       font=('arial',15,'bold'),bd=5,command=login)
    btn_login.place(relx=.45,rely=.6) # login button

    btn_reset=Button(frm,text='Reset',bg='powder blue',command=reset_login,
                       font=('arial',15,'bold'),bd=5)
    btn_reset.place(relx=.52,rely=.6) #reset 

    btn_fp=Button(frm,text='Forgot Password',bg='powder blue',command=call_fp_frame,
                       font=('arial',15,'bold'),bd=5,width=20)
    btn_fp.place(relx=.42,rely=.7) # forgot password

lbl_title=Label(root,text="Banking Automation",
                font=('arial',50,'bold','underline'),bg='powder blue')

lbl_title.pack()

lbl_dt=Label(root,text='',font=('arial',20,'bold',),bg='powder blue',fg='green')
lbl_dt.pack()
update_time()

img=Image.open("logo2.png").resize((300,150))
img_pil=ImageTk.PhotoImage(img,master=root)
lbl_logo=Label(root,image=img_pil)
lbl_logo.place(relx=0,rely=0)
update_logo()

lbl_footer=Label(root,text='Developed by: Himanshu pal\n9311659253',
                 font=('arial',20,'bold',),bg='powder blue') # add emoji phno

lbl_footer.pack(side='bottom')



main_frame()

root.mainloop()