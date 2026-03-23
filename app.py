import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry

# ------------------ ESTRUCTURAS ------------------
pila = []
cola = []
lista = []

# ------------------ CLASE ------------------
class EstructuraDatosAfiliado:
    def __init__(self, tipo_id, numero_id, nombre, ingresos, servicio, empleo, fecha):
        self.tipo_id = tipo_id
        self.numero_id = numero_id
        self.nombre = nombre
        self.ingresos = ingresos
        self.servicio = servicio
        self.empleo = empleo
        self.fecha = fecha
        self.tarifa = self.calcular_tarifa()

    def calcular_tarifa(self):
        ingreso = self.ingresos

        # Tarifa base
        if self.empleo == "Empleado":
            if ingreso <= 2000000: tarifa = 45000
            elif ingreso <= 3000000: tarifa = 60000
            elif ingreso <= 4000000: tarifa = 75000
            elif ingreso <= 5000000: tarifa = 90000
            else: tarifa = 150000
        else:
            if ingreso <= 2000000: tarifa = 10000
            elif ingreso <= 3000000: tarifa = 20000
            elif ingreso <= 4000000: tarifa = 30000
            elif ingreso <= 5000000: tarifa = 40000
            else: tarifa = 80000

        # Ajuste por servicio
        if self.servicio == "Ingreso a parque":
            tarifa += 2500
        elif self.servicio == "Curso de formación":
            tarifa += 7500
        elif self.servicio == "Paquete de viaje":
            tarifa += 10000
        elif self.servicio == "Medicina preventiva":
            tarifa += ingreso * 0.1

        return tarifa

# ------------------ LOGIN ------------------
def mostrar_login():
    def validar_login():
        if entry_pass.get() == "Caja":
            ventana.destroy()
            mostrar_app()
        else:
            messagebox.showerror("Error", "Contraseña incorrecta")

    def acerca_de():
        messagebox.showinfo("Acerca de",
                            "Curso: Estructuras de Datos\n"
                            "Estudiante: Javier Castillo\n"
                            "Grupo: 301305A_2201")

    ventana = tk.Tk()
    ventana.title("Login - Compensándote")

    tk.Label(ventana, text="Contraseña").pack(pady=5)
    entry_pass = tk.Entry(ventana, show="*")
    entry_pass.pack()

    tk.Button(ventana, text="Ingresar", command=validar_login).pack(pady=5)
    tk.Button(ventana, text="Acerca de", command=acerca_de).pack()
    tk.Button(ventana, text="Salir", command=ventana.quit).pack(pady=5)

    ventana.mainloop()

# ------------------ APP PRINCIPAL ------------------
def mostrar_app():
    ventana = tk.Tk()
    ventana.title("Caja Compensándote – Control de Afiliados")

    # ---------------- VARIABLES ----------------
    estructura = tk.StringVar(value="Pila")
    tipo_id = tk.StringVar()
    servicio = tk.StringVar()
    empleo = tk.StringVar()

    # ---------------- VALIDACIONES ----------------
    def solo_numeros(P):
        return P.isdigit() or P == ""

    def solo_letras(P):
        return P.replace(" ", "").isalpha() or P == ""

    vcmd_num = ventana.register(solo_numeros)
    vcmd_letras = ventana.register(solo_letras)

    # ---------------- FORMULARIO ----------------
    tk.Label(ventana, text="Tipo ID").grid(row=0, column=0)
    ttk.Combobox(ventana, values=["CC","CE","NUIP","PAS"], textvariable=tipo_id).grid(row=0, column=1)

    tk.Label(ventana, text="Número ID").grid(row=1, column=0)
    entry_id = tk.Entry(ventana, validate="key", validatecommand=(vcmd_num,"%P"))
    entry_id.grid(row=1, column=1)

    tk.Label(ventana, text="Nombre").grid(row=2, column=0)
    entry_nombre = tk.Entry(ventana, validate="key", validatecommand=(vcmd_letras,"%P"))
    entry_nombre.grid(row=2, column=1)

    tk.Label(ventana, text="Ingresos").grid(row=3, column=0)
    entry_ingresos = tk.Entry(ventana, validate="key", validatecommand=(vcmd_num,"%P"))
    entry_ingresos.grid(row=3, column=1)

    tk.Label(ventana, text="Servicio").grid(row=4, column=0)
    ttk.Combobox(ventana, values=[
        "Subsidio de desempleo",
        "Ingreso a parque",
        "Curso de formación",
        "Paquete de viaje",
        "Medicina preventiva"], textvariable=servicio).grid(row=4, column=1)

    tk.Label(ventana, text="Tipo empleo").grid(row=5, column=0)
    tk.Radiobutton(ventana, text="Empleado", variable=empleo, value="Empleado").grid(row=5, column=1)
    tk.Radiobutton(ventana, text="Independiente", variable=empleo, value="Independiente").grid(row=5, column=2)

    tk.Label(ventana, text="Fecha").grid(row=6, column=0)
    fecha = DateEntry(ventana, date_pattern="dd/mm/yyyy")
    fecha.grid(row=6, column=1)

    tk.Label(ventana, text="Estructura").grid(row=7, column=0)
    ttk.Combobox(ventana, values=["Pila","Cola","Lista"], textvariable=estructura).grid(row=7, column=1)

    tk.Label(ventana, text="Tarifa").grid(row=8, column=0)
    entry_tarifa = tk.Entry(ventana, state="readonly")
    entry_tarifa.grid(row=8, column=1)

    tk.Label(ventana, text="Reporte").grid(row=9, column=0)
    entry_reporte = tk.Entry(ventana, state="readonly")
    entry_reporte.grid(row=9, column=1)

    # ---------------- TREEVIEW ----------------
    tree = ttk.Treeview(ventana, columns=("ID","Nombre","Ingresos","Tarifa"), show="headings")
    tree.heading("ID", text="ID")
    tree.heading("Nombre", text="Nombre")
    tree.heading("Ingresos", text="Ingresos")
    tree.heading("Tarifa", text="Tarifa")
    tree.grid(row=10, column=0, columnspan=4)

    # ---------------- FUNCIONES ----------------
    def calcular():
        try:
            af = EstructuraDatosAfiliado(
                tipo_id.get(),
                int(entry_id.get()),
                entry_nombre.get(),
                float(entry_ingresos.get()),
                servicio.get(),
                empleo.get(),
                fecha.get()
            )
            entry_tarifa.config(state="normal")
            entry_tarifa.delete(0, tk.END)
            entry_tarifa.insert(0, str(int(af.tarifa)))
            entry_tarifa.config(state="readonly")
        except:
            messagebox.showerror("Error", "Datos incompletos")

    def registrar():
        try:
            af = EstructuraDatosAfiliado(
                tipo_id.get(),
                int(entry_id.get()),
                entry_nombre.get(),
                float(entry_ingresos.get()),
                servicio.get(),
                empleo.get(),
                fecha.get()
            )

            if estructura.get() == "Pila":
                pila.append(af)
            elif estructura.get() == "Cola":
                cola.append(af)
            else:
                lista.append(af)

            tree.insert("", "end", values=(af.numero_id, af.nombre, af.ingresos, int(af.tarifa)))

        except:
            messagebox.showerror("Error", "Datos inválidos")

    def reporte():
        if estructura.get() == "Pila":
            total = sum(a.tarifa for a in pila)
            entry_reporte.config(state="normal")
            entry_reporte.delete(0, tk.END)
            entry_reporte.insert(0, str(int(total)))
            entry_reporte.config(state="readonly")

        elif estructura.get() == "Cola":
            entry_reporte.config(state="normal")
            entry_reporte.delete(0, tk.END)
            entry_reporte.insert(0, str(len(cola)))
            entry_reporte.config(state="readonly")

        else:
            if lista:
                prom = sum(a.ingresos for a in lista) / len(lista)
                entry_reporte.config(state="normal")
                entry_reporte.delete(0, tk.END)
                entry_reporte.insert(0, str(int(prom)))
                entry_reporte.config(state="readonly")

    def eliminar():
        if not messagebox.askyesno("Confirmar", "¿Eliminar registro?"):
            return

        if estructura.get() == "Pila" and pila:
            pila.pop()
        elif estructura.get() == "Cola" and cola:
            cola.pop(0)
        elif estructura.get() == "Lista":
            id_buscar = entry_id.get()
            for a in lista:
                if str(a.numero_id) == id_buscar:
                    lista.remove(a)
                    break

        for i in tree.get_children():
            tree.delete(i)

    def limpiar():
        entry_id.delete(0, tk.END)
        entry_nombre.delete(0, tk.END)
        entry_ingresos.delete(0, tk.END)

    # ---------------- BOTONES ----------------
    tk.Button(ventana, text="Calcular", command=calcular).grid(row=11, column=0)
    tk.Button(ventana, text="Registrar", command=registrar).grid(row=11, column=1)
    tk.Button(ventana, text="Reporte", command=reporte).grid(row=11, column=2)
    tk.Button(ventana, text="Eliminar", command=eliminar).grid(row=11, column=3)
    tk.Button(ventana, text="Limpiar", command=limpiar).grid(row=12, column=1)
    tk.Button(ventana, text="Salir", command=ventana.quit).grid(row=12, column=2)

    ventana.mainloop()

# ------------------ EJECUCIÓN ------------------
mostrar_login()