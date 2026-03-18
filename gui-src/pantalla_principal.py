import tkinter as tk
from tkinter import ttk

def actualizar_widgets(widgets_eliminar, widgets_crear):
    for eliminar, crear in widgets_eliminar, widgets_crear:
        eliminar[0].destroy()
        crear[0].place(relx=widget[1], rely=widget[2], anchor='center')

window = tk.Tk()
window.title("Pantalla de bienvenida")
window.geometry("700x400")

bienvenida = ttk.Label(
    window, 
    text = "Bienvenido a PomoDev, clickea el tomate para empezar :D",
    foreground="red", 
    font = ("Ubuntu", 16)
)

tomato = tk.PhotoImage(file = "Resources/Images/tomate.png")

boton_de_inicio = ttk.Button(window, image=tomato)

boton_de_inicio.bind(
    '<ButtonRelease>',
    lambda events: actualizar_widgets(widgets_bienvenida, none)
)

widgets_bienvenida = [[bienvenida, 0.5, 0.2], [boton_de_inicio, 0.5, 0.5]]

colocar_widgets(widgets_bienvenida)


window.mainloop()
