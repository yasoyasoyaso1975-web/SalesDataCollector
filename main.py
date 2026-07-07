import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import threading

import collector


window = tk.Tk()

window.title("Sales Data Collector")

window.geometry("650x500")

window.resizable(False, False)


districts = {

    "الدمام":[
        "حي الخليج",
        "حي الشاطئ",
        "حي الفيصلية",
        "حي المزروعية",
        "حي أحد",
        "حي بدر",
        "حي القادسية",
        "حي عبدالله فؤاد",
        "حي العنود",
        "حي الدواسر"
    ],

    "الخبر":[],

    "الظهران":[],

    "القطيف":[],

    "الأحساء":[]
}


title=tk.Label(
    window,
    text="Sales Data Collector",
    font=("Arial",22,"bold")
)

title.pack(pady=20)


tk.Label(window,text="المدينة").pack()

city=ttk.Combobox(
    window,
    values=list(districts.keys()),
    state="readonly",
    width=40
)

city.pack()


tk.Label(window,text="الحي").pack()

district=ttk.Combobox(
    window,
    state="readonly",
    width=40
)

district.pack()


def update(event):

    district["values"]=districts.get(city.get(),[])

    if district["values"]:

        district.current(0)


city.bind("<<ComboboxSelected>>",update)



tk.Label(window,text="نوع النشاط").pack()

activity=ttk.Combobox(

    values=[
        "محطات الوقود",
        "سوبر ماركت",
        "بقالات",
        "تموينات"
    ],

    state="readonly",

    width=40

)

activity.pack()



status=tk.Label(

    text="جاهز",

    fg="blue",

    font=("Arial",11)

)

status.pack(pady=15)



progress=ttk.Progressbar(

    orient="horizontal",

    length=500,

    mode="determinate"

)

progress.pack()



def set_status(text,value):

    status.config(text=text)

    progress["value"]=value

    window.update_idletasks()



def worker():

    collector.collect(

        city.get(),

        district.get(),

        activity.get(),

        set_status

    )

    messagebox.showinfo(

        "تم",

        "انتهت عملية الجمع"

    )



def start():

    if city.get()=="":
        messagebox.showwarning("","اختر المدينة")
        return

    if district.get()=="":
        messagebox.showwarning("","اختر الحي")
        return

    if activity.get()=="":
        messagebox.showwarning("","اختر النشاط")
        return

    threading.Thread(target=worker).start()



start_btn=tk.Button(

    text="ابدأ جمع البيانات",

    bg="green",

    fg="white",

    width=25,

    height=2,

    command=start

)

start_btn.pack(pady=20)



exit_btn=tk.Button(

    text="خروج",

    bg="red",

    fg="white",

    width=25,

    height=2,

    command=window.destroy

)

exit_btn.pack()



window.mainloop()