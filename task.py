from customtkinter import *

scr = CTk()
scr.geometry("450x450")
CTkLabel(scr,text="Welcome in to-do-list",font=("arial",20,"bold")).pack()
task_input = CTkEntry(scr,placeholder_text="Enter your task:",font=("arial",20,"bold"),width=250)
task_input.pack()
def add():
    check = CTkCheckBox(scr,text=task_input.get(),font=("arial",20,"bold"))
    check.pack()

    def delete():
        check.pack_forget()
        d.pack_forget()

    d=CTkButton(scr,text="-",font=("arial",20,"bold"),command=delete,fg_color="#AD0000")
    d.pack()

CTkButton(scr,text="+",font=("arial",20,"bold"),command=add,fg_color="#156900").pack()


scr.mainloop()