import csv
import json
import shutil
import sqlite3
from datetime import date, datetime

from utilidades import (
    formatear_numero_de_telefono,
    pedir_etiqueta,
    pedir_fecha_cumple,
)


class Contacto:
    def __init__(self, nombre, telefono, correo_electronico):
        self.nombre = nombre
        self.telefono = telefono
        self.correo_electronico = correo_electronico
        self.etiquetas = []

    def __str__(self):
        return f"Nombre: {self.nombre} Teléfono: {self.telefono} Dirección de correo electrónica: {self.correo_electronico}"

    def devolver_tipo(self):
        tipo = self.__class__.__name__
        return tipo

    def añadir_etiqueta(self, etiqueta):
        self.etiquetas.append(etiqueta)
        return True


class ContactoPersonal(Contacto):
    def __init__(self, nombre, telefono, correo_electronico, cumpleaños, parentesco):
        super().__init__(nombre, telefono, correo_electronico)

        self.cumpleaños = cumpleaños
        self.parentesco = parentesco

    def __str__(self):
        cumpleaños_formateado = self.cumpleaños.strftime("%d/%m")
        etiquetas_formateadas = (
            ", ".join(self.etiquetas) if self.etiquetas else "Ninguna"
        )
        return f"Nombre: {self.nombre}. Teléfono: {self.telefono}. Dirección de correo electrónica: {self.correo_electronico}. Fecha de cumpleaños: {cumpleaños_formateado}. Parentesco: {self.parentesco}. Etiquetas: {etiquetas_formateadas}"

    def es_el_cumple(self):
        hoy = date.today()
        return hoy.day == self.cumpleaños.day and hoy.month == self.cumpleaños.month


class ContactoLaboral(Contacto):
    def __init__(self, nombre, telefono, correo_electronico, empresa, cargo):
        super().__init__(nombre, telefono, correo_electronico)
        self.empresa = empresa
        self.cargo = cargo

    def __str__(self):
        etiquetas_formateadas = (
            ", ".join(self.etiquetas) if self.etiquetas else "Ninguna"
        )
        return f"Nombre: {self.nombre}. Teléfono: {self.telefono}. Dirección de correo electrónica: {self.correo_electronico}. Empresa: {self.empresa}. Cargo: {self.cargo}. Etiquetas: {etiquetas_formateadas}"


class Agenda:
    def __init__(self):
        self.conexion = sqlite3.connect("agenda.db")
        self.conexion.row_factory = sqlite3.Row
        self.cursor = self.conexion.cursor()
        self.crear_tabla_personal()
        self.crear_tabla_laboral()

    def crear_tabla_personal(self):
        self.cursor.execute("""
                            CREATE TABLE IF NOT EXISTS Contactos_Personales(
                                id INTEGER PRIMARY KEY AUTOINCREMENT,
                                nombre TXT UNIQUE NOT NULL,
                                telefono TXT UNIQUE NOT NULL,
                                correo_electronico TXT UNIQUE NOT NULL,
                                cumpleaños TXT NOT NULL,
                                parentesco TXT,
                                etiquetas TXT
                            )
                            """)

    def crear_tabla_laboral(self):
        self.cursor.execute("""
                                CREATE TABLE IF NOT EXISTS Contactos_Laborales(
                                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                                    nombre TXT UNIQUE NOT NULL,
                                    telefono TXT UNIQUE NOT NULL,
                                    correo_electronico TXT UNIQUE NOT NULL,
                                    empresa TXT,
                                    cargo TXT,
                                    etiquetas TXT
                                )
                                """)

    def guardar_en_db(self, contacto):
        tipo = contacto.devolver_tipo()
        nombre = contacto.nombre
        telefono = contacto.telefono
        correo_electronico = contacto.correo_electronico
        etiquetas = ",".join(contacto.etiquetas)
        if tipo == "ContactoPersonal":
            parentesco = contacto.parentesco
            cumpleaños = str(contacto.cumpleaños)
            self.cursor.execute(
                """
                                INSERT INTO Contactos_Personales(
                                nombre, 
                                telefono,
                                correo_electronico, 
                                parentesco, 
                                cumpleaños,
                                etiquetas
                                ) VALUES (?,?,?,?,?,?) 
                                            """,
                (
                    nombre,
                    telefono,
                    correo_electronico,
                    parentesco,
                    cumpleaños,
                    etiquetas,
                ),
            )

        elif tipo == "ContactoLaboral":
            cargo = contacto.cargo
            empresa = contacto.empresa
            self.cursor.execute(
                """
                        INSERT INTO Contactos_Laborales(
                        nombre, 
                        telefono,
                        correo_electronico, 
                        empresa,
                        cargo,
                        etiquetas
                        ) VALUES (?,?,?,?,?,?) 
                                    """,
                (
                    nombre,
                    telefono,
                    correo_electronico,
                    empresa,
                    cargo,
                    etiquetas,
                ),
            )
        self.conexion.commit()
        return True

    def comprobar_si_un_contacto_existe(self, nombre):
        contactos = self.descargar_todos_los_datos()
        for c in contactos:
            if c.nombre == nombre:
                return c

    def comprobar_nombre(self, nombre, contactos):
        return bool(any(nombre == contacto.nombre for contacto in contactos))

    def comprobar_telefono(self, telefono, contactos):
        return bool(any(telefono == contacto.telefono for contacto in contactos))

    def comprobar_correo(self, correo, contactos):
        return bool(
            any(correo == contacto.correo_electronico for contacto in contactos)
        )

    def agregar_contacto(self, contacto: Contacto, retorno):
        if retorno:
            etiqueta = pedir_etiqueta()
            contacto.añadir_etiqueta(etiqueta)

    def añadir_etiqueta(self, nombre, etiqueta, contactos):
        for c in contactos:
            if c.nombre == nombre:
                etiquetas = c.etiquetas
                if isinstance(c, ContactoPersonal):
                    tabla = "Contactos_Personales"
                else:
                    tabla = "Contactos_Laborales"
                etiquetas_actualizadas = etiquetas + [etiqueta]
                etiquetas_a_guardar = (",").join(etiquetas_actualizadas)
                self.cursor.execute(
                    f"UPDATE {tabla} SET etiquetas = ? WHERE nombre = ?",
                    (etiquetas_a_guardar, nombre),
                )
                self.conexion.commit()
                c.etiquetas.append(etiqueta)
                return True
        return False

    def comprobar_si_un_contacto_tiene_etiqueta_en_especifico(
        self, nombre, etiqueta, contactos
    ):
        for contacto in contactos:
            if contacto.nombre == nombre and etiqueta in contacto.etiquetas:
                return True
        return False

    def buscar_contacto_por_nombre(self, nombre):
        for contacto in self.lista_de_contactos:
            if contacto.nombre == nombre:
                return contacto
        return None

    def buscar_contacto_por_numero(self, telefono):
        if len(telefono) == 8:
            telefono_formateado = f"+53 {telefono[:1]}-{telefono[1:4]}-{telefono[4:]}"
        else:
            telefono_formateado = telefono
        contactos = self.descargar_todos_los_datos()
        for contacto in contactos:
            if contacto.telefono == telefono_formateado:
                return contacto
        return None

    def buscar_contactos_por_etiqueta(self, etiqueta):
        lista_con_etiquetas = []
        contactos = self.descargar_todos_los_datos()
        for contacto in contactos:
            if etiqueta in contacto.etiquetas:
                lista_con_etiquetas.append(contacto)
        lista_con_etiquetas.sort(key=lambda x: x.nombre)
        return lista_con_etiquetas if lista_con_etiquetas else None

    def eliminar_contactos(self, retorno):
        if retorno:
            self.cursor.execute("DELETE FROM Contactos_Personales")
            self.cursor.execute("DELETE FROM Contactos_Laborales")
            self.conexion.commit()
            return True
        return False

    def eliminar_contactos_por_nombre(self, contacto, retorno):
        if retorno:
            if isinstance(contacto, ContactoPersonal):
                tabla = "Contactos_Personales"
            else:
                tabla = "Contactos_Laborales"
            self.cursor.execute(
                f"DELETE FROM {tabla} WHERE nombre = ?", (contacto.nombre,)
            )
            self.conexion.commit()
            return True
        return False

    def modificar_nombre(self, contacto, nuevo_nombre, contactos):
        repetido = self.comprobar_nombre(nuevo_nombre, contactos)
        if not repetido:
            nombre_actual = contacto.nombre
            if isinstance(contacto, ContactoPersonal):
                tabla = "Contactos_Personales"
            else:
                tabla = "Contactos_Laborales"

            self.cursor.execute(
                f"UPDATE {tabla} SET nombre = ? WHERE nombre = ?",
                (nuevo_nombre, nombre_actual),
            )
            contacto.nombre = nuevo_nombre
            self.conexion.commit()
            return True
        return False

    def modificar_telefono(self, contacto, nuevo_numero, contactos):
        nuevo_numero_formateado = formatear_numero_de_telefono(nuevo_numero)
        repetido = self.comprobar_telefono(nuevo_numero_formateado, contactos)
        if not repetido:
            if isinstance(contacto, ContactoPersonal):
                tabla = "Contactos_Personales"
            else:
                tabla = "Contactos_Laborales"
            self.cursor.execute(
                f"UPDATE {tabla} SET telefono = ? WHERE nombre = ?",
                (nuevo_numero_formateado, contacto.nombre),
            )
            contacto.telefono = nuevo_numero_formateado
            self.conexion.commit()
            return True
        return False

    def modificar_correo_electronico(self, contacto, nuevo_email, contactos):
        repetido = self.comprobar_correo(nuevo_email, contactos)
        if not repetido:
            if isinstance(contacto, ContactoPersonal):
                tabla = "Contactos_Personales"
            else:
                tabla = "Contactos_Laborales"
            self.cursor.execute(
                f"UPDATE {tabla} SET correo_electronico = ? WHERE nombre = ?",
                (nuevo_email, contacto.nombre),
            )
            self.conexion.commit()
            contacto.correo_electronico = nuevo_email
            return True
        return False

    def modificar_fecha_de_cumpleaños(self, nombre, contactos):
        for contacto in contactos:
            if isinstance(contacto, ContactoPersonal) and contacto.nombre == nombre:
                nuevo_fecha_de_cumpleaños = pedir_fecha_cumple()
                self.cursor.execute(
                    "UPDATE Contactos_Personales SET cumpleaños = ? WHERE nombre = ?",
                    (nuevo_fecha_de_cumpleaños, contacto.nombre),
                )
                self.conexion.commit()
                contacto.cumpleaños = nuevo_fecha_de_cumpleaños
                return True
            return False

    def mostrar_agenda(self):
        print("\nLa lista de contactos es la siguiente: \n")
        ordenados = self.descargar_todos_los_datos()
        for i, contacto in enumerate(ordenados, start=1):
            print(f"\n{i}. {contacto}")

    def mostrar_contactos_laborales(self):
        if self.hay_datos_en_la_bd_laboral():
            contactos = self.descargar_contacto_laboral()
            print("\nLista de contactos laborales: ")
            for i, contacto in enumerate(contactos, start=1):
                print(f"\n{i}. {contacto}")
        else:
            print("\nNo se encontraron contactos laborales")

    def mostrar_contactos_personales(self):
        if self.hay_datos_en_la_bd_personal():
            contactos = self.descargar_contacto_personal()
            print("\nLista de contactos familiares: ")
            for i, contacto in enumerate(contactos, start=1):
                print(f"\n{i}. {contacto}")
        else:
            print("\nNo se encontraron contactos familiares")

    def mostrar_etiquetas_de_un_contacto(self, nombre, contactos):
        for contacto in contactos:
            if contacto.nombre == nombre:
                etiquetas = contacto.etiquetas
                for i, est in enumerate(etiquetas, start=1):
                    print(f"{i}. {est}")
                return etiquetas, len(etiquetas), contacto

    def comprobar_si_un_contacto_tiene_etiquetas(self, nombre, contactos):
        for contacto in contactos:
            if contacto.nombre == nombre and contacto.etiquetas:
                etiquetas = contacto.etiquetas
                return etiquetas

    def exportar_csv(self):
        try:
            contactos = self.descargar_todos_los_datos()
            with open(
                "Agenda de contactos.csv", "w", encoding="utf-8-sig", newline=""
            ) as archivo:
                columnas = [
                    "Nombre",
                    "Número de teléfono",
                    "Dirección de correo electrónico",
                    "Empresa",
                    "Cargo",
                    "Cumpleaños",
                    "Parentesco",
                    "Etiquetas",
                ]
                escritor = csv.DictWriter(archivo, fieldnames=columnas)
                escritor.writeheader()
                for contacto in contactos:
                    etiquetas_texto = ", ".join(contacto.etiquetas)
                    if isinstance(contacto, ContactoLaboral):
                        cumpleaños = "-"
                        parentesco = "-"
                    else:
                        cumpleaños = contacto.cumpleaños.strftime("%d/%m")
                        parentesco = contacto.parentesco

                    if isinstance(contacto, ContactoPersonal):
                        empresa = "-"
                        cargo = "-"
                    else:
                        empresa = contacto.empresa
                        cargo = contacto.cargo
                    escritor.writerow(
                        {
                            "Nombre": contacto.nombre,
                            "Número de teléfono": contacto.telefono,
                            "Dirección de correo electrónico": contacto.correo_electronico,
                            "Empresa": empresa,
                            "Cargo": cargo,
                            "Cumpleaños": cumpleaños,
                            "Parentesco": parentesco,
                            "Etiquetas": etiquetas_texto,
                        }
                    )
                return True
        except PermissionError:
            return False

    def descargar_todos_los_datos(self):
        self.cursor.execute("""
                            SELECT 'ContactoPersonal' AS tipo_origen,
                            nombre, telefono, correo_electronico, cumpleaños, parentesco, 
                            etiquetas, NULL AS empresa, NULL AS cargo
                            FROM Contactos_Personales
                            
                            UNION ALL
                            
                            SELECT 'ContactoLaboral' AS tipo_origen,
                            nombre, telefono, correo_electronico, NULL AS cumpleaños,
                            NULL AS parentesco, etiquetas, empresa, cargo
                            FROM Contactos_Laborales
                            
                            ORDER BY nombre ASC """)

        filas = self.cursor.fetchall()
        return [self.reconstruir_contactos(fila) for fila in filas]

    def reconstruir_contactos(self, fila):
        etiquetas = fila["etiquetas"].split(",") if fila["etiquetas"] else []

        if fila["tipo_origen"] == "ContactoPersonal":
            fecha_valida = datetime.strptime(fila["cumpleaños"], "%Y-%m-%d").date()
            contacto = ContactoPersonal(
                fila["nombre"],
                fila["telefono"],
                fila["correo_electronico"],
                fecha_valida,
                fila["parentesco"],
            )
        else:
            contacto = ContactoLaboral(
                fila["nombre"],
                fila["telefono"],
                fila["correo_electronico"],
                fila["empresa"],
                fila["cargo"],
            )
        contacto.etiquetas = etiquetas
        return contacto

    def descargar_contacto_laboral(self):
        contactos_laborales = []
        self.cursor.execute("SELECT * FROM Contactos_Laborales ORDER BY nombre ASC")
        filas = self.cursor.fetchall()
        for fila in filas:
            etiquetas = fila["etiquetas"].split(",") if fila["etiquetas"] else []
            nuevo_contacto_laboral = ContactoLaboral(
                fila["nombre"],
                fila["telefono"],
                fila["correo_electronico"],
                fila["empresa"],
                fila["cargo"],
            )
            nuevo_contacto_laboral.etiquetas = etiquetas
            contactos_laborales.append(nuevo_contacto_laboral)
        return contactos_laborales

    def descargar_contacto_personal(self):
        contactos_personales = []
        self.cursor.execute("SELECT * FROM Contactos_Personales ORDER BY nombre ASC")
        filas = self.cursor.fetchall()
        for fila in filas:
            etiquetas = fila["etiquetas"].split(",") if fila["etiquetas"] else []
            cumple = datetime.strptime(fila["cumpleaños"], "%Y-%m-%d").date()
            nuevo_contacto_personal = ContactoPersonal(
                fila["nombre"],
                fila["telefono"],
                fila["correo_electronico"],
                cumple,
                fila["parentesco"],
            )
            nuevo_contacto_personal.etiquetas = etiquetas
            contactos_personales.append(nuevo_contacto_personal)
        return contactos_personales

    def descargar_datos(self):
        lista_reconstituida = []
        try:
            lista_reconstituida = self.descargar_contacto_personal(lista_reconstituida)
            lista_reconstituida = self.descargar_contacto_laboral(lista_reconstituida)
            return lista_reconstituida

        except (KeyError, TypeError, ValueError):
            shutil.copy("Agenda.db", "Datos.back")
            print(
                "\nLos datos están corruptos. Se guardó una copia de seguridad en Datos.back"
            )
            return []

        except FileNotFoundError:
            print("\nNo existen datos previos. Se creará una nueva base de datos")
            return []

    def hay_datos_en_la_bd(self):
        self.cursor.execute("SELECT COUNT(*) FROM Contactos_Personales")
        personales = self.cursor.fetchone()[0]
        self.cursor.execute("SELECT COUNT(*) FROM Contactos_Laborales")
        laborales = self.cursor.fetchone()[0]
        return personales + laborales > 0

    def hay_datos_en_la_bd_personal(self):
        self.cursor.execute("SELECT COUNT(*) FROM Contactos_Personales")
        personales = self.cursor.fetchone()[0]
        return personales > 0

    def hay_datos_en_la_bd_laboral(self):
        self.cursor.execute("SELECT COUNT(*) FROM Contactos_Laborales")
        laborales = self.cursor.fetchone()[0]
        return laborales > 0

    def revisar_cumpleaños(self):
        lista_de_cumpleañeros = []
        self.cursor.execute("SELECT nombre, cumpleaños FROM Contactos_Personales")
        filas = self.cursor.fetchall()
        hoy = date.today()
        for fila in filas:
            if fila["cumpleaños"] == hoy:
                lista_de_cumpleañeros.append(fila["nombre"])
                print("\nHoy es el cumpleaños de: ")
                for i, nombre in enumerate(lista_de_cumpleañeros, start=1):
                    print(f"{i}. {nombre}")
                    print("Envíale(s) felicidades !!")
