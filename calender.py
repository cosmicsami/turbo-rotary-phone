import tkinter
bg=tkinter.Tk()

bg.geometry('1000x1000')
bg.title("calender")
note=tkinter.Label(bg,text='calender',bg='red',font=('Comic Sans MS',100,'bold'))
note.pack()

yearntr=tkinter.Label(bg,text='enter year below',bg='red',font=('Comic Sans MS',20,'bold'))
yearntr.pack()

year=tkinter.Entry(bg)
year.pack()

exit=tkinter.Button(bg,text="exit",bg='red',font=('Comic Sans MS',20,'bold'))
exit.pack()

calander=tkinter.Button(bg,text="calander",bg='red',font=('Comic Sans MS',20,'bold'))
calander.pack()
bg.mainloop()
