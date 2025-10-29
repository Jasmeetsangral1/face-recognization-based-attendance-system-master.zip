
from tkinter import *

from PIL import ImageTk, Image
import tkinter.font as tkFont
import os
root = Tk()
root.title('Menu Demonstration')


def about():
    s=Tk()
    T = Text(s, height = 5, width = 752)
 
# Create label
    
    
    font = tkFont.Font(family="Helvetica", size=12, weight="bold")
    label = Label(s, text="The face recognition is a technique to identify or verify the face from the digital images or video frame.\n A human can quickly identify the faces without much effort. It is an effortless task for us,\n but it is a difficult task for a computer.\n There are various complexities, such as low resolution, occlusion, illumination variations, etc. \nThese factors highly affect the accuracy of the computer to recognize the face more effectively.\n First, it is necessary to understand the difference between face detection and face recognition.", font=font)
    label.place(x=100,y=500)
    
    

    
def hello():
    root.destroy()
    import train
# creating tkinter window

# Creating Menubar
menubar = Menu(root)

# Adding File Menu and commands
file = Menu(menubar, tearoff = 0)
menubar.add_cascade(label ='New Attendance', menu = file)
file.add_command(label ='Take Attendance', command = hello)


# Adding Edit Menu and commands
edit = Menu(menubar, tearoff = 0)
menubar.add_cascade(label ='User', menu = edit)
edit.add_command(label ='View Users', command = None)


# Adding Help Menu
#help_ = Menu(menubar, tearoff = 0)
#menubar.add_cascade(label ='About', menu = help_)
#help_.add_command(label ='About Project', command = about)





T = Text(root, height = 5, width = 452)
 
# Create label
l = Label(root, text = "The face recognition is a technique to identify or verify the face from the digital images or video frame.\n A human can quickly identify the faces without much effort. It is an effortless task for us,\n but it is a difficult task for a computer.\n There are various complexities, such as low resolution, occlusion, illumination variations, etc. \nThese factors highly affect the accuracy of the computer to recognize the face more effectively.\n First, it is necessary to understand the difference between face detection and face recognition.")
l.config(font =("Courier", 14))
l.place(x=200,y=500)

















img = ImageTk.PhotoImage(Image.open("yot.png")) 
  
# reading the image 
panel = Label(root, image = img) 
  
# setting the application 
panel.place(x=500,y=10)

# display Menu
root.config(menu = menubar)
root.configure(bg="#96B7C8")






mainloop()
