from tkinter import *

# Create the main window
window = Tk()
window.title("Here's the product")
window.geometry("400x300")


# Function to calculate and display the product
def calculate_product():
    num1 = float(num1_entry.get())
    num2 = float(num2_entry.get())
    product = num1 * num2

    # Clear previous output and insert the new result
    result_box.delete("1.0", END)
    result_box.insert(END, f"The product is: {product}")


# Heading Label
title_label = Label(
    window, text="Multiply Two Numbers", fg="white", bg="#072F5F", height=2
)
title_label.pack(fill=X)

# First Number Input
num1_label = Label(window, text="Enter First Number:")
num1_label.pack(pady=(15, 5))
num1_entry = Entry(window)
num1_entry.pack()

# Second Number Input
num2_label = Label(window, text="Enter Second Number:")
num2_label.pack(pady=(10, 5))
num2_entry = Entry(window)
num2_entry.pack()

# Calculate Button
calc_button = Button(
    window,
    text="Calculate Product",
    command=calculate_product,
    bg="#1261A0",
    fg="white",
)
calc_button.pack(pady=15)

# Output Box
result_box = Text(window, height=2, width=30)
result_box.pack()

# Run the application
window.mainloop()