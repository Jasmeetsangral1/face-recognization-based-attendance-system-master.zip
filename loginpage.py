
from tkinter import *
import tkinter.font as tkFont
import tkinter
from PIL import Image, ImageTk
c=Tk()
c.geometry("1800x900")
p=StringVar()
q=StringVar()


bg = PhotoImage(file="er.png")
width= c.winfo_screenwidth()


height= c.winfo_screenheight()
print(width,height)
# Create an object of type Font from tkinter.
Desired_font = tkinter.font.Font( family = "Comic Sans MS",
                                 size = 40,
                                 weight = "bold")
l=Label(c, image=bg)

l.place(width=1800,height=900,x=0,y=50)



image = Image.open('jo.png')
image = ImageTk.PhotoImage(image)

# Create a label to display the image
image_label = Label(c, image=image)
image_label.place(x=0,y=0)

# Start the Tkinter event loop


def bye():
    c.destroy()

    import up
def hello():
    n=p.get()
    m=q.get()
    if(m=="sej" and n=="123"):
        c.destroy()
        
        import menu
    else:
        ll=Label(text="Not valid ",fg="red").place(x=700,y=200)
        
normal_font = tkFont.Font(family="Arial", size=15, weight=tkFont.NORMAL)

ee=Entry(textvariable =q).place(x=640,y=476,width=270, height=50)
normal_font = tkFont.Font(family="Arial", size=15, weight=tkFont.NORMAL)

ee=Entry(show="*",textvariable =p).place(x=640,y=594,width=273, height=32)
b=Button(text="login",width=7,command=hello,font=normal_font).place(x=659,y=700,width=272, height=32)
b=Button(text="Signup",width=7,command=bye,font=normal_font).place(x=659,y=750,width=272, height=32)


c.mainloop( )






















