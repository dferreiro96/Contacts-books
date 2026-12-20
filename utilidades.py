from datetime import datetime


def pedir_nombre():
    while True:
        nombre = input("\nNombre del contacto: ").title().strip()
        if nombre:
            return nombre
        print("\nEl nombre no puede estar vacío")


def pedir_etiqueta():
    return input("\nEtiqueta para el contacto: ").strip()


def pedir_empresa():
    return input("\nNombre de la empresa: ").strip()


def pedir_cargo():
    return input("\nCargo que ocupa: ").strip()


def pedir_telefono():
    while True:
        teléfono = (
            input("\nIntroduzca el número telefónico: ")
            .strip()
            .replace(" ", "")
            .replace("-", "")
        )
        if not teléfono.isdigit():
            print("\nSolo números")
            continue
        return str(teléfono)


def pedir_correo_electronico():
    while True:
        email = input("\nDirección de correo electrónico: ")
        if "@" in email and "." in email.split("@")[-1]:
            return email
        else:
            print(
                "\nDirección de correo no válida. Debe contener '@' y un dominio válido."
            )


def pedir_fecha_cumple():
    while True:
        fecha_str = input("\nIntroduce la fecha de cumpleaños del contacto (DD/MM): ")
        try:
            fecha_valida = datetime.strptime(fecha_str + "/2000", "%d/%m/%Y").date()
            return fecha_valida
        except ValueError:
            print(
                "\nError: Fecha no válida. Asegúrate de usar el formato DD/MM y que la fecha exista."
            )


def pedir_parentesco():
    while True:
        parentesco = input("\nParentesco del contacto: ").strip()
        solo_letras = parentesco.replace(" ", "").isalpha()
        if solo_letras:
            return parentesco
        else:
            print("\nNo puede introducir números o caracteres especiales aquí\n")


def pedir_opcion_añadir_etiqueta():
    while True:
        añadir_etiqueta = (
            input("\nDesea añadir una etiqueta al contacto (s/n)?: ").lower().strip()
        )
        if añadir_etiqueta in ("s", "si", "sí"):
            return True
        elif añadir_etiqueta in ("no", "n"):
            return False
        else:
            print("\nOpción inválida")


def pedir_opcion(opciones):
    while True:
        try:
            opcion = int(input("\nOpción: "))
            if opcion in opciones:
                return opcion
            else:
                print("\nOpción no válida")
        except ValueError:
            print("\nIntroduza un número válido")


def formatear_numero_de_telefono(telefono):
    if len(telefono) == 8:
        return f"+53 {telefono[:1]}-{telefono[1:4]}-{telefono[4:]}"
    else:
        return telefono


def confirmacion_borrar_contactos(mensaje):
    while True:
        seguro = input(mensaje).strip().lower()
        if seguro in ("s", "si", "sí"):
            return True
        elif seguro in ("n", "no"):
            return False
        else:
            print("\nNo válido")
