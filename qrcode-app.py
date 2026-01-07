from customtkinter import *
import qrcode
from pyzbar.pyzbar import decode
from customtkinter import filedialog
from PIL import Image


scr = CTk()

CTkLabel(scr,text="choose:").pack()
def choose_create():
    scr.destroy()
    app1 = CTk()
    app1.geometry("500x500")
    CTkLabel(app1,text="Enter any text or link:").pack()
    text_input=CTkEntry(app1,width=350)
    text_input.pack()

    def create():
        img = qrcode.make(text_input.get())
        img.save("qr.ico")
        img.show()
    CTkButton(app1,text="create your qrcode",command=create).pack()

    app1.mainloop()
CTkButton(scr,text="create qrcode",command=choose_create).pack(pady=5)

def choose_scanner():
    scr.destroy()
    app2 = CTk()
    app2.geometry("400x400")

    CTkLabel(app2,text="Welcome in qrcode scanner").pack(pady=5)
    def open_file():
        a=filedialog.askopenfilename()
        def scan():
            g=Image.open(a)
            p=decode(g)
            for obj in p:
                CTkLabel(app2,text=obj.data.decode('utf-8')).pack(pady=5)

        CTkButton(app2,text="scanning now",command=scan).pack(pady=5)

    CTkButton(app2,text="open file",command=open_file).pack(pady=5)

    app2.mainloop()
CTkButton(scr,text="qrcode scanner",command=choose_scanner).pack(pady=5)


scr.mainloop()