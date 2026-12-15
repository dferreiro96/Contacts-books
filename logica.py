from datetime import datetime
from clases import Agenda, ContactoLaboral, ContactoPersonal
from menus import (
    menu_añadir_etiquetas,
    menu_editar_etiquetas,
    menu_editar_por,
    menu_filtar_contactos,
    menu_mostrar_tipo_de_contacto,
    menu_tipo_de_contacto,
)
from utilidades import (
    confirmacion_borrar_contactos,
    formatear_numero_de_telefono,
    pedir_cargo,
    pedir_correo_electronico,
    pedir_empresa,
    pedir_etiqueta,
    pedir_fecha_cumple,
    pedir_nombre,
    pedir_opcion,
    pedir_opcion_añadir_etiqueta,
    pedir_parentesco,
    pedir_telefono,
)


def editar_etiquetas(mi_agenda: Agenda, nombre):
    etiqueta = pedir_etiqueta()
    resultado = mi_agenda.comprobar_si_un_contacto_tiene_etiqueta_en_especifico(
        nombre, etiqueta
    )
    if resultado:
        print("\nEl contacto ya tiene esa etiqueta")
        return
    etiqueta_a_añadir = mi_agenda.añadir_etiqueta(nombre, etiqueta)
    if etiqueta_a_añadir:
        print(f"\nSe ha añadido la etiqueta al contacto {nombre}")
        print("\nEtiquetas del contacto\n")
        mi_agenda.mostrar_etiquetas_de_un_contacto(nombre)
    else:
        print("\nContacto no existe")


def tiene_etiquetas(mi_agenda: Agenda, nombre):
    print(f"\nEtiquetas actuales de {nombre}\n")
    etiquetas = mi_agenda.mostrar_etiquetas_de_un_contacto(nombre)
    if etiquetas is not None:
        menu_editar_etiquetas()
        opcion = pedir_opcion([1, 2])
        if opcion == 1:
            editar_etiquetas(mi_agenda, nombre)
        else:
            eliminar_etiquetas(mi_agenda, nombre)


def no_tiene_etiquetas(mi_agenda: Agenda, nombre):
    print(f"\n{nombre} no tiene etiquetas actualmente.")
    menu_añadir_etiquetas()
    opcion = pedir_opcion([1])
    if opcion == 1:
        etiqueta = pedir_etiqueta()
        etiqueta_a_añadir = mi_agenda.añadir_etiqueta(nombre, etiqueta)
        if etiqueta_a_añadir:
            print(f"\nSe ha añadido la etiqueta al contacto {nombre}")
            print("\nEtiquetas del contacto\n")
            mi_agenda.mostrar_etiquetas_de_un_contacto(nombre)


def eliminar_etiquetas(mi_agenda: Agenda, nombre):
    print("\nSeleccione la etiqueta a eliminar\n")
    lista, cantidad_de_etiquetas = mi_agenda.mostrar_etiquetas_de_un_contacto(nombre)
    opcion = pedir_opcion(range(1, cantidad_de_etiquetas + 1))
    eliminado = lista.pop(opcion - 1)
    mi_agenda.guardar_json()
    print(f"\nHa eliminado la etiqueta '{eliminado}' del contacto {nombre}")
    print(f"\nEtiquetas actuales de {nombre}\n")
    mi_agenda.mostrar_etiquetas_de_un_contacto(nombre)


def modificar_fecha_de_cumpleaños(mi_agenda: Agenda, nombre):
    nueva_fecha_de_cumpleaños = mi_agenda.modificar_fecha_de_cumpleaños(nombre)
    if nueva_fecha_de_cumpleaños:
        print("\nHa cambiado la fecha de cumpleaños correctamente.")

    else:
        print("\nNo se le puede añadir fecha de cumpleaños a ese tipo de contacto")


def modificar_generica(funcion, mensaje, mensaje2):
    if funcion:
        print(f"\nHa editado {mensaje} correctamente.")
    else:
        print(f"\nYa existe un contacto con {mensaje2}")


def modificar_etiquetas(mi_agenda: Agenda, nombre):
    tiene_etiqueta = mi_agenda.comprobar_si_un_contacto_tiene_etiquetas(nombre)
    if tiene_etiqueta is not None:
        tiene_etiquetas(mi_agenda, nombre)
        return True
    no_tiene_etiquetas(mi_agenda, nombre)
    return False


def gestionar_edicion_de_contactos(mi_agenda: Agenda):
    nombre = pedir_nombre()
    contacto = mi_agenda.buscar_contacto_por_nombre(nombre)
    if contacto is not None:
        menu_editar_por()
        opcion = pedir_opcion([1, 2, 3, 4, 5, 6])
        match opcion:
            case 1:
                nuevo_nombre = pedir_nombre()
                modificar_generica(
                    mi_agenda.modificar_nombre(contacto, nuevo_nombre),
                    "el nombre del contacto",
                    "ese nombre",
                )
                return True
            case 2:
                nuevo_numero = pedir_telefono()
                modificar_generica(
                    mi_agenda.modificar_telefono(contacto, nuevo_numero),
                    "el número de teléfono",
                    "ese número de teléfono",
                )
                return True
            case 3:
                nuevo_email = pedir_correo_electronico()
                modificar_generica(
                    mi_agenda.modificar_correo_electronico(contacto, nuevo_email),
                    "la dirección de correo electrónica",
                    "esa dirección de correo electrónica",
                )
                return True
            case 4:
                modificar_fecha_de_cumpleaños(mi_agenda, nombre)
                return True
            case 5:
                modificar_etiquetas(mi_agenda, nombre)
            case 6:
                return
    else:
        print("\nContacto no existe")
        return False


def gestionar_busqueda_de_contactos(mi_agenda: Agenda):
    if not mi_agenda.lista_de_contactos:
        print("\nAún no ha guardado ningún contacto")
    else:
        menu_filtar_contactos()
        opcion = pedir_opcion([1, 2, 3, 4])
        if opcion == 1:
            opcion_1_busqueda_de_contactos_por_nombre(mi_agenda)
        elif opcion == 2:
            buscar_contacto_por_numero(mi_agenda)
        elif opcion == 3:
            opcion_3_busqueda_de_contactos_por_etiquetas(mi_agenda)
        else:
            return


def opcion_1_busqueda_de_contactos_por_nombre(mi_agenda: Agenda):
    nombre = pedir_nombre()
    contacto = mi_agenda.comprobar_si_un_contacto_existe(nombre)
    if contacto:
        print(contacto)
    else:
        print("\nEl contacto no existe")


def buscar_contacto_por_numero(mi_agenda: Agenda):
    numero = pedir_telefono()
    contacto_buscado = mi_agenda.buscar_contacto_por_numero(numero)
    if contacto_buscado:
        print(contacto_buscado)
    else:
        print("\nContacto no existe")


def opcion_3_busqueda_de_contactos_por_etiquetas(mi_agenda: Agenda):
    etiqueta = pedir_etiqueta()
    lista_de_contactos_con_la_etiqueta = mi_agenda.buscar_contactos_por_etiqueta(
        etiqueta
    )
    if lista_de_contactos_con_la_etiqueta:
        for i, contacto in enumerate(lista_de_contactos_con_la_etiqueta, start=1):
            print(f"\n{i}. {contacto}")
    else:
        print("\nNo se encuentran contactos con esa etiqueta")


def gestionar_mostrar_contactos(mi_agenda: Agenda):
    if not mi_agenda.lista_de_contactos:
        print("\nAún no ha guardado ningún contacto")
    else:
        menu_mostrar_tipo_de_contacto()
        opcion = pedir_opcion([1, 2, 3, 4])

        if opcion == 1:
            mi_agenda.mostrar_agenda()
        elif opcion == 2:
            mi_agenda.mostrar_contactos_personales()
        elif opcion == 3:
            mi_agenda.mostrar_contactos_laborales()
        else:
            return


def devolver_nombre(mi_agenda):
    nombre = pedir_nombre()
    comprobar_nombre_repetido = mi_agenda.comprobar_nombre(nombre)
    if comprobar_nombre_repetido:
        print("\nYa existe un contacto con ese nombre")
        return None
    return nombre


def devolver_telefono(mi_agenda):
    telefono = pedir_telefono()
    telefono_format = formatear_numero_de_telefono(telefono)
    comprobar_telefono_repetido = mi_agenda.comprobar_telefono(telefono_format)
    if comprobar_telefono_repetido:
        print("\nYa existe un contacto con ese número de teléfono")
        return None
    return telefono_format


def opcion_1(mi_agenda):
    nombre = devolver_nombre(mi_agenda)
    if nombre == None:
        return False
    telefono = devolver_telefono(mi_agenda)
    if telefono == None:
        return False
    contacto = pedir_datos_del_contacto_familiar(nombre, telefono)
    mi_agenda.lista_de_contactos.append(contacto)
    retorno = pedir_opcion_añadir_etiqueta()
    mi_agenda.agregar_contacto(contacto, retorno)
    mi_agenda.guardar_en_db(contacto)
    print(f"\nContacto {contacto.nombre} agregado correctamente")
    return True


def opcion_2(mi_agenda):
    nombre = devolver_nombre(mi_agenda)
    if nombre == None:
        return False
    telefono = devolver_telefono(mi_agenda)
    if telefono == None:
        return False
    contacto = pedir_datos_del_contacto_laboral(nombre, telefono)
    mi_agenda.lista_de_contactos.append(contacto)
    retorno = pedir_opcion_añadir_etiqueta()
    mi_agenda.agregar_contacto(contacto, retorno)
    mi_agenda.guardar_en_db(contacto)
    print(f"\nContacto {contacto.nombre} agregado correctamente")
    return True


def gestionar_agregar_contactos(mi_agenda: Agenda):
    menu_tipo_de_contacto()
    opcion = pedir_opcion([1, 2, 3])
    if opcion == 1:
        opcion_1(mi_agenda)
    elif opcion == 2:
        opcion_2(mi_agenda)
    else:
        return


def gestionar_eliminar_contacto(mi_agenda: Agenda):
    if not mi_agenda.lista_de_contactos:
        print("\nAún no ha guardado ningún contacto")
    else:
        nombre = pedir_nombre()
        contacto = mi_agenda.comprobar_si_un_contacto_existe(nombre)
        if contacto is not None:
            retorno = confirmacion_borrar_contactos(
                "\n¿Está seguro que desea eliminar el contacto (s/n)?: "
            )
            eliminado = mi_agenda.eliminar_contactos_por_nombre(contacto, retorno)
            if eliminado:
                print(f"\nSe ha eliminado el contacto {contacto.nombre}")
                return
            else:
                print("\nRegresando al menú principal")
                return
        print("\nContacto no existe")


def gestionar_eliminar_todos_los_contactos(mi_agenda: Agenda):
    if not mi_agenda.lista_de_contactos:
        print("\nAún no ha guardado ningún contacto")
    else:
        retorno = confirmacion_borrar_contactos(
            "\n¿Está seguro que desea eliminar TODOS los contactos (s/n)?: "
        )
        eliminado = mi_agenda.eliminar_contactos(retorno)
        if eliminado:
            print("\nSe han eliminado todos los contactos")
        else:
            print("\nRegresando al menú principal")


def gestionar_exportacion_a_csv(mi_agenda: Agenda):
    if not mi_agenda.lista_de_contactos:
        print("\nAún no ha guardado ningún contacto")
    else:
        exportado = mi_agenda.exportar_csv()
        if exportado:
            print(
                "\nSe han exportado los datos correctamente al archivo llamado 'Agenda de contactos.csv'"
            )
        else:
            print("\nOtro programa tiene abierto el archivo .csv, ciérrelo primero.")


def pedir_datos_del_contacto_familiar(nombre, telefono):
    parentesco = pedir_parentesco()
    cumpleaños = pedir_fecha_cumple()
    correo = pedir_correo_electronico()
    mi_contacto_familiar = ContactoPersonal(
        nombre, telefono, correo, cumpleaños, parentesco
    )
    return mi_contacto_familiar


def pedir_datos_del_contacto_laboral(nombre, telefono):
    empresa = pedir_empresa()
    cargo = pedir_cargo()
    correo = pedir_correo_electronico()
    mi_contacto_laboral = ContactoLaboral(
        nombre, telefono, correo, empresa, cargo
    )
    return mi_contacto_laboral


def descargar_contacto_personal(mi_agenda, lista_reconstituida):
    mi_agenda.cursor.execute("SELECT * FROM Contactos_Personales")
    filas = mi_agenda.cursor.fetchall()
    for fila in filas:
        nombre = fila["nombre"]
        telefono = fila["telefono"]
        correo = fila["correo_electronico"]
        cumpleaños = fila["cumpleaños"]
        parentesco = fila["parentesco"]
        etiquetas = fila["etiquetas"] if fila["etiquetas"] else []
        fecha_del_cumpleaños = datetime.strptime(
            cumpleaños + "/2000", "%d/%m/%Y"
        ).date()
        nuevo_contacto_personal = ContactoPersonal(
            nombre, telefono, correo, fecha_del_cumpleaños, parentesco
        )
        nuevo_contacto_personal.etiquetas = etiquetas
        lista_reconstituida.append(nuevo_contacto_personal)
        return lista_reconstituida

def descargar_contacto_laboral(mi_agenda, lista_reconstituida):
    mi_agenda.cursor.execute("SELECT * FROM Contactos_Laborales")
    filas = mi_agenda.cursor.fetchall()
    for fila in filas:
        nombre = fila["nombre"]
        telefono = fila["telefono"]
        correo = fila["correo_electronico"]
        empresa = fila["empresa"]
        cargo = fila["cargo"]
        etiquetas = fila["etiquetas"] if fila["etiquetas"] else []
        nuevo_contacto_laboral = ContactoLaboral(
            nombre, telefono, correo, empresa, cargo
        )
        nuevo_contacto_laboral.etiquetas = etiquetas
        lista_reconstituida.append(nuevo_contacto_laboral)
        return lista_reconstituida