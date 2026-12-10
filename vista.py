import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

from modelo import Biblioteca, Prestamo


class App:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("Sistema de Préstamos de Biblioteca")
        self.ventana.geometry("1150x700")

        self.biblioteca = Biblioteca()
        self.codigo_seleccionado = None
        self.entradas = {}

        self.crear_interfaz()
        self.mostrar()

    def crear_campo(self, frame, texto, fila, columna, clave,
                    estado="normal"):

        tk.Label(frame, text=texto).grid(
            row=fila, column=columna * 2,
            padx=5, pady=5, sticky="e"
        )

        entrada = tk.Entry(frame, width=25, state=estado)
        entrada.grid(
            row=fila, column=columna * 2 + 1,
            padx=5, pady=5
        )

        self.entradas[clave] = entrada

    def crear_interfaz(self):

        titulo = tk.Label(
            self.ventana,
            text="SISTEMA DE PRÉSTAMOS DE BIBLIOTECA",
            font=("Arial", 18, "bold"),
            bg="#1d5f91",
            fg="white",
            pady=15
        )
        titulo.pack(fill="x")

        formulario = tk.LabelFrame(
            self.ventana,
            text="Registro de préstamos",
            padx=10,
            pady=10
        )
        formulario.pack(fill="x", padx=15, pady=10)

        campos = [
            ("Código de préstamo", "codigo"),
            ("Nombre del estudiante", "estudiante"),
            ("Código del estudiante", "codigo_estudiante"),
            ("Tipo de material", "tipo_material"),
            ("Código del material", "codigo_material"),
            ("Título", "titulo"),
            ("Autor", "autor"),
            ("Fecha de préstamo", "fecha_prestamo")
        ]

        for i, (texto, clave) in enumerate(campos):
            self.crear_campo(
                formulario, texto, i // 2, i % 2, clave
            )

        self.crear_campo(
            formulario, "Días de préstamo", 4, 0,
            "dias", "readonly"
        )

        self.crear_campo(
            formulario, "Fecha de devolución", 4, 1,
            "fecha_devolucion", "readonly"
        )

        botones = tk.Frame(self.ventana)
        botones.pack(pady=5)

        tk.Button(
            botones, text="Registrar",
            command=self.agregar, width=13
        ).grid(row=0, column=0, padx=4)

        tk.Button(
            botones, text="Actualizar",
            command=self.actualizar, width=13
        ).grid(row=0, column=1, padx=4)

        tk.Button(
            botones, text="Eliminar",
            command=self.eliminar, width=13
        ).grid(row=0, column=2, padx=4)

        tk.Button(
            botones, text="Limpiar",
            command=self.limpiar, width=13
        ).grid(row=0, column=3, padx=4)

        tk.Button(
            botones, text="Salir",
            command=self.salir, width=13
        ).grid(row=0, column=4, padx=4)

        busqueda = tk.LabelFrame(
            self.ventana, text="Búsqueda de préstamos",
            padx=10, pady=8
        )
        busqueda.pack(fill="x", padx=15, pady=5)

        tk.Label(
            busqueda, text="Código de préstamo:"
        ).pack(side="left")

        self.txt_buscar = tk.Entry(busqueda, width=30)
        self.txt_buscar.pack(side="left", padx=8)

        tk.Button(
            busqueda, text="Buscar",
            command=self.buscar
        ).pack(side="left")

        tk.Button(
            busqueda, text="Mostrar todos",
            command=self.mostrar
        ).pack(side="left", padx=5)

        marco_tabla = tk.LabelFrame(
            self.ventana, text="Préstamos registrados",
            padx=10, pady=10
        )
        marco_tabla.pack(
            fill="both", expand=True, padx=15, pady=10
        )

        columnas = (
            "codigo", "estudiante", "tipo", "titulo",
            "fecha", "dias", "devolucion"
        )

        self.tabla = ttk.Treeview(
            marco_tabla, columns=columnas,
            show="headings"
        )

        encabezados = {
            "codigo": "Código",
            "estudiante": "Estudiante",
            "tipo": "Tipo",
            "titulo": "Material",
            "fecha": "Préstamo",
            "dias": "Días",
            "devolucion": "Devolución"
        }

        for columna, texto in encabezados.items():
            self.tabla.heading(columna, text=texto)
            self.tabla.column(columna, width=130)

        self.tabla.pack(
            side="left", fill="both", expand=True
        )

        scroll = ttk.Scrollbar(
            marco_tabla, orient="vertical",
            command=self.tabla.yview
        )
        scroll.pack(side="right", fill="y")

        self.tabla.configure(yscrollcommand=scroll.set)

        self.tabla.bind(
            "<<TreeviewSelect>>", self.seleccionar
        )

    def obtener_datos(self):
        claves = [
            "codigo", "estudiante", "codigo_estudiante",
            "tipo_material", "codigo_material",
            "titulo", "autor", "fecha_prestamo"
        ]

        return {
            clave: self.entradas[clave].get().strip()
            for clave in claves
        }

    def validar(self, datos):
        for valor in datos.values():
            if valor == "":
                messagebox.showwarning(
                    "Aviso", "Complete todos los campos"
                )
                return False

        if datos["tipo_material"].lower() not in [
            "libro", "revista"
        ]:
            messagebox.showwarning(
                "Aviso", "Ingrese Libro o Revista"
            )
            return False

        try:
            datetime.strptime(
                datos["fecha_prestamo"], "%d/%m/%Y"
            )
        except ValueError:
            messagebox.showwarning(
                "Aviso", "La fecha debe tener formato dd/mm/aaaa"
            )
            return False

        return True

    def crear_prestamo(self, datos):
        return Prestamo(
            datos["codigo"],
            datos["estudiante"],
            datos["codigo_estudiante"],
            datos["tipo_material"],
            datos["codigo_material"],
            datos["titulo"],
            datos["autor"],
            datos["fecha_prestamo"]
        )

    def agregar(self):
        datos = self.obtener_datos()

        if not self.validar(datos):
            return

        try:
            prestamo = self.crear_prestamo(datos)
            self.biblioteca.agregar(prestamo)

            messagebox.showinfo(
                "Correcto", "Préstamo registrado"
            )

            self.mostrar()
            self.limpiar()

        except ValueError as error:
            messagebox.showwarning("Aviso", str(error))

    def mostrar(self, registros=None):
        self.tabla.delete(*self.tabla.get_children())

        if registros is None:
            registros = self.biblioteca.lista

        for p in registros:
            self.tabla.insert(
                "", "end",
                iid=p.codigo,
                values=(
                    p.codigo,
                    p.estudiante,
                    p.tipo_material,
                    p.titulo,
                    p.fecha_prestamo,
                    p.dias,
                    p.fecha_devolucion
                )
            )

    def seleccionar(self, evento=None):
        seleccion = self.tabla.selection()

        if not seleccion:
            return

        prestamo = self.biblioteca.buscar(seleccion[0])

        if prestamo is None:
            return

        self.codigo_seleccionado = prestamo.codigo
        self.limpiar_campos()

        datos = prestamo.to_dict()

        for clave in [
            "codigo", "estudiante", "codigo_estudiante",
            "tipo_material", "codigo_material",
            "titulo", "autor", "fecha_prestamo",
            "dias", "fecha_devolucion"
        ]:
            self.poner_valor(clave, datos[clave])

    def poner_valor(self, clave, valor):
        entrada = self.entradas[clave]

        entrada.config(state="normal")
        entrada.delete(0, tk.END)
        entrada.insert(0, str(valor))

        if clave in ["dias", "fecha_devolucion"]:
            entrada.config(state="readonly")

    def actualizar(self):
        if not self.codigo_seleccionado:
            messagebox.showwarning(
                "Aviso", "Seleccione un préstamo"
            )
            return

        datos = self.obtener_datos()

        if not self.validar(datos):
            return

        try:
            nuevo = self.crear_prestamo(datos)

            self.biblioteca.actualizar(
                self.codigo_seleccionado, nuevo
            )

            messagebox.showinfo(
                "Correcto", "Préstamo actualizado"
            )

            self.codigo_seleccionado = None
            self.mostrar()
            self.limpiar()

        except ValueError as error:
            messagebox.showwarning("Aviso", str(error))

    def eliminar(self):
        if not self.codigo_seleccionado:
            messagebox.showwarning(
                "Aviso", "Seleccione un préstamo"
            )
            return

        confirmar = messagebox.askyesno(
            "Confirmar", "¿Eliminar el préstamo seleccionado?"
        )

        if confirmar:
            try:
                self.biblioteca.eliminar(
                    self.codigo_seleccionado
                )

                self.codigo_seleccionado = None
                self.mostrar()
                self.limpiar()

            except ValueError as error:
                messagebox.showwarning("Aviso", str(error))

    def buscar(self):
        texto = self.txt_buscar.get().strip().lower()

        if texto == "":
            self.mostrar()
            return

        resultados = [
            p for p in self.biblioteca.lista
            if texto in p.codigo.lower()
        ]

        self.mostrar(resultados)

        if not resultados:
            messagebox.showinfo(
                "Búsqueda", "No se encontraron préstamos"
            )

    def limpiar_campos(self):
        for clave, entrada in self.entradas.items():
            entrada.config(state="normal")
            entrada.delete(0, tk.END)

            if clave in ["dias", "fecha_devolucion"]:
                entrada.config(state="readonly")

    def limpiar(self):
        self.limpiar_campos()
        self.codigo_seleccionado = None

        seleccion = self.tabla.selection()
        if seleccion:
            self.tabla.selection_remove(*seleccion)

    def salir(self):
        if messagebox.askyesno(
            "Salir", "¿Desea cerrar el sistema?"
        ):
            self.ventana.destroy()