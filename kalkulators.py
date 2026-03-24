from tkinter import *
import tkinter as tk
from tkinter import ttk
from math import*
#from PIL import ImageTk, image 

mansLogs=Tk()
mansLogs.title("Kalkulators")
mansLogs.geometry("400x400")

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
    global number
    global mathOp
    global num1
    global num3
    mathOp=command
    num1=(float(e.get()))
    e.delete(0,END)
    return 0

def Clear():
    e.delete(0,END)
    num1=0
    matOp=""
    return 0

btn0=Button(mansLogs,text="0",padx="40",pady="20", command=lambda:btnClick(0))
btn0.grid(row=5,column=1,) 
btn1=Button(mansLogs,text="1",padx="40",pady="20", command=lambda:btnClick(1))
btn1.grid(row=4,column=0)
btn2=Button(mansLogs,text="2",padx="40",pady="20", command=lambda:btnClick(2))
btn2.grid(row=4,column=1)
btn3=Button(mansLogs,text="3",padx="40",pady="20",command=lambda:btnClick(3))
btn3.grid(row=4,column=2)
btn4=Button(mansLogs,text="4",padx="40",pady="20",command=lambda:btnClick(4))
btn4.grid(row=3,column=0)
btn5=Button(mansLogs,text="5",padx="40",pady="20",command=lambda:btnClick(5))
btn5.grid(row=3,column=1)
btn6=Button(mansLogs,text="6",padx="40",pady="20",command=lambda:btnClick(6))
btn6.grid(row=3,column=2)
btn7=Button(mansLogs,text="7",padx="40",pady="20",command=lambda:btnClick(7))
btn7.grid(row=2,column=0)
btn8=Button(mansLogs,text="8",padx="40",pady="20",command=lambda:btnClick(8))
btn8.grid(row=2,column=1)
btn9=Button(mansLogs,text="9",padx="40",pady="20",command=lambda:btnClick(9))
btn9.grid(row=2,column=2)
btnSum=Button(mansLogs,text="+",padx="40",pady="20",command=lambda:btnCommand("+"))
btnSum.grid(row=4,column=3)
btnCl=Button(mansLogs,text="C",padx="40",pady="20")
btnCl.grid(row=1,column=0)
btnSub=Button(mansLogs,text="-",padx="40",pady="20",command=lambda:btnCommand("-"))
btnSub.grid(row=3,column=3)
btnKv=Button(mansLogs,text="x²",padx="40",pady="20")
btnKv.grid(row=1,column=1)
btnMul=Button(mansLogs,text="X",padx="40",pady="20", command=lambda:btnCommand("*"))
btnMul.grid(row=2,column=3)
btnDiv=Button(mansLogs,text="/",padx="40",pady="20", command=lambda:btnCommand("/"))
btnDiv.grid(row=1,column=3)
btnZim=Button(mansLogs,text="+/-",padx="40",pady="20")
btnZim.grid(row=5,column=0)
btnVie=Button(mansLogs,text="=",padx="40",pady="20", command=vienads)
btnVie.grid(row=5,column=3)
btnSak=Button(mansLogs,text="√",padx="40",pady="20")
btnSak.grid(row=1,column=2)
btnLog=Button(mansLogs,text="Log",padx="40",pady="20")
btnLog.grid(row=5,column=2)




e=Entry(mansLogs,width=15,bd=20,font=("ArialBlack",20))
e.grid(row=0,column=0, columnspan=4)












mansLogs.mainloop()

