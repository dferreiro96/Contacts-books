## 📒 Contact Book / Agenda de Contactos v.4

- 📝 A Python CLI program to manage a contact book using Object-Oriented Programming: add, search, delete, and edit contacts, with JSON persistence, CSV export, and a comprehensive automated test suite.

- 📝 Un programa de línea de comandos en Python para gestionar una agenda de contactos usando Programación Orientada a Objetos: añadir, buscar, eliminar y editar contactos, con persistencia en JSON, exportación a CSV y una suite completa de pruebas automatizadas.

### ✨ Features / Funcionalidades

- 🏗️ Object-Oriented Design: Uses inheritance (Contacto, ContactoPersonal, ContactoLaboral) and an Agenda class to manage logic. / Diseño Orientado a Objetos: Usa herencia (Contacto, ContactoPersonal, ContactoLaboral) y una clase Agenda para gestionar la lógica.

- 🔄 Complete CRUD: Add, list, search, edit, and delete contacts. / CRUD Completo: Añadir, listar, buscar, editar y eliminar contactos.

- 🛡️ Data Validation: Prevents duplicate names, phone numbers, and emails. / Validación de Datos: Evita nombres, teléfonos y correos duplicados.

- 💾 Automatic JSON Persistence: Automatically saves changes to Datos.json. / Persistencia Automática en JSON: Guarda los cambios automáticamente en Datos.json.

- 🚑 Crash Protection & Backups: Creates a backup (Datos.back) if the JSON is corrupted, and saves data if the user presses Ctrl+C. / Protección contra Cierres y Copias: Crea un respaldo (Datos.back) si el JSON está corrupto, y guarda los datos si el usuario presiona Ctrl+C.

- 🎂 Birthday Reminder: Checks and displays a reminder at startup if any personal contact has a birthday today. / Recordatorio de Cumpleaños: Verifica y muestra un aviso al iniciar si algún contacto personal está de cumpleaños hoy.

- 📊 CSV Export: Export the contact list to Excel. / Exportación a CSV: Exporta la lista de contactos a Excel.

- 🧪 Automated Testing: Includes a robust test suite using pytest covering over 70% of the codebase, including edge cases, error handling, and mocked inputs. / Testing Automatizado: Incluye una suite de pruebas robusta con pytest que cubre más del 70% del código, incluyendo casos límite, manejo de errores y simulación de entradas.

### 📜 What Changed / Qué Cambió

- 🚀 v.4: Implemented a complete automated testing suite using Pytest, achieving >70% coverage. / Implementación de una suite de testing automatizado con Pytest, logrando >70% de cobertura.

- 🏗️ v.3: Refactored into an Object-Oriented architecture with data persistence and modular design. / Refactorizado a una arquitectura Orientada a Objetos con persistencia y diseño modular.

- ⚙️ v.2: Refactored from a single script into a program with functions. / Refactorizado de un script único a un programa con funciones.

- 🌱 v.1: Initial single-file script. / Script inicial de un solo archivo.

### 📂 Project Structure / Estructura del Proyecto

The code is fully modularized to separate concerns (UI, Logic, Data, and Tests):

![alt text](estructura.png)

### ⚙️ Requirements / Requisitos

- 🐍 Python 3.10 or higher (uses match statements) / Python 3.10 o superior (usa match).

- 📦 Standard library only for the app (json, csv, datetime, shutil) / Solo librería estándar para la app.

- 🧪 Testing: pytest and pytest-cov (install via pip install pytest pytest-cov).

### 🧠 What I Learned / Lo que Aprendí

- 🏗️ Object-Oriented Programming: Classes, Inheritance (super()), and Polymorphism (isinstance). / Programación Orientada a Objetos: Clases, Herencia (super()) y Polimorfismo (isinstance).

- 💾 Data Persistence: Using __dict__ to serialize objects to JSON and reconstructing them. / Persistencia de Datos: Usar __dict__ para serializar objetos a JSON y reconstruirlos.

- 📊 File Export: Using csv.DictWriter for Excel reports and string formatting (.strftime). / Exportación de Archivos: Usar csv.DictWriter para reportes en Excel y formateo de strings.

- 🚑 Exception Handling: Catching specific errors (FileNotFoundError, KeyError) and managing KeyboardInterrupt to save data safely. / Manejo de Excepciones: Capturar errores específicos y gestionar KeyboardInterrupt para guardar datos de forma segura.

- 🔄 Refactoring: Splitting a large codebase into small, testable functions and separating UI from business logic. / Refactorización: Dividir un código grande en funciones pequeñas y separar la interfaz de la lógica de negocio.

- 🧪 Automated Testing (Pytest): Writing unit tests, using fixtures, mocking inputs (patch), testing error paths, and measuring coverage (pytest-cov). / Testing Automatizado (Pytest): Escribir pruebas unitarias, usar fixtures, simular entradas (patch), probar rutas de error y medir cobertura.

### 👨‍💻 Author / Autor

[dferreiro96]

### 🚀 How to Run / Cómo Ejecutar

``` bash
python main.py
```
### 🧪 Run all tests / Ejecutar todos los tests

```bash
pytest
```
### 📊 Run tests with coverage report / Ejecutar tests con reporte de cobertura

```bash
pytest --cov --cov-branch