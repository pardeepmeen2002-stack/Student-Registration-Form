from tkinter import *
from tkinter import messagebox
from database import MYSQL_DB


db = MYSQL_DB(
    host="localhost",
    user="root",
    password="pardeep8281"
)


# ===================== FUNCTION =====================

def submit_btn():

    if name_entry.get() == "" or age_entry.get() == "" or gender_entry.get() == "":

        messagebox.showerror("Error", "All fields required!")

    else:

        db.insert_value(
            name=name_entry.get(),
            age=age_entry.get(),
            gender=gender_entry.get()
        )

        messagebox.showinfo("Success", "Data transferred successfully!")



# ===================== APP =====================

app = Tk()

app.geometry("1000x600")
app.title("Registration Form")
app.config(background="#f0f2f5")


# ===================== HEADING =====================

heading = Label(
    app,
    text="REGESTRATION FORM",
    font="arial 35 bold",
    foreground="#1e3a8a",
    background="#f0f2f5"
)

heading.pack(pady=20)


# ===================== MAIN FRAME =====================

main_frame = LabelFrame(
    app,
    text="Detailed Frame",
    font="arial 18 bold",
    foreground="#1e3a8a",
    background="white",
    width=550,
    height=300,
    bd=3
)

main_frame.place(x=180, y=120)


# ===================== NAME =====================

name = Label(
    main_frame,
    text="Student Name : ",
    font="arial 18 bold",
    bg="white",
    foreground="#333333"
)

name.place(x=20, y=30)


name_entry = Entry(
    main_frame,
    font="arial 18 bold",
    width=20
)

# Added more gap
name_entry.place(x=260, y=30)


# ===================== AGE =====================

age = Label(
    main_frame,
    text="Age : ",
    font="arial 18 bold",
    bg="white",
    foreground="#333333"
)

age.place(x=20, y=90)


age_entry = Entry(
    main_frame,
    font="arial 18 bold",
    width=20
)

age_entry.place(x=260, y=90)


# ===================== GENDER =====================

gender = Label(
    main_frame,
    text="Gender : ",
    font="arial 18 bold",
    bg="white",
    foreground="#333333"
)

gender.place(x=20, y=150)


gender_entry = Entry(
    main_frame,
    font="arial 18 bold",
    width=20
)

gender_entry.place(x=260, y=150)


# ===================== BUTTON =====================

submit = Button(
    app,
    text="SUBMIT",
    font="arial 20 bold",
    fg="white",
    bg="#2563eb",
    activebackground="#1d4ed8",
    activeforeground="white",
    padx=20,
    pady=5,
    command=submit_btn
)

submit.place(x=410, y=470)


# ===================== DATABASE =====================

db.create_db()
db.create_table()


# ===================== MAINLOOP =====================

app.mainloop()