'''import tkinter
from tkinter import *
a=Tk()
a.configure(bg="LAVENDER")
a.geometry("500x500")
a.title("Welcome")
l1=Label(a,text="Name :")
l1.grid(row=0,column=0)
e1=Entry(a)
e1.grid(row=0,column=1)
l2=Label(a,text="RollNo :")
l2.grid(row=1,column=0)
e2=Entry(a)
e2.grid(row=1,column=1)
l3=Label(a,text="Branch :")
l3.grid(row=2,column=0)
c1=Checkbutton(a,text="CSE")
c1.grid(row=3,column=0)
c2=Checkbutton(a,text="AIML")
c2.grid(row=4,column=0)
#l4=Label(a,text="Gender",fg="pink",bg="blue")
l4=Label(a,text="Gender :")
l4.grid(row=5,column=0)
r1=Radiobutton(a,text="MALE")
r1.grid(row=6,column=0)
r2=Radiobutton(a,text="FEMALE")
r2.grid(row=7,column=0)
l5=Label(a,text="Programming languages -")
l5.grid(row=8,column=2)
lb=Listbox(a,height=3)
lb.insert(0,"Python")
lb.insert(1,"C")
lb.insert(2,"Java")
lb.grid(row=9,column=2)
b=Button(a,text="Submit")
b.grid(row=10,column=1)
a.mainloop()'''





'''from tkinter import *
from tkinter import messagebox
a=Tk()
a.configure(bg="black")
a.geometry("500x500")
def fun():
    messagebox.showinfo("Hello","Successfully Submitted")
b=Button(a,text="Login",command=fun)
b.pack(side=LEFT)'''



'''from tkinter import *
from tkinter.filedialog import askopenfilename
def open_file() :
    file=askopenfilename()
    if file:
       text.delete("1.0",END)
       text.insert(END,open(file).read())
a=Tk()
a.configure(bg="black")
a.geometry("500x500")
b=Button(a,text="Open",command=open_file).pack()
text=Text(a)
text.pack()
a.mainloop()'''



from tkinter import *
a=Tk()
a.geometry("500x500")
l1=Label(a,text="Enter first number :")
l1.grid(row=1,column=0)
e1=Entry(a)
e1.grid(row=1,column=1)
l2=Label(a,text="Enter second number :")
l2.grid(row=2,column=0)
e2=Entry(a)
e2.grid(row=2,column=1)
l3=Label(a,text="Sum :")
l3.grid(row=3,column=1)
e3=Entry(a)
e3.grid(row=3,column=2)
def clicked():
    res=int(e1.get())+int(e2.get())
    e3.insert(0,res)
b=Button(a,text="Click me",command=clicked)
b.grid(row=4,column=2)
a.mainloop()




















