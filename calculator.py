import tkinter

button_values = [
    ["AC", "+/-", "%", "÷"],
    ["7", "8", "9", "×"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "√", "="]
]

right_symbols = ["÷", "×", "-", "+", "="]
top_symbols = ["AC", "+/-", "%"]

row_count = len(button_values)
column_count = len(button_values[0])


color_light_grey = "#D4D4D2"
color_black = "#1C1C1C"
color_dark_grey = "#050505"
color_orange = "#FF9500"
color_white = "white"

#window setup
window = tkinter.Tk()#create a window
window.title('Calculator')
window.resizable(False,False)

frame = tkinter.Frame(window)
label = tkinter.Label(frame, text="0", font=("arial", 45), background=color_black,
                      foreground=color_white, anchor="e", width=column_count)

label.grid(row=0, column=0, columnspan=column_count, sticky="we")

for row in range(row_count):
    for column in range(column_count):
        value = button_values[row][column]
        button = tkinter.Button(frame, text=value, font=("arial", 30),
                                width=column_count-1, height=1,
                                command=lambda value=value: button_clicked(value))
        if value in top_symbols:
            button.config(foreground=color_black, background=color_light_grey)
        elif value in right_symbols:
                button.config(foreground=color_white, background=color_orange)
        else:
             button.config(foreground=color_white, background=color_dark_grey)

        button.grid(row=row+1, column=column)


frame.pack()

a = "0"
operator = None
b = None

def clear_all():
    global a, b, operator
    a = "0"
    operator = None
    b = None

def remove_zero_decimal(num):
    if num % 1 == 0:
        num = int(num)
    return str(num)


def button_clicked(value):
    global right_symbols, top_symbols, label, a, b, operator

    if value in right_symbols:
        if value == "=":
            if a is not None and operator is not None:
                b = label["text"]
                num_a = float(a)
                num_b = float(b)

                if operator == "+":
                    label["text"] = remove_zero_decimal(num_a+num_b)
                elif operator == "-":
                    label["text"] = remove_zero_decimal(num_a-num_b)
                elif operator == "×":
                    label["text"] = remove_zero_decimal(num_a*num_b)
                elif operator == "÷":
                    label["text"] = remove_zero_decimal(num_a/num_b)
                clear_all()
        
        elif value in "+-×÷":
            if operator is None:
                a = label["text"]
                label["text"] = "0"
                b = "0"
            operator = value
           
    
    
    elif value in top_symbols:
        if value =="AC": 
            clear_all()
            label["text"] = "0"
        elif value == "+/-":
            result = float(label["text"])*-1
            label["text"] = remove_zero_decimal(result)
        elif value == "%":
            result = float(label["text"])/100
            label["text"] = remove_zero_decimal(result)
    else:
        if value == ".":
            if value not in label["text"]:
                label["text"] += value
        elif value in "0123456789":
            if label["text"] == "0":
                label["text"] = value
            else:
                label["text"] += value


#centrethe window 
window.update()
window_width = window.winfo_width()
window_height = window.winfo_height()
scree_width = window.winfo_screenheight()
screen_height = window.winfo_screenheight()

window_x = int((scree_width/2)-(window_width/2))
window_y = int((screen_height/2)-(window_height/2))

window.geometry(f"{window_width}x{window_height}+{window_x}+{window_y}")
  
window.mainloop()