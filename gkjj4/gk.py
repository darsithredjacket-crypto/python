import tkinter as tk

def convert_to_cm():
    try:
        inches = float(entry_inches.get())
        cm = inches * 2.54
        label_result.config(text=f"{cm:.2f} cm")
    except ValueError:
        label_result.config(text="Please enter a valid number")

window = tk.Tk()
window.title("Length Converter App")
window.geometry("350x220")

label_title = tk.Label(window, text="Inches to Centimeters Converter", font=("Arial", 14, "bold"))
label_title.pack(pady=10)

label_prompt = tk.Label(window, text="Enter length in inches:", font=("Arial", 11))
label_prompt.pack()

entry_inches = tk.Entry(window, font=("Arial", 12), width=15, justify="center")
entry_inches.pack(pady=5)

btn_convert = tk.Button(window, text="Convert", font=("Arial", 11, "bold"), bg="#0078FF", fg="white", command=convert_to_cm)
btn_convert.pack(pady=10)

label_result = tk.Label(window, text="", font=("Arial", 12, "bold"), fg="green")
label_result.pack(pady=5)

window.mainloop()