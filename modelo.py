
import json
import os
from datetime import datetime, timedelta


class Material:
    def __init__(self, codigo, titulo, autor):
        self.codigo = codigo
        self.titulo = titulo
        self.autor = autor

    def dias_prestamo(self):
        return 0


class Libro(Material):
    def dias_prestamo(self):
        return 7


class Revista(Material):
    def dias_prestamo(self):
        return 3


class Prestamo:
    def __init__(self, codigo, estudiante,
                 codigo_estudiante, tipo_material,
                 codigo_material, titulo, autor,
                 fecha_prestamo):

        self.codigo = codigo
        self.estudiante = estudiante
        self.codigo_estudiante = codigo_estudiante
        self.tipo_material = tipo_material.capitalize()
        self.codigo_material = codigo_material
        self.titulo = titulo
        self.autor = autor
        self.fecha_prestamo = fecha_prestamo

        if self.tipo_material == "Libro":
            self.material = Libro(
                codigo_material, titulo, autor
            )
        elif self.tipo_material == "Revista":
            self.material = Revista(
                codigo_material, titulo, autor
            )
        else:
            raise ValueError("Tipo de material inválido")

        self.dias = self.material.dias_prestamo()

        fecha = datetime.strptime(
            fecha_prestamo, "%d/%m/%Y"
        )

        self.fecha_devolucion = (
            fecha + timedelta(days=self.dias)
        ).strftime("%d/%m/%Y")

    def to_dict(self):
        return {
            "codigo": self.codigo,
            "estudiante": self.estudiante,
            "codigo_estudiante": self.codigo_estudiante,
            "tipo_material": self.tipo_material,
            "codigo_material": self.codigo_material,
            "titulo": self.titulo,
            "autor": self.autor,
            "fecha_prestamo": self.fecha_prestamo,
            "dias": self.dias,
            "fecha_devolucion": self.fecha_devolucion
        }

    @classmethod
    def from_dict(cls, datos):
        return cls(
            datos["codigo"],
            datos["estudiante"],
            datos["codigo_estudiante"],
            datos["tipo_material"],
            datos["codigo_material"],
            datos["titulo"],
            datos["autor"],
            datos["fecha_prestamo"]
        )


class Biblioteca:
    def __init__(self):
        self.archivo = os.path.join(
            os.path.dirname(os.path.abspath(__file__)),
            "prestamos.json"
        )
        self.lista = self.cargar()

    def cargar(self):
        if not os.path.exists(self.archivo):
            return []

        with open(self.archivo, "r", encoding="utf-8") as archivo:
            datos = json.load(archivo)

        return [Prestamo.from_dict(d) for d in datos]

    def guardar(self):
        datos = [p.to_dict() for p in self.lista]

        with open(self.archivo, "w", encoding="utf-8") as archivo:
            json.dump(datos, archivo, indent=4, ensure_ascii=False)

    def agregar(self, prestamo):
        if self.buscar(prestamo.codigo):
            raise ValueError("El código ya existe")

        self.lista.append(prestamo)
        self.guardar()

    def buscar(self, codigo):
        for prestamo in self.lista:
            if prestamo.codigo.lower() == codigo.lower():
                return prestamo
        return None

    def actualizar(self, codigo_original, nuevo):
        if (nuevo.codigo.lower() != codigo_original.lower()
                and self.buscar(nuevo.codigo)):
            raise ValueError("El nuevo código ya existe")

        for i, prestamo in enumerate(self.lista):
            if prestamo.codigo == codigo_original:
                self.lista[i] = nuevo
                self.guardar()
                return

        raise ValueError("Préstamo no encontrado")

    def eliminar(self, codigo):
        prestamo = self.buscar(codigo)

        if prestamo is None:
            raise ValueError("Préstamo no encontrado")

        self.lista.remove(prestamo)
        self.guardar()
