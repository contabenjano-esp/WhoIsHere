import tkinter as tk

ventana = tk.Tk()
ventana.title("Who is Here?")
ventana.geometry("800x500")

titulo = tk.Label(
    ventana,
    text="WHO IS HERE?",
    font=("Arial", 30)
)
titulo.pack(pady=50)

tk.Label(
    ventana,
    text="Proyecto independiente",
    font=("Arial", 16)
).pack()

ventana.mainloop()

