from tkinter import Tk, Label, Frame, Entry, Button, messagebox, simpledialog, filedialog
from tkinter.ttk import Combobox
import time
import mygenrator
import dbhandler
import random
import mailhandler
import sqlite3
from PIL import Image, ImageTk
import shutil
import os
import re


def update_time():
    t = time.strftime("%A, %b %d %Y 🕚 %r")
    lb1_dt.configure(text=t)
    lb1_dt.after(1000, update_time)

def customer_screen():
    frm = Frame(root, highlightbackground="black", highlightthickness=2)
    frm.configure(bg="powder blue")
    frm.place(relx=0, rely=.18, relwidth=1, relheight=.76)

    def logout_click():
        frm.destroy()
        main_screen()

    def viewdetails_screen():
        ifrm = Frame(frm, highlightbackground="black", highlightthickness=2)
        ifrm.configure(bg="white")
        ifrm.place(relx=.21, rely=.15, relwidth=.75, relheight=.8)

        lb1_ftitle = Label(ifrm, text="Account Details",
                           font=("arial", 22, "bold"), bg="white", fg="purple")
        lb1_ftitle.place(relx=.35, rely=.05)

        conobj = sqlite3.connect(database="bank.sqlite")
        curobj = conobj.cursor()
        query = "select * from users where acn=?"
        curobj.execute(query, (user_acn,))
        row = curobj.fetchone()
        conobj.close()
        
        details = f"Account No :  {row[0]}\n\n" \
                  f"Name       :  {row[1]}\n\n" \
                  f"Balance    :  ₹{row[7]}\n\n" \
                  f"Open Date  :  {row[9]}"

        lb1_details = Label(ifrm, text=details,
                            font=("courier", 18, "bold"), bg="white", fg="navy", justify="left")
        lb1_details.place(relx=.15, rely=.25)

    def updatedetails_screen():
        ifrm = Frame(frm, highlightbackground="black", highlightthickness=2)
        ifrm.configure(bg="white")
       
        ifrm.place(relx=.21, rely=.15, relwidth=.75, relheight=.8)
    
    def updatedetails_screen():
        ifrm = Frame(frm, highlightbackground="black", highlightthickness=2)
        ifrm.configure(bg="white")
        ifrm.place(relx=.21, rely=.15, relwidth=.75, relheight=.8)

        lb1_ftitle = Label(ifrm, text="This is update detail screen",
                           font=("arial", 20, "bold"), bg="white", fg="purple")
        lb1_ftitle.pack()

        # ---- 1. PEHLE SAARE LABELS AUR ENTRY BOXES BANAYEIN ----
        lb1_name = Label(ifrm, text="Name", font=("Times New Roman", 20, "bold"), bg="white")
        lb1_name.place(relx=.1, rely=.05)
        e_name = Entry(ifrm, font=("arial", 20, "bold"), bd=5)
        e_name.place(relx=.1, rely=.15)

        lb1_email = Label(ifrm, text="Email", font=("Times New Roman", 20, "bold"), bg="white")
        lb1_email.place(relx=.1, rely=.26)
        e_email = Entry(ifrm, font=("arial", 20, "bold"), bd=5)
        e_email.place(relx=.1, rely=.35)

        lb1_mob = Label(ifrm, text="Mobile", font=("Times New Roman", 20, "bold"), bg="white")
        lb1_mob.place(relx=.6, rely=.27)
        e_mob = Entry(ifrm, font=("arial", 20, "bold"), bd=5)
        e_mob.place(relx=.6, rely=.35)

        lb1_pass = Label(ifrm, text="Pass", font=("Times New Roman", 20, "bold"), bg="white")
        lb1_pass.place(relx=.6, rely=.05)
        e_pwd = Entry(ifrm, font=("arial", 20, "bold"), bd=5)
        e_pwd.place(relx=.6, rely=.15)

        # ---- 2. DATABASE SE PURANA DATA LAKAR BOXES MEIN BHAREIN ----
        conobj = sqlite3.connect(database="bank.sqlite")
        curobj = conobj.cursor()
        query = "select name, pwd, email, mob from users where acn=?"
        curobj.execute(query, (user_acn,))
        row = curobj.fetchone()
        conobj.close() # <--- Turant band kiya taaki lock na ho!

        if row is not None:
            e_name.insert(0, row[0])
            e_pwd.insert(0, row[1])
            e_email.insert(0, row[2])
            e_mob.insert(0, row[3])

        # ---- 3. AB SUBMIT HONE WALA FUNCTION BANAYEIN ----
        def update_details():
            name = e_name.get()
            pwd = e_pwd.get()
            email = e_email.get()
            mob = e_mob.get()

            conobj = sqlite3.connect(database="bank.sqlite")
            curobj = conobj.cursor()
            query = "update users set name=?, pwd=?, email=?, mob=? where acn=?"
            curobj.execute(query, (name, pwd, email, mob, user_acn))
            conobj.commit()
            conobj.close()
            messagebox.showinfo("Update", "Details Updated Successfully")
            customer_screen()
        # ---- 4. SUBMIT BUTTON JODIEN ----
        btn_update = Button(ifrm, text="Update", font=("arial", 15, "bold"), bg="purple", fg="white", bd=5, command=update_details)
        btn_update.place(relx=.4, rely=.6)


    def deposit_screen():
        ifrm = Frame(frm, highlightbackground="black", highlightthickness=2)
        ifrm.configure(bg="white")
        ifrm.place(relx=.21, rely=.15, relwidth=.75, relheight=.8)

        lb1_ftitle = Label(ifrm, text="Deposit Amount",
                           font=("arial", 20, "bold"), bg="white", fg="purple")
        lb1_ftitle.pack()

        amt = simpledialog.askfloat("Deposit Amount", "Enter Amount:")
        
        if amt is not None and amt > 0:
            conobj = sqlite3.connect(database="bank.sqlite")
            curobj = conobj.cursor()
            query = "update users set bal=bal+? where acn=?"
            curobj.execute(query, (amt, user_acn))
            conobj.commit()
            conobj.close()
            messagebox.showinfo("Deposit", f"₹{amt} Deposited Successfully")
        else:
            messagebox.showwarning("Deposit Error", "Invalid Amount or Cancelled")
    
    def withdraw_screen():
        ifrm = Frame(frm, highlightbackground="black", highlightthickness=2)
        ifrm.configure(bg="white")
        ifrm.place(relx=.21, rely=.15, relwidth=.75, relheight=.8)

        lb1_ftitle = Label(ifrm, text="This is  withdraw detail screen",
                           font=("arial", 20, "bold"), bg="white", fg="purple")
        lb1_ftitle.pack()

        amt = simpledialog.askfloat("Withdraw Amount", "Enter Amount:")
        
        if amt is None:
            return

        conobj = sqlite3.connect(database="bank.sqlite")
        curobj = conobj.cursor()
        query = "select bal from users where acn=?"
        curobj.execute(query, (user_acn,))
        
        row = curobj.fetchone()
        
        if row is not None:
            bal = row[0]
            
            if amt > bal:    
                messagebox.showerror("Withdraw Amount", "Insufficient bal")
                conobj.close()
                return
            else:
                query_update = "update users set bal=bal-? where acn=?"
                curobj.execute(query_update, (amt, user_acn))
                conobj.commit()
                messagebox.showinfo("Withdraw Amount", f"₹{amt} Withdraw successfully")
        else:
            messagebox.showerror("Withdraw Amount", "Account not found")

        conobj.close()
    
    def transfer_screen():
        ifrm = Frame(frm, highlightbackground="black", highlightthickness=2)
        ifrm.configure(bg="white")
        ifrm.place(relx=.21, rely=.15, relwidth=.75, relheight=.8)

        lb1_ftitle = Label(ifrm, text="This is  transfer detail screen",
                           font=("arial", 20, "bold"), bg="white", fg="purple")
        lb1_ftitle.pack()

        to_acn = simpledialog.askfloat("Transfer Amount", "Enter to ACN:")
        
        if to_acn is None:
            return
        conobj = sqlite3.connect(database="bank.sqlite")
        curobj = conobj.cursor()
        query = "select * from users where acn=?"
        curobj.execute(query, (to_acn,))
        row=curobj.fetchone()
        conobj.close()

        if row==None:
            messagebox.showerror("Transfer Amount","To acn dose not exist ")
            return
        
        amt = simpledialog.askfloat("Withdraw Amount", "Enter Amount:")
        
        if amt is None:
            return

        conobj = sqlite3.connect(database="bank.sqlite")
        curobj = conobj.cursor()
        query = "select bal from users where acn=?"
        curobj.execute(query, (user_acn,))
        
        row = curobj.fetchone()
        
        if row is not None:
            bal = row[0]
            
            if amt > bal:    
                messagebox.showerror("Transfer Amount", "Insufficient bal")
                conobj.close()
                return
            else:
                query1= "update users set bal=bal-? where acn=?"
                query2= "update users set bal=bal+? where acn=?"
                
                curobj.execute(query1, (amt, user_acn))
                curobj.execute(query2, (amt, to_acn))


                conobj.commit()
                messagebox.showinfo("Transfer  Amount", f"₹{amt} Amount  Transfered to ACN {to_acn} from ACN {user_acn}")
        else:
            messagebox.showerror("Withdraw Amount", "Account not found")

        conobj.close()


        




    def dp():
        filepath = filedialog.askopenfilename(filetypes=[("Image Files", "*.jpg *.png *.jpeg")])
        if filepath:
            try:
                shutil.copy(filepath, f'{user_acn}.jpg')
                img = Image.open(f'{user_acn}.jpg')
                img = img.resize((250, 150))

                imgtk = ImageTk.PhotoImage(img, master=root)

                dp_lbl = Label(frm, image=imgtk)
                dp_lbl.image = imgtk
                dp_lbl.place(relx=0, rely=.06)
                messagebox.showinfo("Success", "Profile picture updated successfully!")
            except Exception as e:
                messagebox.showerror("Error", f"Could not update image: {e}")
        else:
            messagebox.showwarning("Cancelled", "No file was selected.")

    logout_btn = Button(frm,
                        text="logout",
                        bd=5,
                        font=("Times New Roman", 20, "bold"),
                        bg="pink",
                        command=logout_click)

    logout_btn.place(relx=.90, rely=.02)

    conobj = sqlite3.connect(database="bank.sqlite")
    curobj = conobj.cursor()
    query = "select name from users where acn=?"
    curobj.execute(query, (user_acn,))
    name = curobj.fetchone()[0]
    conobj.close()

    lb1_wel = Label(frm,
                    text=f"Welcome, {name}",
                    font=("arial", 20, "bold"),
                    bg="powder blue")
    
    if os.path.exists(f'{user_acn}.jpg'):
        current_avatar = f'{user_acn}.jpg'
    else:
        current_avatar = 'default.jpg'

    try:
        imgc = Image.open(current_avatar).resize((200, 150))
        imgctk = ImageTk.PhotoImage(imgc, master=root)
        dp_lbl = Label(frm, image=imgctk)
        dp_lbl.image = imgctk
        dp_lbl.place(relx=0, rely=.06)
    except Exception:
        dp_lbl = Label(frm, text="No Image Available", width=25, height=10, bg="grey", fg="white")
        dp_lbl.place(relx=0, rely=.06)

    lb1_wel.place(relx=.01, rely=.01)

    updatedp_btn = Button(frm,
                          text="update DP",
                          bd=5, command=dp,
                          font=("Times New Roman", 15, "bold"),
                          bg="blue",
                          fg="white")

    updatedp_btn.place(relx=.03, rely=.31)

    view_btn = Button(frm,
                      text="View deatil",
                      bd=5,
                      font=("Times New Roman", 20, "bold"),
                      bg="blue",
                      fg="white", width=15, command=viewdetails_screen)

    view_btn.place(relx=0, rely=.45)

    update_btn = Button(frm,
                        text="Update Details",
                        bd=5,
                        font=("Times New Roman", 20, "bold"),
                        bg="purple",
                        fg="white", width=15, command=updatedetails_screen)

    update_btn.place(relx=0, rely=.55)

    deposit_btn = Button(frm,
                         text="Deposit Amount",
                         bd=5,
                         font=("Times New Roman", 20, "bold"),
                         bg="red",
                         fg="white", width=15, command=deposit_screen)

    deposit_btn.place(relx=.0, rely=.65)

    withdraw_btn = Button(frm,
                          text="Withdraw Amount",
                          bd=5,
                          font=("Times New Roman", 20, "bold"),
                          bg="green",
                          fg="white", width=15, command=withdraw_screen)

    withdraw_btn.place(relx=0, rely=.75)

    transfer_btn = Button(frm,
                          text="Transfer Amount",
                          bd=5,
                          font=("Times New Roman", 20, "bold"),
                          bg="brown",
                          fg="white", width=15, command=transfer_screen)

    transfer_btn.place(relx=0, rely=.85)


def admin_screen():
    frm = Frame(root, highlightbackground="black", highlightthickness=2)
    frm.configure(bg="powder blue")
    frm.place(relx=0, rely=.18, relwidth=1, relheight=.76)

    def logout_click():
        frm.destroy()
        main_screen()

    logout_btn = Button(frm,
                        text="logout",
                        bd=5,
                        font=("Times New Roman", 20, "bold"),
                        bg="pink",
                        command=logout_click)

    logout_btn.place(relx=.9, rely=0)

    lb1_wel = Label(frm,
                    text="Welcome...?",
                    font=("arial", 20, "bold"),
                    bg="powder blue")

    lb1_wel.place(relx=0, rely=0)

    def openacn_screen():
        ifrm = Frame(frm, highlightbackground="black", highlightthickness=2)
        ifrm.configure(bg="white")
        ifrm.place(relx=.11, rely=.15, relwidth=.75, relheight=.6)

        lb1_ftitle = Label(ifrm, text="This is open account screen",
                           font=("arial", 20, "bold"), bg="white", fg="purple")
        lb1_ftitle.pack()

        def create_account():
            name = e_name.get()
            email = e_email.get()
            adhar = e_adhar.get()
            mob = e_mob.get()
            age = e_age.get()
            gender = cb_gender.get()
            if len(name)==0:
                messagebox.showerror("Open Account" ,"Name is required")
                return
            
            if len(email)==0:
                messagebox.showerror("Open Account" ,"Email is required")
                return
            
            if len(adhar)==0:
                messagebox.showerror("Open Account" ,"Aadhar is required")
                return
            
            if len(mob)==0:
                messagebox.showerror("Open Account" ,"mob is required")
                return
            
            if len(age)==0:
                messagebox.showerror("Open Account", "Age is required")
                return
            
            def create_account():
                name = e_name.get()
                email = e_email.get()
                adhar = e_adhar.get()
                mob = e_mob.get()
                age = e_age.get()
                gender = cb_gender.get()
                if len(name)==0:
                    messagebox.showerror("Open Account" ,"Name is required")
                    
                
                return
            
            if len(email)==0:
                messagebox.showerror("Open Account" "Email is required")
                return
            
            if len(adhar)==0:
                messagebox.showerror("Open Account" "Aadhar is required")
                return
            
            if len(age)==0:
                messagebox.showerror("Open Account" "age is required")
                return
            def create_account():
                name = e_name.get()
                email = e_email.get()
                adhar = e_adhar.get()
                mob = e_mob.get()
                age = e_age.get()
                gender = cb_gender.get()
            if len(name)==0:
                messagebox.showerror("Open Account", "Name is required")
                return
            
            if len(email)==0:
                messagebox.showerror("Open Account", "Email is required")
                return
            
            match = re.fullmatch(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", email)
            if match==None:
                messagebox.showerror("Open Account", "Invalied Email")
                return
                
            if len(adhar)==0:
                messagebox.showerror("Open Account", "Aadhar is required")
                return
            
            if len(age)==0:
                messagebox.showerror("Open Account", "Age is required")
                return
            
            if len(gender)==0:
                messagebox.showerror("Open Account", "Gender is required")
                return
            
            
            
            
            
            bal = 0
            opendate = time.strftime("%A, %b %d %Y %r")
            pwd = mygenrator.generate_password()

            conobj = sqlite3.connect(database="bank.sqlite")
            curobj = conobj.cursor()
            query = "insert into users values(null,?,?,?,?,?,?,?,?,?)"
            curobj.execute(query, (name, pwd, email, mob, adhar, age, bal, gender, opendate))

            conobj.commit()
            conobj.close()

            conobj = sqlite3.connect(database="bank.sqlite")
            curobj = conobj.cursor()
            query = "select max(acn) from users"
            curobj.execute(query)
            acn = curobj.fetchone()[0]
            conobj.close()

            mailhandler.send_openacn_email(email, name, acn, pwd)
            messagebox.showinfo("Created Account", "Account opened and Credentials are sent to email")

        lb1_name = Label(ifrm,
                         text="Name",
                         font=("Times New Roman", 20, "bold"),
                         bg="white")

        lb1_name.place(relx=.1, rely=.05)

        e_name = Entry(ifrm, font=("arial", 20, "bold"), bd=5)
        e_name.place(relx=.1, rely=.15)

        lb1_email = Label(ifrm,
                          text="Email",
                          font=("Times New Roman", 20, "bold"),
                          bg="white")

        lb1_email.place(relx=.1, rely=.26)

        e_email = Entry(ifrm, font=("arial", 20, "bold"), bd=5)
        e_email.place(relx=.1, rely=.35)

        lb1_mob = Label(ifrm,
                        text="Mobile",
                        font=("Times New Roman", 20, "bold"),
                        bg="white")

        lb1_mob.place(relx=.1, rely=.46)

        e_mob = Entry(ifrm, font=("arial", 20, "bold"), bd=5)
        e_mob.place(relx=.1, rely=.57)

        lb1_adhar = Label(ifrm,
                          text="Adhar",
                          font=("Times New Roman", 20, "bold"),
                          bg="white")

        lb1_adhar.place(relx=.6, rely=.07)

        e_adhar = Entry(ifrm, font=("arial", 20, "bold"), bd=5)
        e_adhar.place(relx=.6, rely=.18)

        lb1_age = Label(ifrm,
                        text="Age",
                        font=("Times New Roman", 20, "bold"),
                        bg="white")

        lb1_age.place(relx=.6, rely=.28)

        e_age = Entry(ifrm, font=("arial", 20, "bold"), bd=5)
        e_age.place(relx=.6, rely=.39)

        lb1_gender = Label(ifrm,
                           text="Gender",
                           font=("Times New Roman", 20, "bold"),
                           bg="white")

        lb1_gender.place(relx=.6, rely=.51)

        cb_gender = Combobox(ifrm,
                             font=("arial", 20, "bold"),
                             values=["Male", "Female", "Other"])

        cb_gender.current(0)
        cb_gender.place(relx=.6, rely=.63)

        submit_btn = Button(ifrm,
                            text="Submit",
                            bd=5,
                            font=("Times New Roman", 20, "bold"),
                            bg="pink", command=create_account)

        submit_btn.place(relx=.37, rely=.78)

        reset_btn = Button(ifrm,
                           text="Reset",
                           bd=5,
                           font=("Times New Roman", 20, "bold"),
                           bg="pink")

        reset_btn.place(relx=.5, rely=.78)

    def viewacn_screen():
        ifrm = Frame(frm, highlightbackground="black", highlightthickness=2)
        ifrm.configure(bg="white")
        ifrm.place(relx=.11, rely=.15, relwidth=.75, relheight=.6)

        lb1_ftitle = Label(ifrm, text="This is view account screen",
                           font=("arial", 20, "bold"), bg="white", fg="purple")
        lb1_ftitle.pack()

        def search():
            acn = (e_acn.get())

            conobj = sqlite3.connect(database="bank.sqlite")
            curobj = conobj.cursor()
            query = "select * from users where acn=?"
            curobj.execute(query, (acn,))
            row = curobj.fetchone()
            conobj.close()
            if row == None:
                messagebox.showerror("Search", "Account does not exist")
            else:
                details = f"Name={row[1]} \n Balance={row[7]}\nOpen Date={row[9]}  Email={row[3]}  [Omitted]"
                messagebox.showinfo("Search", details)

        lb1_acn = Label(ifrm,
                        text="Account No",
                        font=("Times New Roman", 20, "bold"),
                        bg="white")

        lb1_acn.place(relx=.15, rely=.1)

        e_acn = Entry(ifrm, font=("arial", 20, "bold"), bd=5)
        e_acn.place(relx=.35, rely=.1)

        search_btn = Button(ifrm, command=search,
                            text="🔍search",
                            bd=5,
                            font=("Times New Roman", 15, "bold"),
                            bg="pink")

        search_btn.place(relx=.7, rely=.09)

    def closeacn_screen():
        ifrm = Frame(frm, highlightbackground="black", highlightthickness=2)
        ifrm.configure(bg="white")
        ifrm.place(relx=.11, rely=.15, relwidth=.75, relheight=.6)

        lb1_ftitle = Label(ifrm, text="This is close account screen",
                           font=("arial", 20, "bold"), bg="white", fg="purple")
        lb1_ftitle.pack()

        def close():
            acn = (e_acn.get())

            conobj = sqlite3.connect(database="bank.sqlite")
            curobj = conobj.cursor()
            query = "select * from users where acn=?"
            curobj.execute(query, (acn,))
            row = curobj.fetchone()
            conobj.close()
            if row == None:
                messagebox.showerror("Close Account", "Account does not exist")
            else:
                gen_otp = random.randint(1000, 9999)
                print("Database Row:", row)

                mailhandler.send_closeacn_email(row[3], row[1], gen_otp)
                user_otp = simpledialog.askinteger("Close Account", "Enter OTP")
                if user_otp is None:
                    return

                if user_otp == gen_otp:
                    conobj = sqlite3.connect(database="bank.sqlite")
                    curobj = conobj.cursor()
                    query = "delete from users where acn=?"
                    curobj.execute(query, (acn,))
                    conobj.commit()
                    conobj.close()
                    messagebox.showinfo("Close account ", "Account closed")
                else:
                    messagebox.showerror("Close account ", "Invalid OTP")

                

        lb1_acn = Label(ifrm,
                        text="Account No",
                        font=("Times New Roman", 20, "bold"),
                        bg="white")

        lb1_acn.place(relx=.15, rely=.1)

        e_acn = Entry(ifrm, font=("arial", 20, "bold"), bd=5)
        e_acn.place(relx=.35, rely=.1)

        close_btn = Button(ifrm, command=close,
                           text="✖️close",
                           bd=5,
                           font=("Times New Roman", 15, "bold"),
                           bg="pink")

        close_btn.place(relx=.7, rely=.08)

    openacn_btn = Button(frm,
                         text="Open Account",
                         bd=5,
                         font=("Times New Roman", 20, "bold"),
                         bg="blue",
                         fg="white",
                         command=openacn_screen)

    openacn_btn.place(relx=.1, rely=.05)

    viewacn_btn = Button(frm,
                         text="View Account",
                         bd=5,
                         font=("Times New Roman", 20, "bold"),
                         bg="green",
                         fg="white",
                         command=viewacn_screen)

    viewacn_btn.place(relx=.3, rely=.05)

    closeacn_btn = Button(frm,
                          text="Close Account",
                          bd=5,
                          font=("Times New Roman", 20, "bold"),
                          bg="red",
                          fg="white",
                          command=closeacn_screen)

    closeacn_btn.place(relx=.5, rely=.05)


def fp_screen():
    frm = Frame(root, highlightbackground="black", highlightthickness=2)
    frm.configure(bg="powder blue")
    frm.place(relx=0, rely=.18, relwidth=1, relheight=.76)

    def back_click():
        frm.destroy()
        main_screen()
        
    def fp_otp():
        user_acn=e_acn.get()
        user_email=e_email.get()
        
        conobj = sqlite3.connect(database="bank.sqlite")
        curobj = conobj.cursor()
        query = "select name,pwd from users where acn=? and email=?"
        curobj.execute(query, (user_acn,user_email))
        tup = curobj.fetchone()
        conobj.close()
        
        if tup==None:
            messagebox.showerror("Forget Password","Account does not exist")
            return
        gen_otp=random.randint(1000,9999)
        try:
            mailhandler.send_fpotp_email(user_email, tup[0], gen_otp)
            messagebox.showinfo("Success", "OTP sent successfully")
        except Exception as e: 
            messagebox.showerror("Email Error", f"OTP send nahi ho paya:\n{e}")
        user_otp=simpledialog.askinteger("dForget Pass","OTP")
        if user_otp==None:
            return
        if gen_otp==user_otp:
            messagebox.showinfo("Forgot Password",f"Your Pass={tup[1]}")
        
        
        
        

    back_btn = Button(frm,
                      text="Back",
                      bd=5,
                      font=("Times New Roman", 20, "bold"),
                      bg="pink",
                      command=back_click)

    back_btn.place(relx=0, rely=0)

    lb1_acn = Label(frm,
                    text="User Acn",
                    font=("Times New Roman", 20, "bold"),
                    bg="pink")

    lb1_acn.place(relx=.4, rely=.2)

    e_acn = Entry(frm, font=("arial", 20, "bold"), bd=5)
    e_acn.place(relx=.50, rely=.2)

    lb1_email = Label(frm,
                      text="User Email",
                      font=("Times New Roman", 20, "bold"),
                      bg="pink")

    lb1_email.place(relx=.4, rely=.3)

    e_email = Entry(frm, font=("arial", 20, "bold"), bd=5)
    e_email.place(relx=.50, rely=.3)

    otp_btn = Button(frm,
                     text="Validate & Send OTP",
                     bd=5,
                     font=("Times New Roman", 20, "bold"),
                     bg="pink",command=fp_otp)

    otp_btn.place(relx=.55, rely=.43)


def main_screen():
    frm = Frame(root, highlightbackground="black", highlightthickness=2)
    frm.configure(bg="powder blue")
    frm.place(relx=0, rely=.18, relwidth=1, relheight=.76)

    def fp_click():
        frm.destroy()
        fp_screen()

    def login_click():
        global user_acn

        user_type = cb_user.get()
        user_acn = e_acn.get()
        user_pass = e_pass.get()
        user_captcha = e_captcha.get()

        if user_type == "Admin" and user_acn == "0" and user_pass == "Admin" and user_captcha == captch.replace(" ", ""):
            frm.destroy()
            admin_screen()

        elif user_type == "Customer" and user_captcha == captch.replace(" ", ""):
            conobj = sqlite3.connect(database="bank.sqlite")
            curobj = conobj.cursor()
            query = "select * from users where acn=? and pwd=?"
            curobj.execute(query, (user_acn, user_pass))
            row = curobj.fetchone()
            conobj.close()

            if row is None:
                messagebox.showerror("Login", "Invalid ACN/Pass")
            else:
                frm.destroy()
                customer_screen()
        else:
            messagebox.showerror("Login Error", "Invalid Username, Password, or Captcha")

    def reset():
        e_acn.delete(0, "end")
        e_pass.delete(0, "end")
        e_captcha.delete(0, "end")
        cb_user.current(2)

    lb1_user = Label(frm,
                     text="User Type",
                     font=("Times New Roman", 20, "bold"),
                     bg="pink")

    lb1_user.place(relx=.4, rely=.1)

    cb_user = Combobox(frm,
                       values=["Customer", "Admin", "---Select---"],
                       font=("arial", 25, "bold"))

    cb_user.current(2)
    cb_user.place(relx=.5, rely=.1)

    lb1_acn = Label(frm,
                    text="User Acn",
                    font=("Times New Roman", 20, "bold"),
                    bg="pink")

    lb1_acn.place(relx=.4, rely=.2)

    e_acn = Entry(frm, font=("arial", 20, "bold"), bd=5)
    e_acn.place(relx=.50, rely=.2)

    lb1_pass = Label(frm,
                     text="User Pass",
                     font=("Times New Roman", 20, "bold"),
                     bg="pink")

    lb1_pass.place(relx=.4, rely=.3)

    e_pass = Entry(frm,
                   font=("arial", 20, "bold"),
                   bd=5,
                   show="*")

    e_pass.place(relx=.50, rely=.3)

    captch = mygenrator.generate_captcha()

    lb1_show_cap = Label(frm,
                         text=captch,
                         font=("arial", 20, "bold italic"),
                         bg="white",
                         fg="purple",
                         width=8)

    lb1_show_cap.place(relx=.5, rely=.4)

    def refresh_captcha():
        nonlocal captch
        captch = mygenrator.generate_captcha()
        lb1_show_cap.configure(text=captch)

    ref_btn = Button(frm,
                     text="\u21aa Refresh",
                     bd=5,
                     font=("arial", 15),
                     command=refresh_captcha)

    ref_btn.place(relx=.62, rely=.4)

    lb1_captcha = Label(frm,
                        text="User Captcha",
                        font=("Times New Roman", 20, "bold"),
                        bg="pink")

    lb1_captcha.place(relx=.37, rely=.5)

    e_captcha = Entry(frm, font=("arial", 20, "bold"), bd=5)
    e_captcha.place(relx=.50, rely=.5)

    login_btn = Button(frm,
                       text="\u21aa Login",
                       bd=5,
                       font=("Times New Roman", 20, "bold"),
                       bg="pink",
                       command=login_click)

    login_btn.place(relx=.51, rely=.6)

    reset_btn = Button(frm,
                       text="Reset",command=reset,
                       bd=5,
                       font=("Times New Roman", 20, "bold"),
                       bg="pink")

    reset_btn.place(relx=.63, rely=.6)

    fp_btn = Button(frm,
                    text="Forgot Password",
                    bd=5,
                    font=("Times New Roman", 20, "bold"),
                    bg="pink",
                    command=fp_click)

    fp_btn.place(relx=.50, rely=.8)


# ---------------- ROOT WINDOW ---------------- #

root = Tk()
root.state("zoomed")
root.configure(bg="pink")
root.resizable(width=False, height=False)

lb1_title = Label(root,
                  text="Banking Simulation",
                  font=("Times New Roman", 28, "bold"),
                  bg="pink")

lb1_title.pack()

lb1_dt = Label(root,
               text=time.strftime("%A, %b %d %Y \u23f1 %r"),
               font=("Times New Roman", 20, "bold"),
               bg="pink",
               fg="blue")

lb1_dt.pack(pady=20)

update_time()

# ---------------- IMAGE ---------------- #
try:
    img = Image.open("bank_logo.jpg")
    img = img.resize((250, 150))
    imgtk = ImageTk.PhotoImage(img, master=root)
    lb1_logo = Label(root, image=imgtk)
    lb1_logo.image = imgtk
    lb1_logo.place(relx=0, rely=0)
except Exception:
    lb1_logo = Label(root, text="BANK LOGO", bg="grey", width=20, height=5)
    lb1_logo.place(relx=0, rely=0)

# ---------------- FOOTER ---------------- #

lb1_footer = Label(root,
                   text="Developed By : Ritesh Pandey",
                   font=("Times New Roman", 20, "bold"),
                   bg="pink",
                   fg="blue")

lb1_footer.pack(side="bottom", pady=10)

main_screen()

root.mainloop()
