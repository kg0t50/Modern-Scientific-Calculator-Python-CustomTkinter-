import customtkinter as ctk
import math

# Modern UI
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# Window setup
app = ctk.CTk()
app.title("Scientific Calculator")
app.geometry("360x580")
app.resizable(False, False)

# Display
display = ctk.CTkEntry(app, width=320, height=80,
                       font=("Arial", 28), justify="right")
display.pack(pady=20)

# Insert function
def click(value):
    display.insert("end", value)

# Clear display
def clear():
    display.delete(0, "end")

# Evaluate expression safely
def evaluate():
    try:
        expression = display.get()
        expression = expression.replace("√", "math.sqrt")
        expression = expression.replace("^", "**")
        expression = expression.replace("π", "math.pi")
        expression = expression.replace("e", "math.e")

        result = eval(expression)
        display.delete(0, "end")
        display.insert("end", result)
    except:
        display.delete(0, "end")
        display.insert("end", "Error")

# Scientific functions
def sci_func(func):
    try:
        val = display.get()
        result = None

        if func == "sin":
            result = math.sin(math.radians(float(val)))
        elif func == "cos":
            result = math.cos(math.radians(float(val)))
        elif func == "tan":
            result = math.tan(math.radians(float(val)))
        elif func == "log":
            result = math.log10(float(val))
        elif func == "ln":
            result = math.log(float(val))
        elif func == "sqrt":
            result = math.sqrt(float(val))
        elif func == "x²":
            result = float(val) ** 2

        display.delete(0, "end")
        display.insert("end", result)

    except:
        display.delete(0, "end")
        display.insert("end", "Error")

# Button layout
scientific_buttons = [
    ("sin", lambda: sci_func("sin")),
    ("cos", lambda: sci_func("cos")),
    ("tan", lambda: sci_func("tan")),
    ("log", lambda: sci_func("log")),
    ("ln",  lambda: sci_func("ln")),
    ("√",   lambda: sci_func("sqrt")),
    ("x²",  lambda: sci_func("x²")),
    ("π",   lambda: click("π")),
    ("e",   lambda: click("e")),
    ("(",   lambda: click("(")),
    (")",   lambda: click(")")),
]

normal_buttons = [
    ("7", "8", "9", "/"),
    ("4", "5", "6", "*"),
    ("1", "2", "3", "-"),
    ("0", ".", "=", "+"),
]

# Scientific frame
sci_frame = ctk.CTkFrame(app)
sci_frame.pack(pady=5)

for index, (text, command) in enumerate(scientific_buttons):
    ctk.CTkButton(sci_frame, text=text, width=70, height=40,
                  font=("Arial", 18), command=command).grid(
        row=index // 4, column=index % 4, padx=5, pady=5
    )

# Normal calculator buttons
normal_frame = ctk.CTkFrame(app)
normal_frame.pack(pady=10)

for r, row in enumerate(normal_buttons):
    for c, btn in enumerate(row):
        if btn == "=":
            cmd = evaluate
        else:
            cmd = lambda x=btn: click(x)

        ctk.CTkButton(normal_frame, text=btn, width=70, height=50,
                      font=("Arial", 20),
                      command=cmd).grid(row=r, column=c, padx=5, pady=5)

# Clear button
ctk.CTkButton(app, text="CLEAR", width=300, height=50,
              font=("Arial", 20), fg_color="red", command=clear).pack(pady=10)

app.mainloop()
