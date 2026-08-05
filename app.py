from database import (
    agregar_material, 
    consultar_materiales,
    actualizar_material,
    eliminar_material
)
from tkinter import messagebox
from tkinter import *
from tkinter import ttk
def validar_numero(valor):
    return valor.isdigit() or valor == ""

ventana = Tk()
vcmd = (ventana.register(validar_numero), "%P")
ventana.title("Sistema de Registro de Materiales")
ventana.state("zoomed")
ventana.resizable(False, False)

titulo = Label(
    ventana,
    text="Sistema de Registro de Materiales",
    font=("Arial", 16 , "bold")

)
def agregar():

    nombre = entry_nombre.get().strip()
    cantidad = entry_cantidad.get().strip()
    estado = entry_estado.get().strip()
    ubicacion = entry_ubicacion.get().strip()
    fecha = entry_fecha.get().strip()

    # Validar campos vacíos
    if not nombre or not cantidad or not estado or not ubicacion or not fecha:
        messagebox.showerror("Error", "Debe completar todos los campos.")
        return

    # Validar cantidad
    if not cantidad.isdigit():
        messagebox.showerror("Error", "La cantidad debe contener únicamente números.")
        return

    if int(cantidad) <= 0:
        messagebox.showerror("Error", "La cantidad debe ser mayor que cero.")
        return

    # Validar nombre
    if len(nombre) < 3:
        messagebox.showerror("Error", "El nombre del material es demasiado corto.")
        return

    agregar_material(nombre, cantidad, estado, ubicacion, fecha)

    consultar()
    limpiar()

    messagebox.showinfo("Éxito", "Material agregado correctamente")


def consultar():

    datos = consultar_materiales()

    for fila in tabla.get_children():
        tabla.delete(fila)

    for dato in datos:
        tabla.insert("", END, values=dato)

def limpiar():

    entry_nombre.delete(0, END)
    entry_cantidad.delete(0, END)
    entry_estado.current(0)
    entry_ubicacion.delete(0, END)
    entry_fecha.delete(0, END)



def actualizar():

    if not entry_id.get():
        messagebox.showerror("Error", "Debe seleccionar un material.")
        return

    nombre = entry_nombre.get().strip()
    cantidad = entry_cantidad.get().strip()
    estado = entry_estado.get().strip()
    ubicacion = entry_ubicacion.get().strip()
    fecha = entry_fecha.get().strip()

    if not nombre or not cantidad or not estado or not ubicacion or not fecha:
        messagebox.showerror("Error", "Debe completar todos los campos.")
        return

    if not cantidad.isdigit():
        messagebox.showerror("Error", "La cantidad debe contener únicamente números.")
        return

    if int(cantidad) <= 0:
        messagebox.showerror("Error", "La cantidad debe ser mayor que cero.")
        return

    actualizar_material(
        entry_id.get(),
        nombre,
        cantidad,
        estado,
        ubicacion,
        fecha
    )

    consultar()
    limpiar()

    messagebox.showinfo("Éxito", "Material actualizado correctamente")
def eliminar():

    eliminar_material(entry_id.get())

    consultar()
    limpiar()

    messagebox.showinfo("Exito", "Material eliminado correctamente")
titulo.pack(pady=10)

frame = Frame(ventana)
frame.pack(pady=10)

Label(frame,text="ID").grid(row=0,column=2)

entry_id = Entry(frame,width=10)
entry_id.grid(row=0,column=3)

Label(frame, text="Nombre").grid(row=0, column=0, padx=5, pady=5)
entry_nombre = Entry(frame, width=30)
entry_nombre.grid(row=0, column=1)

Label(frame, text="Cantidad").grid(row=1, column=0)

entry_cantidad = Entry(
    frame,
    width=30,
    validate="key",
    validatecommand=vcmd
)
entry_cantidad.grid(row=1, column=1)

Label(frame, text="Estado").grid(row=2, column=0, padx=5, pady=5)

entry_estado = ttk.Combobox(
    frame,
    width=27,
    values=["Disponible", "En uso", "Dañado"],
    state="readonly"
)
entry_estado.grid(row=2, column=1, padx=5, pady=5)

entry_estado.current(0)

Label(frame, text="Ubicacion").grid(row=3, column=0, padx=5, pady=5)
entry_ubicacion = Entry(frame, width=30)
entry_ubicacion.grid(row=3, column=1)

Label(frame, text="Fecha de Ingreso").grid(row=4, column=0, padx=5, pady=5)
entry_fecha = Entry(frame, width=30)
entry_fecha.grid(row=4, column=1)

frame_botones = Frame(ventana)
frame_botones.pack(pady=15)

Button(
    frame_botones, 
    text="Agregar", 
    width=15, 
    command=agregar,
    bg="#28a745",
    fg="white"
    ).grid(row=0, column=0, padx=5)

Button(
    frame_botones, 
    text="Consultar", 
    width=15, command=consultar,
    bg="#28a745",
    fg="white"
    ).grid(row=0, column=1, padx=5)

Button(frame_botones,
        text="Actualizar",
        width=15, command=actualizar,
        bg="#007BFF",
        fg="white"
        ).grid(row=0, column=2, padx=5)

Button(
       frame_botones,
       text="Eliminar", 
       width=15, command=eliminar,
       bg="#DC3545" ,
       fg="white"
       ).grid(row=0, column=3, padx=5)

Button(frame_botones,
        text="Limpiar", 
        width=15, command=limpiar,
        bg="#6C757D"
        ).grid(row=0, column=4, padx=5)

tabla = ttk.Treeview(
    ventana,
    columns=("ID", "Nombre", "Cantidad", "Estado", "Ubicacion", "Fecha"),
    show="headings"
)

tabla.heading("ID", text="ID")

tabla.heading("Nombre", text="Nombre")

tabla.heading("Cantidad", text="Cantidad")

tabla.heading("Estado", text="Estado")

tabla.heading("Ubicacion", text="Ubicacion")

tabla.heading("Fecha", text="Fecha")


tabla.column("ID", width=50)
tabla.column("Nombre", width=180)
tabla.column("Cantidad", width=80)
tabla.column("Estado", width=120)
tabla.column("Ubicacion", width=150)
tabla.column("Fecha", width=120)

tabla.pack(fill=BOTH, expand=True, padx=10, pady=10)

ventana.mainloop()

