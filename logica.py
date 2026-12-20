from Clases import Agenda, ContactoLaboral, ContactoPersonal
from menus import (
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


def editar_etiquetas(mi_agenda: Agenda, nombre, contactos):
    etiqueta = pedir_etiqueta()
    resultado = mi_agenda.comprobar_si_un_contacto_tiene_etiqueta_en_especifico(
        nombre, etiqueta, contactos
    )
    if resultado:
        print("\nEl contacto ya tiene esa etiqueta")
        return
    etiqueta_a_añadir = mi_agenda.añadir_etiqueta(nombre, etiqueta, contactos)
    if etiqueta_a_añadir:
        print(f"\nSe ha añadido la etiqueta al contacto {nombre}")
        print("\nEtiquetas del contacto\n")
        mi_agenda.mostrar_etiquetas_de_un_contacto(nombre, contactos)
    else:
        print("\nContacto no existe")


def tiene_etiquetas(mi_agenda: Agenda, nombre, contactos):
    print(f"\nEtiquetas actuales de {nombre}\n")
    etiquetas = mi_agenda.mostrar_etiquetas_de_un_contacto(nombre, contactos)
    if etiquetas is not None:
        menu_editar_etiquetas()
        opcion = pedir_opcion([1, 2])
        if opcion == 1:
            editar_etiquetas(mi_agenda, nombre, contactos)
        else:
            eliminar_etiquetas(mi_agenda, nombre, contactos)


def no_tiene_etiquetas(mi_agenda: Agenda, nombre, contactos):
    print(f"\n{nombre} no tiene etiquetas actualmente.")
    etiqueta = pedir_etiqueta()
    etiqueta_a_añadir = mi_agenda.añadir_etiqueta(nombre, etiqueta, contactos)
    if etiqueta_a_añadir:
        print(f"\nSe ha añadido la etiqueta al contacto {nombre}")
        print("\nEtiquetas del contacto\n")
        mi_agenda.mostrar_etiquetas_de_un_contacto(nombre, contactos)


def eliminar_etiquetas(mi_agenda: Agenda, nombre, contactos):
    print("\nSeleccione la etiqueta a eliminar\n")
    lista, cantidad_de_etiquetas, c = mi_agenda.mostrar_etiquetas_de_un_contacto(
        nombre, contactos
    )
    opcion = pedir_opcion(range(1, cantidad_de_etiquetas + 1))
    eliminado = lista[opcion - 1]
    if isinstance(c, ContactoPersonal):
        tabla = "Contactos_Personales"
    else:
        tabla = "Contactos_Laborales"
    mi_agenda.cursor.execute(
        f"SELECT etiquetas FROM {tabla} WHERE nombre = ?", (nombre,)
    )
    fila = mi_agenda.cursor.fetchone()
    etiquetas = fila["etiquetas"].split(",")
    etiquetas.remove(eliminado)
    print(f"\nHa eliminado la etiqueta '{eliminado}' del contacto {nombre}")
    etiquetas_actualizadas = (",").join(etiquetas) if etiquetas else None
    mi_agenda.cursor.execute(
        f"UPDATE {tabla} SET etiquetas = ? WHERE nombre = ?",
        (etiquetas_actualizadas, nombre),
    )
    mi_agenda.conexion.commit()
    c.etiquetas = etiquetas
    if c.etiquetas != []:
        print(f"\nEtiquetas actuales de {nombre}\n")
        mi_agenda.mostrar_etiquetas_de_un_contacto(nombre, contactos)
    else:
        print(f"\nAhora {nombre} no posee etiquetas\n")


def modificar_fecha_de_cumpleaños(mi_agenda: Agenda, nombre, contactos):
    nueva_fecha_de_cumpleaños = mi_agenda.modificar_fecha_de_cumpleaños(
        nombre, contactos
    )
    if nueva_fecha_de_cumpleaños:
        print("\nHa cambiado la fecha de cumpleaños correctamente.")

    else:
        print("\nNo se le puede añadir fecha de cumpleaños a ese tipo de contacto")


def modificar_generica(funcion, mensaje, mensaje2):
    if funcion:
        print(f"\nHa editado {mensaje} correctamente.")
    else:
        print(f"\nYa existe un contacto con {mensaje2}")


def modificar_etiquetas(mi_agenda: Agenda, nombre, contactos):
    tiene_etiqueta = mi_agenda.comprobar_si_un_contacto_tiene_etiquetas(
        nombre, contactos
    )
    if tiene_etiqueta is not None:
        tiene_etiquetas(mi_agenda, nombre, contactos)
        return True
    no_tiene_etiquetas(mi_agenda, nombre, contactos)
    return False


def gestionar_edicion_de_contactos(mi_agenda: Agenda):
    contactos = mi_agenda.descargar_todos_los_datos()
    if contactos != []:
        nombre = pedir_nombre()
        for contacto in contactos:
            if nombre in contacto.nombre:
                menu_editar_por()
                opcion = pedir_opcion([1, 2, 3, 4, 5, 6])
                match opcion:
                    case 1:
                        nuevo_nombre = pedir_nombre()
                        modificar_generica(
                            mi_agenda.modificar_nombre(
                                contacto, nuevo_nombre, contactos
                            ),
                            "el nombre del contacto",
                            "ese nombre",
                        )
                        return True
                    case 2:
                        nuevo_numero = pedir_telefono()
                        modificar_generica(
                            mi_agenda.modificar_telefono(
                                contacto, nuevo_numero, contactos
                            ),
                            "el número de teléfono",
                            "ese número de teléfono",
                        )
                        return True
                    case 3:
                        nuevo_email = pedir_correo_electronico()
                        modificar_generica(
                            mi_agenda.modificar_correo_electronico(
                                contacto, nuevo_email, contactos
                            ),
                            "la dirección de correo electrónica",
                            "esa dirección de correo electrónica",
                        )
                        return True
                    case 4:
                        modificar_fecha_de_cumpleaños(mi_agenda, nombre, contactos)
                        return True
                    case 5:
                        modificar_etiquetas(mi_agenda, nombre, contactos)
                        return True
                    case 6:
                        return

        print("\nContacto no existe")
        return False
    else:
        print("\nNo se han guardado contactos aún")
        return False


def gestionar_busqueda_de_contactos(mi_agenda: Agenda):
    if not mi_agenda.hay_datos_en_la_bd():
        print("\nAún no ha guardado ningún contacto")
    else:
        menu_filtar_contactos()
        opcion = pedir_opcion([1, 2, 3, 4])
        if opcion == 1:
            busqueda_de_contactos_por_nombre(mi_agenda)
        elif opcion == 2:
            buscar_contacto_por_numero(mi_agenda)
        elif opcion == 3:
            busqueda_de_contactos_por_etiquetas(mi_agenda)
        else:
            return


def busqueda_de_contactos_por_nombre(mi_agenda: Agenda):
    nombre = pedir_nombre()
    contacto = mi_agenda.comprobar_si_un_contacto_existe(nombre)
    if contacto:
        print(f"\n{contacto}")
    else:
        print("\nEl contacto no existe")


def buscar_contacto_por_numero(mi_agenda: Agenda):
    numero = pedir_telefono()
    contacto_buscado = mi_agenda.buscar_contacto_por_numero(numero)
    if contacto_buscado:
        print(f"\n{contacto_buscado}")
    else:
        print("\nContacto no existe")


def busqueda_de_contactos_por_etiquetas(mi_agenda: Agenda):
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
    if not mi_agenda.hay_datos_en_la_bd():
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


def devolver_nombre(mi_agenda: Agenda, contactos):
    nombre = pedir_nombre()
    comprobar_nombre_repetido = mi_agenda.comprobar_nombre(nombre, contactos)
    if comprobar_nombre_repetido:
        print("\nYa existe un contacto con ese nombre")
        return None
    return nombre


def devolver_telefono(mi_agenda: Agenda, contactos):
    telefono = pedir_telefono()
    telefono_format = formatear_numero_de_telefono(telefono)
    comprobar_telefono_repetido = mi_agenda.comprobar_telefono(
        telefono_format, contactos
    )
    if comprobar_telefono_repetido:
        print("\nYa existe un contacto con ese número de teléfono")
        return None
    return telefono_format


def contacto_familiar(mi_agenda: Agenda, contactos):
    nombre = devolver_nombre(mi_agenda, contactos)
    if nombre == None:
        return False
    telefono = devolver_telefono(mi_agenda, contactos)
    if telefono == None:
        return False
    contacto = pedir_datos_del_contacto_familiar(nombre, telefono)
    retorno = pedir_opcion_añadir_etiqueta()
    mi_agenda.agregar_contacto(contacto, retorno)
    mi_agenda.guardar_en_db(contacto)
    print(f"\nContacto {contacto.nombre} agregado correctamente")
    return True


def contacto_laboral(mi_agenda, contactos):
    nombre = devolver_nombre(mi_agenda, contactos)
    if nombre == None:
        return False
    telefono = devolver_telefono(mi_agenda, contactos)
    if telefono == None:
        return False
    contacto = pedir_datos_del_contacto_laboral(nombre, telefono)
    retorno = pedir_opcion_añadir_etiqueta()
    mi_agenda.agregar_contacto(contacto, retorno)
    mi_agenda.guardar_en_db(contacto)
    print(f"\nContacto {contacto.nombre} agregado correctamente")
    return True


def gestionar_agregar_contactos(mi_agenda: Agenda):
    contactos = mi_agenda.descargar_todos_los_datos()
    menu_tipo_de_contacto()
    opcion = pedir_opcion([1, 2, 3])
    if opcion == 1:
        contacto_familiar(mi_agenda, contactos)
        return True
    elif opcion == 2:
        contacto_laboral(mi_agenda, contactos)
        return True
    else:
        return False


def gestionar_eliminar_contacto(mi_agenda: Agenda):
    if not mi_agenda.hay_datos_en_la_bd():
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
                print(f"\nSe ha eliminado el contacto {nombre}")
                return True
            else:
                print("\nRegresando al menú principal")
                return False
        print("\nContacto no existe")


def gestionar_eliminar_todos_los_contactos(mi_agenda: Agenda):
    if not mi_agenda.hay_datos_en_la_bd():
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
    if not mi_agenda.hay_datos_en_la_bd():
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
    mi_contacto_laboral = ContactoLaboral(nombre, telefono, correo, empresa, cargo)
    return mi_contacto_laboral
