from datetime import datetime, timedelta
from dateutil import parser
import customtkinter as ctk 

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

def datum_calculator():
    label.configure(text_color="#FEE715")

    try:
        inp1 = start.get()
        inp2 = end.get()

        
        datum1 = parser.parse(inp1)
        datum2 = parser.parse(inp2)

        difference = datum2-datum1

        startday = datum1.strftime("%A")
        endday = datum2.strftime("%A")

        assessment.set(f"TIME DIFFERENCE: ({difference})\n"
                    f"DAY START: ({startday})\n"
                    f"DAY END: ({endday})\n")
    except:

        assessment.set("INVALID ACTION!")
        label.configure(text_color="red")

def now():
    noww=datetime.now()
    start.delete(0,'end')
    start.insert(0,noww)

def now2():
    noww=datetime.now()
    end.delete(0,'end')
    end.insert(0,noww)

def deltatime():
    label.configure(text_color="#FEE715")

    try:
        inp1 = start.get()
        datum1 = parser.parse(inp1)

        days = int(delta.get())


        dtime = datum1 + timedelta(days=(days))

        startday = datum1.strftime("%A")
        deltaday = dtime.strftime("%A")

        if days<0 and days!=-1:
            assessment.set(f"DAY START:{startday}\n"
                        f"{abs(days)} DAYS EARLIER: {dtime}, ({deltaday})")

        elif days==1:
            assessment.set(f"DAY START:{startday}\n"
                        f"{days} DAY LATER: {dtime}, ({deltaday})")

        elif days==-1:
            assessment.set(f"DAY START:{startday}\n"
                        f"{abs(days)} DAY EARLIER: {dtime}, ({deltaday})")
            
        else:

            assessment.set(f"DAY START:{startday}\n"
                        f"{days} DAYS LATER: {dtime}, ({deltaday})")

    except:
        label.configure(text_color="red")
        
        assessment.set("INVALID ACTION!")



win=ctk.CTk()
win.geometry("573x483")
win.resizable(False,False)
win.title("CRONUS")
win.configure(fg_color="#101820")



ctk.CTkLabel(win, text= "START DATE:",text_color="#FEE715",corner_radius=10).grid(pady=50,padx=10, column=1,row=2)
start = ctk.CTkEntry(win.master, width=295,text_color="#FEE715")
start.grid(pady=50,padx=10, column=2,row=2)

ctk.CTkLabel(win, text= "END DATE:",text_color="#FEE715",corner_radius=10).grid(pady=10,padx=10, column=1,row=3)
end = ctk.CTkEntry(win.master, width=295,text_color="#FEE715")
end.grid(pady=10,padx=10, column=2,row=3)

ctk.CTkLabel(win,text="DELTA DAYS:",text_color="#FEE715",corner_radius=10).place(x=150, y = 96)
delta = ctk.CTkEntry(win.master,width = 40,height =23,text_color="#FEE715")
delta.place(x=245, y = 96)

nowbutton = ctk.CTkButton(win,text="CURRENT DATE", command=now,fg_color="#FEE715",width=105,hover_color="#CDFA04",text_color="black",corner_radius=10)
nowbutton.grid(pady=10,padx=10, column=3,row=2)

deltabutton = ctk.CTkButton(win,text="CALCULATE DELTA",command=deltatime,fg_color="#FEE715",width=100,height = 23,hover_color="#CDFA04",text_color="black",corner_radius=10)
deltabutton.place(y=96,x=300)

nowbutton2 = ctk.CTkButton(win,text="CURRENT DATE", command=now2,fg_color="#FEE715",width=105,hover_color="#CDFA04",text_color="black",corner_radius=10)
nowbutton2.grid(pady=10,padx=10, column=3,row=3)

calculate = ctk.CTkButton(win, text="CALCULATE", command=datum_calculator,fg_color="#FEE715",hover_color="#CDFA04",text_color="black",corner_radius=10)
calculate.grid(pady=20,padx=10, column=2,row=4)

ctk.CTkLabel(win, text="ASSESSMENT:",text_color="#FEE715",corner_radius=10).grid(pady=20,padx=10, column=1,row=5)

assessment = ctk.StringVar()
label = ctk.CTkLabel(win.master, textvariable=assessment,text_color="#FEE715",corner_radius=10,fg_color="#343638",width = 515,height = 150)
label.place(x=20,y=310)






win.mainloop()