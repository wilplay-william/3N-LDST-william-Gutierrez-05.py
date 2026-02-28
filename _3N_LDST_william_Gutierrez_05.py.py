import tkinter as tk
from tkinter import messagebox
import re

# ================= VALIDACIONES =================

def EnteroValido(valor):
    try:
        int(valor)
        return True
    except ValueError:
        messagebox.showerror("Error Edad", "Valor de edad equivocado")
        return False

def DecimalValido(valor):
    try:
        float(valor)
        return True
    except ValueError:
        return False

def TelefonoValido(valor):
    return valor.isdigit() and len(valor) == 10

def TextoValido(valor):
    return bool(re.match(r"^[a-zA-Z\s]+$", valor))

# ================= FUNCIONES =================

def borrar():
    tbNombre.delete(0, tk.END)
    tbApellidos.delete(0, tk.END)
    tbEdad.delete(0, tk.END)
    tbTelefono.delete(0, tk.END)
    tbEstatura.delete(0, tk.END)
    rbSeleccionGenero.set(0)

def guardar():
    nombres = tbNombre.get()
    apellidos = tbApellidos.get()
    edad = tbEdad.get()
    tel = tbTelefono.get()
    estatura = tbEstatura.get()
    genero = ""

    if rbSeleccionGenero.get() == 1:
        genero = "Masculino"
    elif rbSeleccionGenero.get() == 2:
        genero = "Femenino"
    elif rbSeleccionGenero.get() == 3:
        genero = "No Definido"

    if (EnteroValido(edad) and
        DecimalValido(estatura) and
        TelefonoValido(tel) and
        TextoValido(nombres) and
        TextoValido(apellidos)):

        datos = (
            "Nombre : " + nombres + "\n"
            + "Apellidos : " + apellidos + "\n"
            + "Edad : " + edad + "\n"
            + "Telefono : " + tel + "\n"
            + "Estatura : " + estatura + "\n"
            + "Genero : " + genero
        )

        with open("Datos3N_13Feb26.txt", "a") as archivo:
            archivo.write(datos + "\n\n")

        messagebox.showinfo("Información",
                            "Datos guardados correctamente ✅\n\n" + datos)
    else:
        messagebox.showerror("Error",
                             "Algunos campos tienen formato incorrecto")

# ================= VENTANA =================

ventana = tk.Tk()
ventana.title("📋 Formulario de Registro")
ventana.geometry("420x600")
ventana.configure(bg="#f8c8dc")

# Centrar ventana
ventana.eval('tk::PlaceWindow . center')

rbSeleccionGenero = tk.IntVar()

# ================= TITULO =================

titulo = tk.Label(ventana,
                  text="Formulario de Registro",
                  font=("Segoe UI", 18, "bold"),
                  bg="#f8c8dc",
                  fg="#4a004a")
titulo.pack(pady=15)

# ================= MARCO PRINCIPAL =================

frame = tk.Frame(ventana, bg="white", bd=2, relief="groove")
frame.pack(padx=20, pady=10, fill="both", expand=True)

# ================= CAMPOS =================

def crear_label(texto):
    return tk.Label(frame, text=texto,
                    font=("Segoe UI", 12, "bold"),
                    bg="white")

crear_label("Nombre").pack(pady=5)
tbNombre = tk.Entry(frame, width=30, font=("Segoe UI", 11), justify="center")
tbNombre.pack(pady=5)

crear_label("Apellidos").pack(pady=5)
tbApellidos = tk.Entry(frame, width=30, font=("Segoe UI", 11), justify="center")
tbApellidos.pack(pady=5)

crear_label("Edad").pack(pady=5)
tbEdad = tk.Entry(frame, width=15, font=("Segoe UI", 11), justify="center")
tbEdad.pack(pady=5)

crear_label("Estatura").pack(pady=5)
tbEstatura = tk.Entry(frame, width=15, font=("Segoe UI", 11), justify="center")
tbEstatura.pack(pady=5)

crear_label("Teléfono").pack(pady=5)
tbTelefono = tk.Entry(frame, width=20, font=("Segoe UI", 11), justify="center")
tbTelefono.pack(pady=5)

# ================= GENERO =================

genero_frame = tk.LabelFrame(frame,
                             text="Seleccione Género",
                             font=("Segoe UI", 11, "bold"),
                             bg="white",
                             padx=10, pady=10)
genero_frame.pack(pady=15)

tk.Radiobutton(genero_frame, text="Masculino",
               variable=rbSeleccionGenero,
               value=1, bg="white").grid(row=0, column=0, padx=10)

tk.Radiobutton(genero_frame, text="Femenino",
               variable=rbSeleccionGenero,
               value=2, bg="white").grid(row=0, column=1, padx=10)

tk.Radiobutton(genero_frame, text="No Definido",
               variable=rbSeleccionGenero,
               value=3, bg="white").grid(row=0, column=2, padx=10)

# ================= BOTONES =================

botones = tk.Frame(frame, bg="white")
botones.pack(pady=20)

btnGuardar = tk.Button(botones,
                       text="Guardar",
                       bg="#4CAF50",
                       fg="white",
                       width=12,
                       font=("Segoe UI", 10, "bold"),
                       command=guardar)
btnGuardar.grid(row=0, column=0, padx=15)

btnBorrar = tk.Button(botones,
                      text="Borrar",
                      bg="#e53935",
                      fg="white",
                      width=12,
                      font=("Segoe UI", 10, "bold"),
                      command=borrar)
btnBorrar.grid(row=0, column=1, padx=15)

ventana.mainloop()
