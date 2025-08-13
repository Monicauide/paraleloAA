import tkinter as tk
from tkinter import messagebox
import random
import string

def generar_contraseña():
    try:
        longitud = int(entry_longitud.get())
    except ValueError:
        messagebox.showerror("Error", "Ingresa un número válido para la longitud.")
        return

    usar_mayusculas = var_mayusculas.get()
    usar_numeros = var_numeros.get()
    usar_simbolos = var_simbolos.get()

    caracteres = list(string.ascii_lowercase)

    if usar_mayusculas:
        caracteres.extend(string.ascii_uppercase)
    if usar_numeros:
        caracteres.extend(string.digits)
    if usar_simbolos:
        caracteres.extend(string.punctuation)

    if not caracteres:
        messagebox.showerror("Error", "Selecciona al menos una opción de caracteres.")
        return

    contraseña = ''.join(random.choice(caracteres) for _ in range(longitud))
    entry_resultado.delete(0, tk.END)
    entry_resultado.insert(0, contraseña)

    # Guardar en archivo
    with open("contraseña_generada.txt", "w") as f:
        f.write(contraseña)

# Crear la ventana
ventana = tk.Tk()
ventana.title("Generador de Contraseñas")
ventana.geometry("400x300")

# Widgets
label_longitud = tk.Label(ventana, text="Longitud de la contraseña:")
label_longitud.pack(pady=5)
entry_longitud = tk.Entry(ventana)
entry_longitud.pack()

var_mayusculas = tk.BooleanVar(value=True)
var_numeros = tk.BooleanVar(value=True)
var_simbolos = tk.BooleanVar(value=True)

check_mayusculas = tk.Checkbutton(ventana, text="Incluir mayúsculas", variable=var_mayusculas)
check_mayusculas.pack()
check_numeros = tk.Checkbutton(ventana, text="Incluir números", variable=var_numeros)
check_numeros.pack()
check_simbolos = tk.Checkbutton(ventana, text="Incluir símbolos", variable=var_simbolos)
check_simbolos.pack()

boton_generar = tk.Button(ventana, text="Generar Contraseña", command=generar_contraseña)
boton_generar.pack(pady=10)

entry_resultado = tk.Entry(ventana, font=("Arial", 12), justify="center")
entry_resultado.pack(pady=10)

# Iniciar la aplicación
ventana.mainloop()