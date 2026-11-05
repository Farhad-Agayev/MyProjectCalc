from  tkinter import *

window = Tk()
# window.geometry("1920x1080")
window.resizable(False , False )
window.state("zoomed")
window.title("Farkhad's.com")
window.config(bg = "white")


def clear():
    login1 = entry_1.get()
    password = entry_2.get()

    if login1 == "" or password == "":
        label = Label(window, text="Заполните все поля!",
              fg="red", font=("Arial", 18))
        label.place(x=700, y=650)



    else:
        entry_1.delete(0, END)
        entry_2.delete(0, END)

        label2 = Label(window,text=f"Добро пожаловать, {login1}!",font=("Arial", 18),fg="green",bg="white")
        label2.place(x=700, y=650)



    # Label(window, text=f"Добро пожаловать, {login1}!",
    #       font=("Arial", 20, ),
    #       fg="green", bg="white").place(x=700, y=650)


register_label = Label(window, text = "Registrator" , font = ("Arial", 40, "bold") , fg = "dark blue" , bg = "white")
register_label.place(x = 613, y = 150)

login = Label(window, text = "login", font = ("Arial", 25,"bold") , fg = "black", bg = "white")
login.place(x= 500 , y= 250)

entry_1 = Entry(window , width = 20,font = ("Arial", 20,), relief="solid",  highlightthickness=4 , highlightbackground="blue" ,  highlightcolor="blue")
entry_1.place(x=500 , y = 300)

password = Label(window, text = "password" , font = ("Arial", 25 , "bold"), fg = "black", bg = "white")
password.place(x = 500 , y = 380)

entry_2 = Entry(window,width = 20,font = ("Arial", 20,), relief="solid",  highlightthickness=4 , highlightbackground="blue" ,  highlightcolor="blue" )
entry_2.place(x = 500 , y=438)

btn = Button(window, text = "Sign in" , font = ("Arial", 20,"bold"), width = 10 , height = 2 , bg = "darkblue", fg= "white" ,
             command = lambda: clear())
btn.place(x = 1000 , y= 550)








window.mainloop()