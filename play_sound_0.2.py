from customtkinter import *
from customtkinter import filedialog
from pygame import mixer

mixer.init()
scr = CTk()
scr.geometry("400x400")

CTkLabel(scr,text="hallo in playsound")
def open():
    a=filedialog.askopenfilename()
    
    def play_sound():
        mixer.music.load(a)
        mixer.music.play()
    CTkButton(scr,text="play sound",command=play_sound).pack(pady=5)
    def stop():
       mixer.music.pause() 

    CTkButton(scr,text="stop_music",command=stop).pack(pady=5)

    def unstop():
        mixer.music.unpause()


    CTkButton(scr,text="resume_music",command=unstop).pack(pady=5)


CTkButton(scr,text="open mp3 file",command=open).pack(pady=5)



scr.mainloop()