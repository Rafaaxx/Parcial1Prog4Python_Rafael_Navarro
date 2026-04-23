# Parcial 1 - Programación 4 (UTN)

**Alumno:** Rafael Navarro  
**Carrera:** Tecnicatura Universitaria en Programación  
**Docente:** Prof. G. Espejo  

---

##  Presentación del Proyecto (Video)
En el siguiente video se realiza la demostración completa del funcionamiento, la arquitectura y el código:

https://drive.google.com/drive/folders/1516Uc44FChYeDtB1CS-McsP4vMVgNv0a?usp=sharing
---

##  Descripción del Proyecto
Este proyecto es un backend diseñado para la gestión de un catálogo de productos gastronómicos. Permite administrar **Categorías**, **Productos** e **Ingredientes**, manejando relaciones complejas entre ellos (N:N y 1:N) y asegurando la integridad de los datos mediante validaciones estrictas y persistencia en base de datos.

### Características Principales:
* **Gestión de Productos:** CRUD completo con persistencia en PostgreSQL.
* **Relaciones Complejas:** Implementación de relaciones Muchos a Muchos (Productos-Ingredientes) y relación recursiva (Categorías-Subcategorías).
* **Borrado Lógico:** Los registros no se eliminan físicamente de la base de datos, sino que se desactivan para mantener la integridad histórica.
* **Arquitectura Robusta:** Uso de patrones **Repository** y **Unit of Work**.

---

##  Tecnologías Utilizadas

* **Python 3.10+**
* **FastAPI:** Framework para la construcción de la API.
* **SQLModel / SQLAlchemy:** ORM para el modelado y gestión de base de datos.
* **PostgreSQL:** Motor de base de datos relacional.
* **Pydantic:** Validación de datos y Schemas (DTOs).

---

## Configuración y Ejecución

### Requisitos previos:
* Python instalado.
* PostgreSQL corriendo localmente.

### Pasos para el Backend:
1.  Clonar el repositorio.
2.  Crear un entorno virtual: `python -m venv .venv`
3.  Activar entorno: 
    * Windows: `.venv\Scripts\activate`
    * Linux/Mac: `source .venv/bin/activate`
4.  Instalar dependencias: `pip install -r requirements.txt`
5.  Configurar la variable de entorno `DATABASE_URL`.
6.  Ejecutar la API: `python -m fastapi dev app/main.py`.

---

## Estructura del Repositorio
* `/app`: Código fuente del Backend (módulos de Producto, Categoría e Ingrediente).
* `requirements.txt`: Lista de dependencias del proyecto.
* `README.md`: Documentación del proyecto.