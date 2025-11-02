from tkinter import *

root = Tk()
root.geometry("400x400")
root.title("Length Converter App")

pallet = ["blank", "#ECCC13","#F5A81A","#5A770C","#500D0D"]

lbl = Label(text="Enter in your value in inches:", fg=pallet[3], bg=pallet[1])
ent = Entry()

def convertanddisplay():
    inch = ent.get()
    inch = int(inch)

    cm = inch*2.54

    inch = str(inch)
    cm = str(cm)
    
    output = "\n"+inch+" inches = "+cm+" centimeters"
    textbox.insert(END, output)

textbox = Text(fg=pallet[4],bg=pallet[2])

button = Button(text="Convert to centimeters", command=convertanddisplay, bg=pallet[3], fg=pallet[2])

lbl.pack()
ent.pack()
button.pack()
textbox.pack()

root.mainloop()