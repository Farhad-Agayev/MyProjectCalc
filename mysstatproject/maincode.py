from tkinter import *
from PIL import Image ,ImageTk
from data import load_student, save_students


window = Tk()
window.state("zoomed")
window.resizable(False, False)
# window.iconbitmap("../project3/iconM.ico")
window.title("MyStat")
window.iconbitmap("mystat.ico.ico")

# image = Image.open("mystat_image.png")
# image = image.resize((1050,1080))
# photo = ImageTk.PhotoImage(image)
# foto = Label(window, image = photo)
# foto.place(x=855, y = 0)

message_label = Label(window, text="", fg="red", font=("Arial", 15 , ))
message_label.place(x=300, y=500)

def show_pass():
    if password_entry.cget("show") == "*":
        password_entry.config(show="")
    else:

        password_entry.config(show="*")


def student_profile():
    student_window =Toplevel(window)
    student_window.title(f"Профиль ученика (цы) !")
    student_window.geometry("600x400")
    student_window.iconbitmap("mystat.ico.ico")





def profil_sama():
    sama_window =Toplevel(window)
    sama_window.title("Учительский профиль")
    sama_window.geometry("600x400")
    sama_window.iconbitmap("mystat.ico.ico")


    students = load_student()

    entries = []

    Label(sama_window, text="Студенты",
          font=("Arial", 25, "bold")).pack(pady=15)

    for student in students:
        frame = Frame(sama_window)
        frame.pack(pady=10)

        Label(frame, text=student["name"],
              font=("Arial", 15)).pack(side="left", padx=10)

        grade_entry = Entry(frame, width=10)
        grade_entry.pack(side="left", padx=10)

        grades = student["grades"]

        if len(grades) > 0:
            sred = round(sum(grades)/len(grades), 1)
        else:
            sred = 0

        sred_label = Label(frame, text="Средний балл: " + str(sred))
        sred_label.pack(side = "left" , padx =10)

        entries.append((student, grade_entry, sred))

        save_students(students)










        entries.append((student, grade_entry))
        # Label(sama_window , text = student["name"]).pack()
        # Label(sama_window, text=student["grades"]).pack()



def login():
    name = login_entry.get().strip().lower()
    password = password_entry.get()
    if name == "" or password == "":
        message_label.config(text="Заполните все поля!" , fg = "red")


    elif name == "sama" and password == "123":
        profil_sama()

    elif name == "ferhad" and password == "123456":
        student_profile()



    else:
        message_label.config(text="Неправильный логин или пароль!" , fg = "red")





# def register():

    # if login_entry.get() == "" or password_entry.get() == "":
    #     message_label.config(text="Заполните все поля до конца!")
    #     return
    # else:
    #     window.destroy()

def show_registor():
    global photo, login_entry, password_entry
    image = Image.open("mystat_image.png")
    image = image.resize((1050,1080))
    photo = ImageTk.PhotoImage(image)
    foto = Label(window, image = photo)
    foto.place(x=855, y = 0)


    text_mystat = Label(window,text ="MyStat",fg="purple",font=("Arial", 30, "bold"))
    text_mystat.place(x=20, y = 20 )

    login_label = Label(window,text ="Login",fg="black",font=("Arial", 30, "bold"))
    login_label.place(x = 430, y= 280)

    login_entry = Entry(window, fg= "gray", width=20,font=("Arial", 25, "bold"))
    login_entry.insert(0,"")
    login_entry.place(x=300, y= 350)

    password_entry = Entry(window, fg= "gray", width=20,font=("Arial", 25, "bold"), show="*")
    # password_entry.insert(0, "******")
    password_entry.place(x=300, y= 445)

    login_btn = Button(window, text = "Login", bg= "purple",fg="white", width=18,font=("Arial", 25, "bold") , command = login)
    login_btn.place(x=300, y= 550)

    showpass_btn = Button(text = "Показать пароль" , font= ("Arial" , 10), bg = "grey", width = 13, height = 1 , command = show_pass)
    showpass_btn.place (x = 650 , y = 507)



show_registor()
window.mainloop()