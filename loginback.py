import customtkinter as ctk
from tkinter import *

app = Tk() 
app.geometry("400x400") 
app.title("Modern Login UI using Customtkinter") 
  
bg = PhotoImage(file = "back.png") 
  
# Show image using label 
label1 = Label( app, image = bg) 
label1.place(x = 0, y = 0)

app.configure(bg="darkblue")
