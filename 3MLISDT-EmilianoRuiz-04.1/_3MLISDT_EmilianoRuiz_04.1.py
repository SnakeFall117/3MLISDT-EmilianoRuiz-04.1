import tkinter as tk
from tkinter import messagebox

# Constantes de estilo
COLOR_FONDO = "#2C3E50"
COLOR_FRAME = "#34495E"
COLOR_LABEL = "#ECF0F1"
COLOR_ENTRY = "#ECF0F1"
COLOR_BTN_GUARDAR = "#27AE60"
COLOR_BTN_BORRAR = "#E74C3C"
COLOR_BTN_HOVER_GUARDAR = "#229954"
COLOR_BTN_HOVER_BORRAR = "#C0392B"
FUENTE_LABEL = ("Segoe UI", 12, "bold")
FUENTE_ENTRY = ("Segoe UI", 11)
FUENTE_BOTON = ("Segoe UI", 11, "bold")

def borrar():
    tbNombre.delete(0, tk.END)
    tbApellidos.delete(0, tk.END)
    tbEdad.delete(0, tk.END)
    tbTelefono.delete(0, tk.END)
    tbEstatura.delete(0, tk.END)
    rbSeleccionGenero.set(0)
    tbNombre.focus()

def validar_datos():
    if not tbNombre.get().strip():
        messagebox.showwarning("Advertencia", "Por favor ingrese el nombre")
        tbNombre.focus()
        return False
    if not tbApellidos.get().strip():
        messagebox.showwarning("Advertencia", "Por favor ingrese los apellidos")
        tbApellidos.focus()
        return False
    if not tbEdad.get().strip():
        messagebox.showwarning("Advertencia", "Por favor ingrese la edad")
        tbEdad.focus()
        return False
    if not tbEdad.get().isdigit():
        messagebox.showwarning("Advertencia", "La edad debe ser un número")
        tbEdad.focus()
        return False
    if not tbTelefono.get().strip():
        messagebox.showwarning("Advertencia", "Por favor ingrese el teléfono")
        tbTelefono.focus()
        return False
    if not tbEstatura.get().strip():
        messagebox.showwarning("Advertencia", "Por favor ingrese la estatura")
        tbEstatura.focus()
        return False
    if rbSeleccionGenero.get() == 0:
        messagebox.showwarning("Advertencia", "Por favor seleccione un género")
        return False
    return True

def guardar():
    if not validar_datos():
        return
    
    nombres = tbNombre.get().strip()
    apellidos = tbApellidos.get().strip()
    edad = tbEdad.get().strip()
    tel = tbTelefono.get().strip()
    estatura = tbEstatura.get().strip()
    
    genero = ""
    if rbSeleccionGenero.get() == 1:
        genero = "Masculino"
    elif rbSeleccionGenero.get() == 2:
        genero = "Femenino"
    elif rbSeleccionGenero.get() == 3:
        genero = "No Definido"
    
    datos = (f"Nombre: {nombres}\n"
             f"Apellidos: {apellidos}\n"
             f"Edad: {edad}\n"
             f"Telefono: {tel}\n"
             f"Estatura: {estatura}\n"
             f"Género: {genero}\n"
             f"{'-' * 40}")
    
    with open("Datos3N_15Feb26.txt", "a", encoding="utf-8") as archivo:
        archivo.write(datos + "\n")
    
    messagebox.showinfo("Informacion", f"✓ Datos guardados correctamente\n\n{datos}")
    borrar()

def on_enter_guardar(e):
    btnGuardar.config(bg=COLOR_BTN_HOVER_GUARDAR)

def on_leave_guardar(e):
    btnGuardar.config(bg=COLOR_BTN_GUARDAR)

def on_enter_borrar(e):
    btnBorrar.config(bg=COLOR_BTN_HOVER_BORRAR)

def on_leave_borrar(e):
    btnBorrar.config(bg=COLOR_BTN_BORRAR)

# Configuración de la ventana principal
ventana = tk.Tk()
ventana.configure(bg=COLOR_FONDO)
ventana.geometry("450x700")
ventana.title("Formulario de Registro - Version 2.0")
ventana.resizable(False, False)

rbSeleccionGenero = tk.IntVar()

# Frame principal
frame_principal = tk.Frame(ventana, bg=COLOR_FONDO)
frame_principal.pack(expand=True, fill="both", padx=20, pady=20)

# Título
tk.Label(frame_principal, text="📋 REGISTRO DE DATOS", font=("Segoe UI", 18, "bold"), 
         bg=COLOR_FONDO, fg=COLOR_LABEL).pack(pady=(0, 20))

# Nombre
tk.Label(frame_principal, text="Nombre:", font=FUENTE_LABEL, 
         bg=COLOR_FONDO, fg=COLOR_LABEL, anchor="w").pack(fill="x", padx=10, pady=(10, 2))
tbNombre = tk.Entry(frame_principal, width=35, justify="center", font=FUENTE_ENTRY,
                    relief="flat", bd=2, bg=COLOR_ENTRY)
tbNombre.pack(ipady=5)

# Apellidos
tk.Label(frame_principal, text="Apellidos:", font=FUENTE_LABEL, 
         bg=COLOR_FONDO, fg=COLOR_LABEL, anchor="w").pack(fill="x", padx=10, pady=(10, 2))
tbApellidos = tk.Entry(frame_principal, width=35, justify="center", font=FUENTE_ENTRY,
                       relief="flat", bd=2, bg=COLOR_ENTRY)
tbApellidos.pack(ipady=5)

# Edad
tk.Label(frame_principal, text="Edad:", font=FUENTE_LABEL, 
         bg=COLOR_FONDO, fg=COLOR_LABEL, anchor="w").pack(fill="x", padx=10, pady=(10, 2))
tbEdad = tk.Entry(frame_principal, width=10, justify="center", font=FUENTE_ENTRY,
                  relief="flat", bd=2, bg=COLOR_ENTRY)
tbEdad.pack(ipady=5)

# Estatura
tk.Label(frame_principal, text="Estatura (m):", font=FUENTE_LABEL, 
         bg=COLOR_FONDO, fg=COLOR_LABEL, anchor="w").pack(fill="x", padx=10, pady=(10, 2))
tbEstatura = tk.Entry(frame_principal, width=15, justify="center", font=FUENTE_ENTRY,
                      relief="flat", bd=2, bg=COLOR_ENTRY)
tbEstatura.pack(ipady=5)

# Teléfono
tk.Label(frame_principal, text="Telefono:", font=FUENTE_LABEL, 
         bg=COLOR_FONDO, fg=COLOR_LABEL, anchor="w").pack(fill="x", padx=10, pady=(10, 2))
tbTelefono = tk.Entry(frame_principal, width=35, justify="center", font=FUENTE_ENTRY,
                      relief="flat", bd=2, bg=COLOR_ENTRY)
tbTelefono.pack(ipady=5)

# Género
gb = tk.LabelFrame(frame_principal, text="Seleccione un Genero", padx=15, pady=10,
                   bg=COLOR_FRAME, fg=COLOR_LABEL, font=FUENTE_LABEL)
gb.pack(padx=10, pady=20, fill="x")

rbMasculino = tk.Radiobutton(gb, text="♂ Masculino", value=1, variable=rbSeleccionGenero,
                             bg=COLOR_FRAME, fg=COLOR_LABEL, font=FUENTE_ENTRY,
                             selectcolor=COLOR_FRAME, activebackground=COLOR_FRAME)
rbMasculino.grid(column=0, row=0, padx=5)

rbFemenino = tk.Radiobutton(gb, text="♀ Femenino", value=2, variable=rbSeleccionGenero,
                            bg=COLOR_FRAME, fg=COLOR_LABEL, font=FUENTE_ENTRY,
                            selectcolor=COLOR_FRAME, activebackground=COLOR_FRAME)
rbFemenino.grid(column=1, row=0, padx=5)

rbNoDefinido = tk.Radiobutton(gb, text="⚥ No Definido", value=3, variable=rbSeleccionGenero,
                              bg=COLOR_FRAME, fg=COLOR_LABEL, font=FUENTE_ENTRY,
                              selectcolor=COLOR_FRAME, activebackground=COLOR_FRAME)
rbNoDefinido.grid(column=2, row=0, padx=5)

# Botones
gb2 = tk.Frame(frame_principal, bg=COLOR_FONDO)
gb2.pack(pady=15)

btnGuardar = tk.Button(gb2, text="💾 Guardar", width=12, font=FUENTE_BOTON, 
                       bg=COLOR_BTN_GUARDAR, fg="white", relief="flat", 
                       cursor="hand2", command=guardar, pady=10)
btnGuardar.grid(column=0, row=0, padx=10)
btnGuardar.bind("<Enter>", on_enter_guardar)
btnGuardar.bind("<Leave>", on_leave_guardar)

btnBorrar = tk.Button(gb2, text="🗑️ Borrar", width=12, font=FUENTE_BOTON, 
                      bg=COLOR_BTN_BORRAR, fg="white", relief="flat", 
                      cursor="hand2", command=borrar, pady=10)
btnBorrar.grid(column=1, row=0, padx=10)
btnBorrar.bind("<Enter>", on_enter_borrar)
btnBorrar.bind("<Leave>", on_leave_borrar)

tbNombre.focus()
ventana.mainloop()