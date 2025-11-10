from tkinter import *
from tkinter.ttk import *
from time import strftime

t=Tk()
t.title("clock")

def time():
    H= int(strftime('%H'))
    M= int(strftime('%M'))
    S= int(strftime('%S'))
    am_pm= "AM" if H < 12 else "PM"

    H = H % 12
    timer=f"{H}:{M}:{S} {am_pm}"
    label.config(text=timer)
    label.after(1000,time)

 

label=Label(t, font=("Times New Roman",50),background="red", foreground="black")   
label.pack()
time()
t.mainloop()