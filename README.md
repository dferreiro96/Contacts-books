# 📒 Contact Book / Agenda de Contactos v.5

- 📝 A Python CLI program to manage a contact book using Object-Oriented Programming and SQLite persistence: add, search, edit, and delete contacts, export to CSV, and run a comprehensive automated test suite.

- 📝 Un programa de línea de comandos en Python para gestionar una agenda de contactos usando Programación Orientada a Objetos y persistencia en SQLite: añadir, buscar, editar y eliminar contactos, exportar a CSV y ejecutar una suite completa de pruebas automatizadas.

### ✨ Features / Funcionalidades

- 🏗️ **Object-Oriented Design / Diseño Orientado a Objetos:** Uses inheritance (`Contacto`, `ContactoPersonal`, `ContactoLaboral`) and an `Agenda` class to manage business logic. / Usa herencia (`Contacto`, `ContactoPersonal`, `ContactoLaboral`) y una clase `Agenda` para gestionar la lógica de negocio.

- 🔄 **Complete CRUD / CRUD Completo:** Add, list, search, edit, and delete contacts. / Añadir, listar, buscar, editar y eliminar contactos.

- 🛡️ **Data Validation / Validación de Datos:** Prevents duplicate names, phone numbers, and emails. / Evita nombres, teléfonos y correos duplicados.

- 💾 **SQLite Relational Persistence / Persistencia Relacional en SQLite:** Stores contacts in a local `agenda.db` database split into two tables (`Contactos_Personales` and `Contactos_Laborales`), using SQL queries (`UNION ALL`, `ORDER BY`, parameterized `WHERE`) as the single source of truth. / Almacena los contactos en una base de datos local `agenda.db` dividida en dos tablas (`Contactos_Personales` y `Contactos_Laborales`), usando consultas SQL (`UNION ALL`, `ORDER BY`, `WHERE` parametrizado) como única fuente de verdad.

- 🧵 **Transaction Safety / Seguridad Transaccional:** Uses explicit `commit()`, automatic rollback on failure, and a `finally` block to close the database connection cleanly. / Usa `commit()` explícito, rollback automático ante fallos y un bloque `finally` para cerrar la conexión a la base de datos de forma limpia.

- 🎂 **Birthday Reminder / Recordatorio de Cumpleaños:** Checks the database at startup and displays a reminder if any personal contact has a birthday today. / Consulta la base de datos al iniciar y muestra un aviso si algún contacto personal está de cumpleaños hoy.

- 📊 **CSV Export / Exportación a CSV:** Exports the full contact list to an Excel-compatible CSV file. / Exporta la lista completa de contactos a un archivo CSV compatible con Excel.

- 🧪 **Automated Testing / Testing Automatizado:** Robust test suite using `pytest` (46 tests passing, 90% coverage on core class module), including fixtures with `tmp_path`, mocking (`patch`), and teardown with `yield`. / Suite robusta de pruebas con `pytest` (46 tests pasando, 90% de cobertura en el módulo principal de clases), incluyendo fixtures con `tmp_path`, simulación con `patch` y limpieza con `yield`.

### 📜 What Changed / Qué Cambió

- 🚀 **v.5:** Migrated persistence layer from JSON to SQLite (`agenda.db`) with a two-table schema, SQL `UNION ALL` queries, parameterized statements, explicit transactions, and updated pytest suite (46 passed). / Migración de la capa de persistencia de JSON a SQLite (`agenda.db`) con esquema de dos tablas, consultas SQL `UNION ALL`, sentencias parametrizadas, transacciones explícitas y suite de pytest actualizada (46 passed).

- 🧪 **v.4:** Implemented a complete automated testing suite using Pytest, achieving >70% coverage. / Implementación de una suite de testing automatizado con Pytest, logrando >70% de cobertura.

- 🏗️ **v.3:** Refactored into an Object-Oriented architecture with data persistence and modular design. / Refactorizado a una arquitectura Orientada a Objetos con persistencia y diseño modular.

- ⚙️ **v.2:** Refactored from a single script into a program with functions. / Refactorizado de un script único a un programa con funciones.

- 🌱 **v.1:** Initial single-file script. / Script inicial de un solo archivo.

### 📂 Project Structure / Estructura del Proyecto

The code is modularized to separate concerns (UI, Logic, Data, and Tests) / El código está modularizado para separar responsabilidades (UI, Lógica, Datos y Tests):

```text
├── main.py              # Entry point / Punto de entrada
├── Clases.py            # Models & SQLite persistence / Modelos y persistencia SQLite
├── logica.py            # Application flows / Flujos de aplicación
├── menus.py             # Console menus / Menús de consola
├── utilidades.py        # Input validation & helpers / Validaciones y utilidades
├── agenda.db            # SQLite database (generated at runtime) / BD SQLite (generada al ejecutar)
└── test_*.py            # Pytest test suite / Suite de pruebas
```

### ⚙️ Requirements / Requisitos

- 🐍 Python 3.10 or higher (uses match statements) / Python 3.10 o superior (usa match).

- 📦 Standard library only for the app (sqlite3, csv, datetime) / Solo librería estándar para la app.

- 🧪 Testing: pytest and pytest-cov (install via pip install pytest pytest-cov).

### 🧠 What I Learned / Lo que Aprendí

- 🏗️ Object-Oriented Programming / POO: Classes, inheritance (super()), and polymorphism (isinstance). / Clases, herencia (super()) y polimorfismo (isinstance).

- 🗄️ SQLite & Relational Persistence / SQLite y Persistencia Relacional: Creating tables (CREATE TABLE IF NOT EXISTS), AUTOINCREMENT, UNIQUE / NOT NULL constraints, and understanding NULL vs empty strings. / Creación de tablas, AUTOINCREMENT, restricciones UNIQUE / NOT NULL y diferencia entre NULL y cadenas vacías.

- 🔍 SQL Queries & Data Retrieval / Consultas SQL y Recuperación de Datos: SELECT, INSERT, UPDATE, DELETE, COUNT(*), UNION ALL column-position alignment, ORDER BY, and using fetchone() vs fetchall() with sqlite3.Row. / SELECT, INSERT, UPDATE, DELETE, COUNT(*), alineación por posición en UNION ALL, ORDER BY y uso de fetchone() vs fetchall() con sqlite3.Row.

- 🛡️ Parameterized Queries / Consultas Parametrizadas: Using ? placeholders with tuples (value,) to prevent syntax errors and SQL injection. / Uso de marcadores ? con tuplas (value,) para evitar errores de sintaxis e inyección SQL.

- 🔄 List Serialization / Serialización de Listas: Converting lists to comma-separated strings for TEXT columns with ",".join() and reconstructing them with .split(","). / Conversión de listas a texto separado por comas para columnas TEXT con ",".join() y reconstrucción con .split(",").

- ⏱️ Dates in SQLite / Fechas en SQLite: Storing dates as ISO strings (%Y-%m-%d), formatting with strftime(), and parsing with strptime(). / Almacenar fechas como texto ISO (%Y-%m-%d), formatear con strftime() y parsear con strptime().

- 🧵 Transactions & Resource Management / Transacciones y Gestión de Recursos: Explicit commit(), rollback behavior, and using try / except / finally to guarantee connection closure. / commit() explícito, comportamiento de rollback y uso de try / except / finally para garantizar el cierre de la conexión.

- 🧪 Automated Testing (Pytest) / Testing Automatizado: Fixtures with tmp_path and monkeypatch, teardown using yield, mocking inputs with patch, and measuring branch coverage (pytest-cov). / Fixtures con tmp_path y monkeypatch, limpieza con yield, simulación de entradas con patch y medición de cobertura (pytest-cov).

### 🛠️ Known Limitations & Roadmap / Limitaciones Conocidas y Pendientes

- 🔑 Use id instead of nombre in UPDATE / DELETE: Currently rows are located by nombre; using the primary key id is safer against renames and ambiguity. / Actualmente las filas se localizan por nombre; usar la clave primaria id es más seguro ante cambios de nombre y ambigüedades.

- 🔗 Global Uniqueness Across Tables / Unicidad Global entre Tablas: UNIQUE applies per table, so the same name/phone/email could exist once in Contactos_Personales and once in Contactos_Laborales. Consider a parent Contactos table + foreign keys. / UNIQUE aplica por tabla, por lo que un mismo nombre/teléfono/correo podría existir en ambas tablas. Se recomienda una tabla padre Contactos con claves foráneas.

- 🏷️ Normalize Tags / Normalizar Etiquetas: Tags are stored as comma-separated TEXT. A dedicated Etiquetas table + junction table would allow atomic add/remove without read-modify-write. / Las etiquetas se guardan como TEXT separado por comas. Una tabla Etiquetas + tabla intermedia permitiría añadir/eliminar de forma atómica.

- 🧩 Encapsulation in logica.py / Encapsulación en logica.py: eliminar_etiquetas executes raw SQL directly; move it into an Agenda method to keep SQL isolated from UI logic. / eliminar_etiquetas ejecuta SQL directo; debe moverse a un método de Agenda para aislar el SQL de la lógica de UI.

- 💾 Safe Backups / Respaldos Seguros: Implement automated backups using Connection.backup() or VACUUM INTO instead of raw file copies. / Implementar respaldos automáticos con Connection.backup() o VACUUM INTO en lugar de copias de archivo directas.

- ✅ Stricter Input Validation / Validación de Entrada Más Estricta: Reject empty names in pedir_nombre() and prevent commas inside tags to avoid breaking split(","). / Rechazar nombres vacíos en pedir_nombre() y evitar comas en etiquetas para no romper split(",").

- 📐 Schema Consistency / Consistencia del Esquema: Standardize SQLite column types (TEXT instead of TXT) and align NOT NULL constraints with optional UI fields (e.g., correo_electronico). / Estandarizar tipos SQLite (TEXT en vez de TXT) y alinear 
NOT NULL  con campos opcionales de la UI (ej. correo_electronico).

- 📈 Expand Coverage in UI/Logic / Ampliar Cobertura en UI/Lógica: Increase test coverage for logica.py and utilidades.py by separating pure business logic from input() calls. / Aumentar la cobertura en logica.py y utilidades.py separando la lógica pura de las llamadas a input().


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