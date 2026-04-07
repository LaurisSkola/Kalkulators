from tkinter import *
import tkinter as tk
from tkinter import ttk
from math import*
#from PIL import ImageTk, image 

mansLogs=Tk()
mansLogs.title("Kalkulators")
mansLogs.geometry("465x445")

def btnClick(number):
    current=e.get() #nolasa doto skaitli
    e.delete(0,END) #nodzēš
    newNumber=str(current)+str(number)
    e.insert(0,newNumber) #ievieto displejā
    return 0

def vienads():
    global num2
    global num1
    num2=(float(e.get()))
    result=0
    if mathOp=="+":
        result=num1+num2
    elif mathOp=="-":
        result=num1-num2
    elif mathOp=="/":
        result=num1/num2
    elif mathOp=="*":
        result=num1*num2
    else:
    
        result=0
    e.delete(0,END)
    e.insert(0,str(result))
    return 0

def btnCommand(command):
    global number #jāiegaumē skaitlis un darbība
    global mathOp #matemātiskais operators
    global num1
    global num3
    mathOp=command #+-*/
    num1=(float(e.get()))
    e.delete(0,END)
    return 0

def Clear():
    e.delete(0,END)
    num1=0
    matOp=""
    return 0

def sakne():
    global operator
    global num1
    global mathOp
    num1=(float(e.get()))
    num1=sqrt(num1)
    e.delete(0,END)
    e.insert(0,num1)
    return 0

def kvad():
    global operator
    global num1
    global mathOp
    num1=(float(e.get())**2)
    e.delete(0,END)
    e.insert(0,num1)
    return 0

def min():
    global operator
    global mathOp #matemātiskais operators
    global num1
    num1=-(float(e.get()))
    e.delete(0,END)
    e.insert(0,str(num1))
    return 0

def logoritms():
    global operator
    global mathOp #matemātiskais operators
    global num1
    num1=(float(e.get()))
    num1=log(num1)
    e.delete(0,END)
    e.insert(0,str(num1))
    return 0

def punkts():
    if e.get()==".":
        pass
    else:
        e.insert(END,'.')


btn0=Button(mansLogs,text="0",padx="43",pady="20",bd=4, font=('Arial Black',10), bg='grey', command=lambda:btnClick(0))
btn0.grid(row=5,column=1,) 
btn1=Button(mansLogs,text="1",padx="43",pady="20",bd=4, font=('Arial Black',10), bg='grey', command=lambda:btnClick(1))
btn1.grid(row=4,column=0)
btn2=Button(mansLogs,text="2",padx="45",pady="20",bd=4, font=('Arial Black',10), bg='grey', command=lambda:btnClick(2))
btn2.grid(row=4,column=1)
btn3=Button(mansLogs,text="3",padx="48",pady="20",bd=4, font=('Arial Black',10), bg='grey',command=lambda:btnClick(3))
btn3.grid(row=4,column=2)
btn4=Button(mansLogs,text="4",padx="43",pady="20",bd=4, font=('Arial Black',10), bg='grey',command=lambda:btnClick(4))
btn4.grid(row=3,column=0)
btn5=Button(mansLogs,text="5",padx="45",pady="20",bd=4, font=('Arial Black',10), bg='grey',command=lambda:btnClick(5))
btn5.grid(row=3,column=1)
btn6=Button(mansLogs,text="6",padx="48",pady="20",bd=4, font=('Arial Black',10), bg='grey',command=lambda:btnClick(6))
btn6.grid(row=3,column=2)
btn7=Button(mansLogs,text="7",padx="43",pady="20",bd=4, font=('Arial Black',10), bg='grey',command=lambda:btnClick(7))
btn7.grid(row=2,column=0)
btn8=Button(mansLogs,text="8",padx="45",pady="20",bd=4, font=('Arial Black',10), bg='grey',command=lambda:btnClick(8))
btn8.grid(row=2,column=1)
btn9=Button(mansLogs,text="9",padx="48",pady="20",bd=4, font=('Arial Black',10), bg='grey',command=lambda:btnClick(9))
btn9.grid(row=2,column=2)
btnSum=Button(mansLogs,text="+",padx="45",pady="20",bd=4, font=('Arial Black',10), bg='cyan',command=lambda:btnCommand("+"))
btnSum.grid(row=4,column=3)
btnCl=Button(mansLogs,text="C",padx="43",pady="20",bd=4, font=('Arial Black',10), bg='cyan', command=Clear)
btnCl.grid(row=1,column=0)
btnSub=Button(mansLogs,text="-",padx="47.5",pady="20",bd=4, font=('Arial Black',10), bg='cyan',command=lambda:btnCommand("-"))
btnSub.grid(row=3,column=3)
btnKv=Button(mansLogs,text="x²",padx="43",pady="20",bd=4, font=('Arial Black',10), bg='cyan',command=kvad)
btnKv.grid(row=1,column=1)
btnMul=Button(mansLogs,text="X",padx="44",pady="20",bd=4, font=('Arial Black',10), bg='cyan', command=lambda:btnCommand("*"))
btnMul.grid(row=2,column=3)
btnDiv=Button(mansLogs,text="/",padx="47.5",pady="20",bd=4, font=('Arial Black',10), bg='cyan', command=lambda:btnCommand("/"))
btnDiv.grid(row=1,column=3)
btnPun=Button(mansLogs,text=".",padx="45",pady="20",bd=4, font=('Arial Black',10), bg='cyan',command=punkts)
btnPun.grid(row=5,column=0)
btnVie=Button(mansLogs,text="=",padx="45",pady="20",bd=4, font=('Arial Black',10), bg='cyan', command=vienads)
btnVie.grid(row=5,column=3)
btnSak=Button(mansLogs,text="√",padx="48",pady="20",bd=4, font=('Arial Black',10), bg='cyan',command=sakne)
btnSak.grid(row=1,column=2)
btnLog=Button(mansLogs,text="Log",padx="40",pady="20",bd=4, font=('Arial Black',10), bg='cyan',command=logoritms)
btnLog.grid(row=5,column=2)




e=Entry(mansLogs,width=15,bd=20,font=("ArialBlack",20))

e.grid(row=0,column=0, columnspan=4) # ievieto režģī












mansLogs.mainloop()

