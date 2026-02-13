# 📚 Sistema de Gestión de Librería (Flask MVC)

Este proyecto es una aplicación web para la administración de bibliotecas desarrollada en **Python** utilizando el micro-framework **Flask**. La aplicación permite gestionar el inventario de libros y controlar el flujo de préstamos y devoluciones mediante una interfaz intuitiva y dinámica.

## 📝 Descripción General

La aplicación funciona como un sistema centralizado donde los bibliotecarios pueden:

* **Visualizar el catálogo:** Opción de vista en tabla clásica o en cuadrícula (Grid) visual.
* **Controlar Inventario:** Gestionar estados de disponibilidad de los libros en tiempo real.
* **Gestionar Préstamos:** Interfaz dedicada para asignar libros a socios y registrar devoluciones con un solo clic.
* **Administrar Datos:** CRUD completo (Crear, Leer, Actualizar, Eliminar) para la colección de libros.

## 🚀 Instrucciones para Ejecutar la Aplicación

Sigue estos pasos para configurar tu entorno local:

1. **Clonar el proyecto:**
   ```bash
   cd proyectos/libreria_flask/flask_mvcDev
Activar el entorno virtual (venv):

Bash

# En Windows
venv\Scripts\activate
Instalar las dependencias necesarias:

Bash

pip install flask flask-wtf flask-cors
Iniciar el servidor:

Bash

python run.py
La aplicación se abrirá por defecto en http://127.0.0.1:5000.

🛠️ Estructura del Código
El proyecto sigue el patrón MVC (Modelo-Vista-Controlador) para mantener el código organizado y escalable:

app/models/: Contiene la definición de los datos y la lógica de negocio (clases Libro y Socio).

app/controllers/: Maneja las rutas y la lógica de control. Recibe las peticiones del usuario y procesa la información de la base de datos.

app/templates/: Almacena las plantillas HTML utilizando Jinja2, organizadas por módulos (ej. paginas/libros/).

app/static/: Contiene los activos estáticos como archivos CSS, imágenes y scripts de JavaScript.

config.py: Configuración de seguridad (Secret Key) y parámetros globales de la aplicación.

🔮 Posibles Mejoras Futuras
Para evolucionar este sistema, se plantean las siguientes actualizaciones:

Sistema de Autenticación: Añadir perfiles de usuario (Admin, Bibliotecario, Socio) con diferentes niveles de acceso.

Historial de Préstamos: Implementar un registro histórico para consultar quién tuvo cada libro y en qué fechas.

Fechas de Vencimiento: Alertas visuales para préstamos que excedan el tiempo límite de devolución.

Búsqueda Avanzada: Filtros combinados por autor, género y año de publicación simultáneamente.

API REST: Crear endpoints para que una aplicación externa o móvil pueda consultar la disponibilidad del catálogo.