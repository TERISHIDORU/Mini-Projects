from tkinter import *
window = Tk()


count = 0
def on_click():
    global count
    count += 1
    label.config(text=count)

def restart():
    global count
    count = 0
    label.config(text=count)

image = PhotoImage(file="Clove-Valorant_imresizer.png")


btn = Button(window, text="Click Me!!",command=on_click ,font=("Ink Free",20, "bold"),
             fg="green", bg="orange", activebackground= "red", image=image,compound="top")
label = Label(window,text=count,font=("Arial",20))
label.pack()
btn.pack()

restartBtn = Button(text="Restart",command=restart)
restartBtn.pack()


window.mainloop()