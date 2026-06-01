from tkinter import *
ventana = Tk()
ventana.title("SIMS - Sistema Hospitalario")
ventana.geometry("600x500")
pacientes = []
titulo = Label(
    ventana,
    text="SISTEMA INTEGRAL DE INFORMACIÓN MÉDICA",
    font=("Arial",18,"bold")
)
titulo.pack(pady=20)
subtitulo = Label(
    ventana,
    text="Registro Básico de Pacientes"
)
subtitulo.pack()
Label(
    ventana,
    text="Nombre"
).pack()
entrada_nombre = Entry(
    ventana,
    width=40
)
entrada_nombre.pack()
Label(
    ventana,
    text="Edad"
).pack()
entrada_edad = Entry(
    ventana,
    width=40
)
entrada_edad.pack()
def guardar():
    nombre = entrada_nombre.get()
    edad = entrada_edad.get()
    paciente = [
        nombre,
        edad
    ]
    pacientes.append(
        paciente
    )
    print(pacientes)
Button(
    ventana,
    text="Registrar Paciente",
    command=guardar
).pack(pady=20)
ventana.mainloop()