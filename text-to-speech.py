from customtkinter import *
import pyttsx3

en = pyttsx3.init()

scr = CTk()
scr.geometry("450x450")
CTkLabel(scr,text="Welcome text to speech app",font=("arial",20,"bold")).pack(pady=5)
text_input = CTkEntry(scr,placeholder_text="Enter any text",font=("arial",20,"bold"),width=250)
text_input.pack(pady=5)

def tos():
    en.say(text_input.get())
    en.runAndWait()

CTkButton(scr,text="Text to speech",command=tos,font=("arial",20,"bold")).pack(pady=5)


scr.mainloop()