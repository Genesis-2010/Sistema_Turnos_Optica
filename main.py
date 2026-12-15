
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from sistema_turnos import SistemaTurnos


sistema = SistemaTurnos()

# Colores de la óptica
CAFE = "#59412F"
DORADO = "#AD894B"
CREMA = "#FAF7F2"
BLANCO = "#FFFFFF"

# Ventana principal
ventana = tk.Tk()
ventana.title("Óptica Salud Visual - Sistema de Turnos")
ventana.geometry("850x650")
ventana.configure(bg=CREMA)

# Encabezado
encabezado = tk.Frame(ventana, bg=CAFE)
encabezado.pack(fill="x")

tk.Label(
    encabezado,
    text="ÓPTICA SALUD VISUAL",
    font=("Arial", 25, "bold"),
    bg=CAFE,
    fg="#E8C98B"
).pack(pady=(15, 0))

tk.Label(
    encabezado,
    text="Cuidando tu Visión",
    font=("Arial", 12),
    bg=CAFE,
    fg=BLANCO
).pack(pady=(0, 15))

tk.Label(
    ventana,
    text="Registro de turnos optométricos",
    font=("Arial", 18, "bold"),
    bg=CREMA,
    fg=CAFE
).pack(pady=20)

# Formulario
formulario = tk.Frame(ventana, bg=CREMA)
formulario.pack(pady=5)

campos = [
    "Cédula",
    "Nombres y apellidos",
    "Edad",
    "Especialidad",
    "Día del turno",
    "Hora del turno",
    "Valor de consulta ($)",
    "Atención prioritaria"
]

entradas = []

for i, campo in enumerate(campos):
    fila = i // 2
    columna = (i % 2) * 2

    tk.Label(
        formulario,
        text=campo,
        font=("Arial", 11, "bold"),
        bg=CREMA,
        fg=CAFE
    ).grid(
        row=fila * 2,
        column=columna,
        sticky="w",
        padx=20,
        pady=(10, 3)
    )

    if i == 3:
        entrada = ttk.Combobox(
            formulario,
            values=[
                "Optometría",
                "Control visual",
                "Adaptación de lentes de contacto"
            ],
            state="readonly",
            width=32
        )

    elif i == 4:
        entrada = ttk.Combobox(
            formulario,
            values=sistema.dias,
            state="readonly",
            width=32
        )

    elif i == 5:
        entrada = ttk.Combobox(
            formulario,
            values=sistema.horarios,
            state="readonly",
            width=32
        )

    elif i == 7:
        entrada = ttk.Combobox(
            formulario,
            values=["Sí", "No"],
            state="readonly",
            width=32
        )

    else:
        entrada = ttk.Entry(formulario, width=35)

    entrada.grid(
        row=fila * 2 + 1,
        column=columna,
        padx=20,
        pady=5,
        ipady=5
    )

    entradas.append(entrada)


# Registrar turno
def registrar():
    try:
        datos = [entrada.get() for entrada in entradas]

        sistema.registrar_turno(*datos)

        messagebox.showinfo(
            "Registro exitoso",
            "Turno registrado correctamente."
        )

        for entrada in entradas:
            if isinstance(entrada, ttk.Combobox):
                entrada.set("")
            else:
                entrada.delete(0, tk.END)

    except ValueError as error:
        messagebox.showerror("Error de registro", str(error))


# Mostrar tabla de pacientes
def mostrar_tabla(datos, titulo):
    if not datos:
        messagebox.showinfo(
            "Información",
            "No se encontraron registros."
        )
        return

    nueva = tk.Toplevel(ventana)
    nueva.title(titulo)
    nueva.geometry("1100x400")
    nueva.configure(bg=CREMA)

    tk.Label(
        nueva,
        text=titulo,
        font=("Arial", 18, "bold"),
        bg=CREMA,
        fg=CAFE
    ).pack(pady=15)

    columnas = (
        "Cédula", "Nombres", "Edad",
        "Especialidad", "Día", "Hora",
        "Valor", "Prioridad", "Código"
    )

    marco = tk.Frame(nueva)
    marco.pack(fill="both", expand=True, padx=15, pady=10)

    tabla = ttk.Treeview(
        marco,
        columns=columnas,
        show="headings"
    )

    anchos = [110, 180, 50, 230, 90, 70, 70, 80, 65]

    for columna, ancho in zip(columnas, anchos):
        tabla.heading(columna, text=columna)
        tabla.column(columna, width=ancho, anchor="center")

    for registro in datos:
        tabla.insert("", tk.END, values=registro)

    barra = ttk.Scrollbar(
        marco,
        orient="horizontal",
        command=tabla.xview
    )

    tabla.configure(xscrollcommand=barra.set)

    barra.pack(side="bottom", fill="x")
    tabla.pack(fill="both", expand=True)


# Visualizar turnos
def visualizar():
    mostrar_tabla(
        sistema.visualizar_turnos(),
        "Turnos registrados"
    )


# Consultar paciente
def consultar():
    cedula = simpledialog.askstring(
        "Consultar paciente",
        "Ingrese la cédula del paciente:"
    )

    if cedula is not None:
        if len(cedula.strip()) != 10 or not cedula.strip().isdigit():
            messagebox.showerror(
                "Error",
                "Ingrese una cédula de 10 dígitos."
            )
            return

        mostrar_tabla(
            sistema.consultar_paciente(cedula),
            "Resultado de la consulta"
        )


# Reporte de disponibilidad
def reporte():
    nueva = tk.Toplevel(ventana)
    nueva.title("Disponibilidad de turnos")
    nueva.geometry("850x450")
    nueva.configure(bg=CREMA)

    tk.Label(
        nueva,
        text="Disponibilidad semanal de turnos",
        font=("Arial", 18, "bold"),
        bg=CREMA,
        fg=CAFE
    ).pack(pady=20)

    marco = tk.Frame(nueva, bg=CREMA)
    marco.pack()

    matriz = sistema.mostrar_reporte()

    encabezados = ["Hora"] + sistema.dias

    for j, dia in enumerate(encabezados):
        tk.Label(
            marco,
            text=dia,
            bg=CAFE,
            fg=BLANCO,
            width=12,
            height=2
        ).grid(row=0, column=j, padx=1, pady=1)

    for i, hora in enumerate(sistema.horarios):
        tk.Label(
            marco,
            text=hora,
            bg=DORADO,
            fg=BLANCO,
            width=12,
            height=2
        ).grid(row=i + 1, column=0, padx=1, pady=1)

        for j, estado in enumerate(matriz[i]):
            texto = "Disponible" if estado == 0 else "Ocupado"
            color = "#D4EDDA" if estado == 0 else "#F8D7DA"

            tk.Label(
                marco,
                text=texto,
                bg=color,
                width=12,
                height=2
            ).grid(
                row=i + 1,
                column=j + 1,
                padx=1,
                pady=1
            )

    total, ocupados, disponibles = sistema.obtener_resumen()

    tk.Label(
        nueva,
        text=(
            f"Total: {total}   |   "
            f"Ocupados: {ocupados}   |   "
            f"Disponibles: {disponibles}"
        ),
        font=("Arial", 12, "bold"),
        bg=CREMA,
        fg=CAFE
    ).pack(pady=20)


# Salir del programa
def salir():
    respuesta = messagebox.askyesno(
        "Salir",
        "¿Desea cerrar el sistema?"
    )

    if respuesta:
        ventana.destroy()


# Botón principal
tk.Button(
    ventana,
    text="REGISTRAR TURNO",
    command=registrar,
    bg=DORADO,
    fg=BLANCO,
    font=("Arial", 12, "bold"),
    width=35,
    cursor="hand2"
).pack(pady=20)

# Botones secundarios
botones = tk.Frame(ventana, bg=CREMA)
botones.pack()

opciones = [
    ("Visualizar turnos", visualizar),
    ("Consultar paciente", consultar),
    ("Disponibilidad", reporte),
    ("Salir", salir)
]

for i, (texto, funcion) in enumerate(opciones):
    tk.Button(
        botones,
        text=texto,
        command=funcion,
        bg=CAFE,
        fg=BLANCO,
        font=("Arial", 10, "bold"),
        width=20,
        cursor="hand2"
    ).grid(
        row=i // 2,
        column=i % 2,
        padx=10,
        pady=5,
        ipady=5
    )

# Pie de página
tk.Label(
    ventana,
    text="Óptica Salud Visual | Sistema de gestión de turnos",
    bg=CAFE,
    fg=BLANCO,
    font=("Arial", 10)
).pack(side="bottom", fill="x", ipady=8)

ventana.protocol("WM_DELETE_WINDOW", salir)

ventana.mainloop()
