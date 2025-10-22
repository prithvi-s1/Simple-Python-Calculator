from tkinter import *
import ctypes

ctypes.windll.shcore.SetProcessDpiAwareness(1)

calculation = ""

def add_to_calculation(symbol):
    global calculation

    calculation += str(symbol)
    output.delete(1.0, "end")
    output.insert(1.0, calculation)

def evaluate_calculation():
    global calculation
    
    try:
        result = str(eval(calculation))
        calculation=""
        
        output.delete(1.0, "end")
        output.insert(1.0, result)

    except:
        clear_field()
        output.insert(1.0, "Error")

def clear_field():
    global calculation

    calculation = ""
    output.delete(1.0, "end")
    

root = Tk()

root.title("calculator")


output = Text(root, height=2, bg='#303030', fg='white', font='Arial 34', borderwidth=0, )
output.pack()

buttonframe = Frame(root)
buttonframe.columnconfigure(0,weight=1)
buttonframe.columnconfigure(1,weight=1)
buttonframe.columnconfigure(2,weight=1)
buttonframe.columnconfigure(3,weight=1)

buttonframe.rowconfigure(0,weight=1)
buttonframe.rowconfigure(1,weight=1)
buttonframe.rowconfigure(2,weight=1)
buttonframe.rowconfigure(3,weight=1)
buttonframe.rowconfigure(4,weight=1)
buttonframe.rowconfigure(5,weight=1)

btn0 = Button(buttonframe, text="0", bg='#656666',font='Arial 13', fg='white', borderwidth=0,command=lambda: add_to_calculation(0))
btn0.grid(row=5, column=1, sticky=W+E+N+S, columnspan = 1)

btn1 = Button(buttonframe, text="1", bg='#656666',font='Arial 13', fg='white', borderwidth=0,command=lambda: add_to_calculation(1))
btn1.grid(row=4, column=0, sticky=W+E+N+S)

btn2 = Button(buttonframe, text="2", bg='#656666',font='Arial 13', fg='white', borderwidth=0,command=lambda: add_to_calculation(2))
btn2.grid(row=4, column=1, sticky=W+E+N+S)

btn3 = Button(buttonframe, text="3", bg='#656666',font='Arial 13', fg='white', borderwidth=0,command=lambda: add_to_calculation(3))
btn3.grid(row=4, column=2, sticky=W+E+N+S)

btn4 = Button(buttonframe, text="4", bg='#656666',font='Arial 13', fg='white', borderwidth=0,command=lambda: add_to_calculation(4))
btn4.grid(row=3, column=0, sticky=W+E+N+S)

btn5 = Button(buttonframe, text="5", bg='#656666',font='Arial 13', fg='white', borderwidth=0,command=lambda: add_to_calculation(5))
btn5.grid(row=3, column=1, sticky=W+E+N+S)

btn6 = Button(buttonframe, text="6", bg='#656666',font='Arial 13', fg='white', borderwidth=0,command=lambda: add_to_calculation(6))
btn6.grid(row=3, column=2, sticky=W+E+N+S)

btn7 = Button(buttonframe, text="7", bg='#656666',font='Arial 13', fg='white', borderwidth=0,command=lambda: add_to_calculation(7))
btn7.grid(row=2, column=0, sticky=W+E+N+S)

btn8 = Button(buttonframe, text="8", bg='#656666',font='Arial 13', fg='white', borderwidth=0,command=lambda: add_to_calculation(8))
btn8.grid(row=2, column=1, sticky=W+E+N+S)

btn9 = Button(buttonframe, text="9", bg='#656666',font='Arial 13', fg='white', borderwidth=0,command=lambda: add_to_calculation(9))
btn9.grid(row=2, column=2, sticky=W+E+N+S)

btndiv = Button(buttonframe, text="/", bg='#4d4d4d',font='Arial 13', fg='white', borderwidth=0,command=lambda: add_to_calculation("/"))
btndiv.grid(row=1, column=3, sticky=W+E+N+S)

btnmul = Button(buttonframe, text="×", bg='#4d4d4d',font='Arial 13', fg='white', borderwidth=0,command=lambda: add_to_calculation("*"))
btnmul.grid(row=2, column=3, sticky=W+E+N+S)

btnsub = Button(buttonframe, text="-", bg='#4d4d4d',font='Arial 13', fg='white', borderwidth=0,command=lambda: add_to_calculation("-"))
btnsub.grid(row=3, column=3, sticky=W+E+N+S)

btnadd = Button(buttonframe, text="+", bg='#4d4d4d',font='Arial 13', fg='white', borderwidth=0,command=lambda: add_to_calculation("+"))
btnadd.grid(row=4, column=3, sticky=W+E+N+S)

btnfloat = Button(buttonframe, text=".", bg='#656666',font='Arial 13', fg='white', borderwidth=0,command=lambda: add_to_calculation("."))
btnfloat.grid(row=5, column=2, sticky=W+E+N+S)

btnans = Button(buttonframe, text="=", bg='#08fcdc',font='Arial 13', fg='white', borderwidth=0,command=evaluate_calculation)
btnans.grid(row=5, column=3, sticky=W+E+N+S)

btnopen = Button(buttonframe, text="(", bg='#4d4d4d',font='Arial 13', fg='white', borderwidth=0,command=lambda: add_to_calculation("("))
btnopen.grid(row=0, column=0, sticky=W+E+N+S)

btnclose = Button(buttonframe, text=")", bg='#4d4d4d',font='Arial 13', fg='white', borderwidth=0,command=lambda: add_to_calculation(")"))
btnclose.grid(row=0, column=1, sticky=W+E+N+S)

btnclr = Button(buttonframe, text="C", bg='#454444',font='Arial 13', fg='white', borderwidth=0,command=lambda: clear_field())
btnclr.grid(row=0, column=2, sticky=W+E+N+S, columnspan=2)

btninv = Button(buttonframe, text="π", bg='#4d4d4d',font='Arial 13', fg='white', borderwidth=0,command=lambda: add_to_calculation("3.14"))
btninv.grid(row=1, column=0, sticky=W+E+N+S)

btnsqr = Button(buttonframe, text="x^n", bg='#4d4d4d',font='Arial 13', fg='white', borderwidth=0,command=lambda: add_to_calculation("**"))
btnsqr.grid(row=1, column=1, sticky=W+E+N+S)

btnsqrt = Button(buttonframe, text="√x", bg='#4d4d4d',font='Arial 13', fg='white', borderwidth=0,command=lambda: add_to_calculation("**0.5"))
btnsqrt.grid(row=1, column=2, sticky=W+E+N+S, )

btnrem = Button(buttonframe, text="%", bg='#656666',font='Arial 13', fg='white', borderwidth=0,command=lambda: add_to_calculation('%'))
btnrem.grid(row=5, column=0, sticky=W+E+N+S, columnspan = 1)

buttonframe.pack(fill='both', expand=1)

root.geometry("375x600")

root.configure(bg='#303030')

root.mainloop()

