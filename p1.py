from tkinter import *
root = Tk()
root.geometry("500x500")
root.title("My GUI")
Label(root, text="Number1").grid(row=0,column=0)
no1=IntVar()
Entry(root, textvariable=no1).grid(row=0,column=1)
Label(root,text="Number2").grid(row=1,column=0)
no2=IntVar()
Entry(root, textvariable=no2).grid(row=1,column=1)
res=IntVar()
Label(root, text="Result").grid(row=3,column=0)
Entry(root, textvariable=res).grid(row=3,column=1)
def addition():
    a=no1.get()
    b=no2.get()
    c=(a+b)
    res.set(c)
def subtraction():
    a=no1.get()
    b=no2.get()
    c=a-b
    res.set(c)
Button(root,text="Add",command=addition).grid(row=2,column=0)
Button(root,text="Subtract",command=subtraction).grid(row=2,column=1)
root.mainloop()





