
from tkinter import *
import tkinter.font as tkFont
import tkinter
#import mysql.connector
import mysql.connector
from PIL import Image, ImageTk
c=Tk()
c.geometry("1800x900")
p=StringVar()
q=StringVar()


bg = PhotoImage(file="black.png")
width= c.winfo_screenwidth()


height= c.winfo_screenheight()
print(width,height)
# Create an object of type Font from tkinter.
Desired_font = tkinter.font.Font( family = "Comic Sans MS",
                                 size = 40,
                                 weight = "bold")
l=Label(c, image=bg)

l.place(width=1800,height=1800,x=0,y=50)



image = Image.open('ups.png')
image = ImageTk.PhotoImage(image)

# Create a label to display the image
image_label = Label(c, image=image)
image_label.place(x=0,y=0)

# Start the Tkinter event loop



def hello():
    m = p.get()
    n = q.get()
    o = r.get()
    s = t.get()
    #c.destroy()
    #import menu
     
    mydb = mysql.connector.connect(host="localhost", user="root", password="", database="sej")
    cursor = mydb.cursor()

    cursor.execute('INSERT INTO register(name, email,phone,dob)VALUES (%s, %s, %s, %s)', (m, n, o, s))

    
    mydb.commit()
    mydb.close()
q = StringVar()
p = StringVar()
r = StringVar()
t = StringVar()        

normal_font = tkFont.Font(family="Arial", size=15, weight=tkFont.NORMAL)

ee=Entry(textvariable =q).place(x=512,y=225,width=258, height=50)
normal_font = tkFont.Font(family="Arial", size=15, weight=tkFont.NORMAL)


ee=Entry(show="*",textvariable =p).place(x=512,y=399,width=258, height=50)

ek=Entry(textvariable =r).place(x=512,y=310,width=258, height=50)
normal_font = tkFont.Font(family="Arial", size=15, weight=tkFont.NORMAL)

ek=Entry(textvariable =t).place(x=512,y=490,width=258, height=50)
normal_font = tkFont.Font(family="Arial", size=15, weight=tkFont.NORMAL)

b=Button(text="signin",width=7,command=hello,font=normal_font).place(x=522,y=570,width=235, height=50)



c.mainloop( )
