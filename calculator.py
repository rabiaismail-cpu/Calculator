
import tkinter as tk
import math

# Main Window
root = tk.Tk()
root.title("Calculator")
root.geometry("390x700")
root.minsize(360, 640)
root.configure(bg="#F3F3F3")

# Calculator Variables
display_value = tk.StringVar(value="0")
history_value = tk.StringVar(value="")

first_number = None
current_operator = None
waiting_for_number = True
memory = 0

# Calculation History List
history_records = []


# Number Formatting
def format_number(number):
    return f"{number:.10g}"


# Display Update
def update_display(value):
    display_value.set(value)


# Number Button Function
def button_click(number):

    global waiting_for_number

    current = display_value.get()

    if current == "Error":
        current = "0"

    if waiting_for_number:
        current = str(number)
        waiting_for_number = False

    elif current == "0":
        current = str(number)

    else:
        current += str(number)

    update_display(current)


# Decimal Function
def decimal_click():

    global waiting_for_number

    current = display_value.get()

    if waiting_for_number or current == "Error":
        update_display("0.")
        waiting_for_number = False

    elif "." not in current:
        update_display(current + ".")


# Clear All Function
def clear_all():

    global first_number, current_operator
    global waiting_for_number

    first_number = None
    current_operator = None
    waiting_for_number = True

    update_display("0")
    history_value.set("")


# Clear Entry Function
def clear_entry():

    global waiting_for_number

    update_display("0")
    waiting_for_number = True


# Backspace Function
def backspace():

    global waiting_for_number

    current = display_value.get()

    if current == "Error":
        update_display("0")
        waiting_for_number = True
        return

    if waiting_for_number:
        return

    current = current[:-1]

    if current == "" or current == "-":
        current = "0"

    update_display(current)


# Sign Change Function
def change_sign():

    current = display_value.get()

    if current == "Error" or current == "0":
        return

    if current.startswith("-"):
        current = current[1:]
    else:
        current = "-" + current

    update_display(current)


# Percentage Function
def percentage():

    try:
        current = float(display_value.get())
        result = current / 100

        update_display(format_number(result))

    except ValueError:
        return


# Operator Function
def select_operator(operator):

    global first_number, current_operator
    global waiting_for_number

    if display_value.get() == "Error":
        return

    if current_operator is not None and not waiting_for_number:
        calculate()

    first_number = float(display_value.get())
    current_operator = operator

    history_value.set(
        format_number(first_number) + " " + operator
    )

    waiting_for_number = True


# Calculation Function
def calculate():

    global first_number, current_operator
    global waiting_for_number

    if first_number is None or current_operator is None:
        return

    if waiting_for_number:
        return

    try:

        second_number = float(display_value.get())

        if current_operator == "+":
            result = first_number + second_number

        elif current_operator == "-":
            result = first_number - second_number

        elif current_operator == "*":
            result = first_number * second_number

        elif current_operator == "/":

            if second_number == 0:
                raise ZeroDivisionError

            result = first_number / second_number

        history_value.set(
            f"{format_number(first_number)} "
            f"{current_operator} "
            f"{format_number(second_number)} ="
        )
        history_records.append(
            f"{format_number(first_number)} "
            f"{current_operator} "
            f"{format_number(second_number)} = "
            f"{format_number(result)}"
        )

        update_display(format_number(result))

        first_number = None
        current_operator = None
        waiting_for_number = True

    except (ValueError, ZeroDivisionError):

        update_display("Error")

        first_number = None
        current_operator = None
        waiting_for_number = True


# Square Function
def square():

    try:
        current = float(display_value.get())
        result = current ** 2

        update_display(format_number(result))
        history_value.set(f"sqr({format_number(current)})")

    except ValueError:
        return


# Square Root Function
def square_root():

    try:
        current = float(display_value.get())

        if current < 0:
            raise ValueError

        result = math.sqrt(current)

        update_display(format_number(result))
        history_value.set(f"√({format_number(current)})")

    except ValueError:
        update_display("Error")


# Reciprocal Function
def reciprocal():

    try:
        current = float(display_value.get())

        if current == 0:
            raise ZeroDivisionError

        result = 1 / current

        update_display(format_number(result))
        history_value.set(f"1/({format_number(current)})")

    except ZeroDivisionError:
        update_display("Error")

# Show History Function
def show_history():

    history_window = tk.Toplevel(root)

    history_window.title("Calculation History")
    history_window.geometry("350x450")
    history_window.configure(bg="#F3F3F3")

    # History Heading
    heading = tk.Label(
        history_window,
        text="Calculation History",
        font=("Arial", 18, "bold"),
        bg="#F3F3F3",
        fg="#222222"
    )

    heading.pack(pady=15)

    # History List
    history_list = tk.Listbox(
        history_window,
        font=("Arial", 14),
        bg="#FFFFFF",
        fg="#222222",
        bd=0,
        height=12
    )

    history_list.pack(
        fill="both",
        expand=True,
        padx=15,
        pady=10
    )

    # Show Previous Calculations
    if history_records:

        for record in reversed(history_records):
            history_list.insert(tk.END, record)

    else:
        history_list.insert(tk.END, "No History Available")


    # Clear History Function
    def clear_history():

        history_records.clear()

        history_list.delete(0, tk.END)
        history_list.insert(tk.END, "No History Available")


    # Clear History Button
    clear_button = tk.Button(
        history_window,
        text="Clear History",
        font=("Arial", 13, "bold"),
        bg="#C00000",
        fg="#FFFFFF",
        activebackground="#A00000",
        activeforeground="#FFFFFF",
        bd=0,
        cursor="hand2",
        command=clear_history
    )

    clear_button.pack(
        fill="x",
        padx=15,
        pady=15
    )

# Memory Functions
def memory_clear():
    global memory
    memory = 0


def memory_recall():
    global waiting_for_number

    update_display(format_number(memory))
    waiting_for_number = True


def memory_add():
    global memory

    try:
        memory += float(display_value.get())
    except ValueError:
        return


def memory_subtract():
    global memory

    try:
        memory -= float(display_value.get())
    except ValueError:
        return


def memory_store():
    global memory

    try:
        memory = float(display_value.get())
    except ValueError:
        return


# Header
header_frame = tk.Frame(root, bg="#F3F3F3")
header_frame.pack(fill="x", padx=15, pady=10)

heading = tk.Label(
    header_frame,
    text="☰   Standard",
    font=("Arial", 18, "bold"),
    bg="#F3F3F3",
    fg="#222222"
)

heading.pack(side="left")

# History Button
history_button = tk.Button(
    header_frame,
    text="History",
    font=("Arial", 11),
    bg="#E2E8F0",
    fg="#222222",
    bd=0,
    cursor="hand2",
    command=show_history
)

history_button.pack(side="right")


# Display Area
display_frame = tk.Frame(root, bg="#F3F3F3")
display_frame.pack(fill="x", padx=15, pady=15)

history_label = tk.Label(
    display_frame,
    textvariable=history_value,
    font=("Arial", 12),
    bg="#F3F3F3",
    fg="#777777",
    anchor="e"
)

history_label.pack(fill="x")

display = tk.Label(
    display_frame,
    textvariable=display_value,
    font=("Arial", 36, "bold"),
    bg="#F3F3F3",
    fg="#000000",
    anchor="e"
)

display.pack(fill="x", pady=15)


# Memory Buttons
memory_frame = tk.Frame(root, bg="#F3F3F3")
memory_frame.pack(fill="x", padx=5, pady=5)

memory_buttons = [
    ("MC", memory_clear),
    ("MR", memory_recall),
    ("M+", memory_add),
    ("M-", memory_subtract),
    ("MS", memory_store)
]

for index, (text, command) in enumerate(memory_buttons):

    button = tk.Button(
        memory_frame,
        text=text,
        font=("Arial", 10),
        bg="#F3F3F3",
        fg="#333333",
        activebackground="#DCE6F1",
        bd=0,
        command=command
    )

    button.grid(row=0, column=index, sticky="nsew", padx=2)

    memory_frame.grid_columnconfigure(index, weight=1)


# Calculator Buttons Frame
buttons_frame = tk.Frame(root, bg="#F3F3F3")
buttons_frame.pack(fill="both", expand=True, padx=3, pady=5)


# Button Design Function
def create_button(text, row, column, command,
                  color="#FFFFFF", text_color="#222222",
                  columnspan=1):

    button = tk.Button(
        buttons_frame,
        text=text,
        font=("Arial", 16),
        bg=color,
        fg=text_color,
        activebackground="#DCE6F1",
        activeforeground="#222222",
        bd=1,
        relief="flat",
        cursor="hand2",
        command=command
    )

    button.grid(
        row=row,
        column=column,
        columnspan=columnspan,
        sticky="nsew",
        padx=2,
        pady=2
    )


# Calculator Button Layout
button_layout = [
    [
        ("%", percentage),
        ("CE", clear_entry),
        ("C", clear_all),
        ("⌫", backspace)
    ],
    [
        ("1/x", reciprocal),
        ("x²", square),
        ("√x", square_root),
        ("÷", lambda: select_operator("/"))
    ],
    [
        ("7", lambda: button_click("7")),
        ("8", lambda: button_click("8")),
        ("9", lambda: button_click("9")),
        ("×", lambda: select_operator("*"))
    ],
    [
        ("4", lambda: button_click("4")),
        ("5", lambda: button_click("5")),
        ("6", lambda: button_click("6")),
        ("−", lambda: select_operator("-"))
    ],
    [
        ("1", lambda: button_click("1")),
        ("2", lambda: button_click("2")),
        ("3", lambda: button_click("3")),
        ("+", lambda: select_operator("+"))
    ]
]


# Create Button Rows
for row_index, row_buttons in enumerate(button_layout):

    for column_index, (text, command) in enumerate(row_buttons):

        create_button(
            text,
            row_index,
            column_index,
            command
        )


# Last Row
create_button(
    "+/-", 5, 0, change_sign
)

create_button(
    "0", 5, 1, lambda: button_click("0"),
    columnspan=1
)

create_button(
    ".", 5, 2, decimal_click
)

create_button(
    "=", 5, 3, calculate,
    color="#C00000",
    text_color="#FFFFFF"
)


# Grid Settings
for column in range(4):
    buttons_frame.grid_columnconfigure(column, weight=1)

for row in range(6):
    buttons_frame.grid_rowconfigure(row, weight=1)


# Start Calculator
root.mainloop()
