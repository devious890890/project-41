from tkinter import *

root = Tk()
root.geometry("250x250")
root.title("Pin Keypad")

details_frame = Frame(master= root, height = 150, width = 360, bg = "lightblue")
name_label = Label(master=details_frame, text="Account Name", height = 10, width = 100, bg = "lightblue")
pin_label = Label(master =details_frame, text="Create Pin", height = 20, width = 100, bg = "lightblue")

name_entry = Entry(details_frame)
pin_entry = Entry(details_frame, show='*')

def confirm_pin():
    account_name = name_entry.get()
    pin = pin_entry.get()

    message_box.delete(1.0, END)
    
    if account_name == name_entry.get() and pin == pin_entry.get():
        message_box.insert(1.0, "Hello" + account_name + "\n Your atm pin has been created ")
    else:
        message_box.insert(1.0,"please enter the right details and try again!")

keypad = Frame(master = root, relief = SUNKEN, borderwidth = 2)
numbers = [[9,8,7], [6,5,4], [ 3,2,1], ["clear",0, "enter"]]

for i in range (3):
    root.rowconfigure(i, weight  = 1, misize = 40)

    for j in range (4):
        root.columnconfigure(j, weight = 1, minsize = 50)

        cell = Frame(master = keypad, relief = RAISED, borderwidth= 1)
        cell.grid = Grid(column = j, row = i, sticky  = "nsew")
        numbers_label = Label(master = cell, text = numbers[i][j])
        numbers_label.pack(padx = 8, pady = 8 )

message_box = Text(master = root, height = 5, width = 30, bg = "black", fg = "red")
confirm_button = Button(master = root, text ="Confirm pin", command = confirm_pin, bg = "BEBEBE", fg = "black")

details_frame.placee(x = "20", y = "10")

name_label.place(x="15", y = "25")
name_entry.place(x="155", y = "25")

pin_label.place(x="15", y = "85")
pin_entry.place(x="155", y = "85")

keypad.place(x="85", y = "180")

confirm_button.place(x="145", y = "370")
message_box.place(x="25", y = "410")

root.mainloop()