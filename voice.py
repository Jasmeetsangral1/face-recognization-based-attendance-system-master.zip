import customtkinter as ctk
from tkinter import *
import pyttsx3

app = Tk() 
app.geometry("400x400") 
app.title("Modern Login UI using Customtkinter")


def newp():
    app.destroy()
    import loginpage
  
bg = PhotoImage(file = "back.png")

engine = pyttsx3.init()
engine.say('Hello sir, Your admin speaking please start with your attendance')
engine.runAndWait()
  
# Show image using label 
label1 = Label( app, image = bg) 
label1.place(x = 0, y = 0)
photo = PhotoImage(file=r"so.png")



# here, image option is used to
# set image on button
Button(app, text='PROCEED !', image=photo,command=newp).place(x=1300,y=600)
app.configure(bg="white")
app.mainloop()
