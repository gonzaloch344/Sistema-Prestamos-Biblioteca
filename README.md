# SISTEMA DE PRESTAMOS DE BIBLIOTECA

## 1. Descripcion del proyecto

Este proyecto consiste en un sistema para gestionar los prestamos de libros y revistas de una biblioteca escolar.

El programa permite registrar los prestamos de los estudiantes y consultar la informacion cuando sea necesario. Tambien permite actualizar y eliminar registros de manera sencilla.

## 2. Tema seleccionado

Prestamos de la biblioteca de un colegio.

## 3. Integrantes

- Gonzalo Andre Cabrera Huaman
- Chosec Titto Randy Romario 

## 4. Tecnologias utilizadas

- Python
- Tkinter
- ttk.Treeview
- Programacion Orientada a Objetos
- Archivos JSON

## 5. Organizacion de los archivos

El proyecto esta dividido en tres archivos principales:

**modelo.py:** Contiene las clases Material, Libro, Revista, Prestamo y Biblioteca. Tambien administra los datos y el almacenamiento.

**vista.py:** Contiene la ventana principal del sistema. Aqui se encuentran los formularios, botones, busqueda y tabla de prestamos.

**main.py:** Es el archivo que permite iniciar y ejecutar el programa.

**prestamos.json:** Archivo donde se guardan los prestamos registrados.

## 6. Funciones del sistema

- Registrar prestamos de libros y revistas.
- Mostrar los prestamos registrados.
- Buscar prestamos por codigo.
- Actualizar informacion de un prestamo.
- Eliminar prestamos.
- Limpiar el formulario.
- Calcular automaticamente los dias de prestamo.
- Calcular la fecha de devolucion.
- Validar los datos ingresados.
- Guardar la informacion en un archivo JSON.

## 7. Como ejecutar el programa

Para iniciar el sistema se deben seguir estos pasos:

1. Tener Python instalado en la computadora.
2. Abrir la carpeta del proyecto.
3. Abrir main.py.
4. Darle clic al boton de run python file:


## 8. Almacenamiento de datos

El sistema utiliza el archivo prestamos.json para guardar los registros.

Los datos permanecen guardados aunque se cierre el programa, siempre y cuando lo hayas registrado. Al iniciar nuevamente el sistema se recupera la informacion registrada.

## 9. Casos de prueba

En la carpeta `pruebas` se encuentran las evidencias de las pruebas realizadas al sistema.

Estas pruebas permiten comprobar el registro de prestamos, las operaciones CRUD y las validaciones.

## 10. Uso de herramientas

Se utilizo ChatGPT como apoyo para revisar y depurar errores del codigo desarrollado por los integrantes. Las pruebas y el diagrama de clases fueron elaborados manualmente.
