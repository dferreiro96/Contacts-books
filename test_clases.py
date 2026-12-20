import csv
import os
from datetime import date, datetime
from unittest.mock import patch

import pytest

from clases import Agenda, ContactoLaboral, ContactoPersonal


@pytest.fixture
def agenda_de_prueba(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    mi_agenda = Agenda()
    fecha_valida = datetime.strptime("04/06/2000", "%d/%m/%Y").date()
    ana = ContactoLaboral("Ana", "123", "ewrf@.", "ergv", "ergf")
    pedro = ContactoPersonal("Pedro", "34456", "ertvg@.", fecha_valida, "primo")
    juan = ContactoLaboral("Juan", "+53 5-365-4891", "erctf@tg.vo", "bhrd", "ervg")
    mi_agenda.guardar_en_db(ana)
    mi_agenda.guardar_en_db(pedro)
    mi_agenda.guardar_en_db(juan)
    yield mi_agenda
    mi_agenda.conexion.close()


@pytest.fixture
def agenda_de_prueba_vacia(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    mi_agenda = Agenda()
    yield mi_agenda
    mi_agenda.conexion.close()


@pytest.fixture
def contactos_de_prueba(agenda_de_prueba):
    return agenda_de_prueba.descargar_todos_los_datos()


@pytest.fixture
def contacto_de_prueba1():
    c = ContactoPersonal("Anairis", "1234", "dfsg@.", date.today(), "prima")
    return c


@pytest.fixture
def contacto_de_prueba2():
    fecha_valida = datetime.strptime("04/06/2000", "%d/%m/%Y").date()
    d = ContactoPersonal("Pedro Julio", "1234", "dfsg@.", fecha_valida, "primo")
    return d


def test_buscar_contacto_por_nombre(agenda_de_prueba):
    assert agenda_de_prueba.buscar_contacto_por_nombre("Ana") is not None
    assert agenda_de_prueba.buscar_contacto_por_nombre("Judszf") is None


def test_cumple_de_hoy(contacto_de_prueba1, contacto_de_prueba2):
    assert contacto_de_prueba1.es_el_cumple() == True
    assert contacto_de_prueba2.es_el_cumple() == False


def test_comprobar_si_un_contacto_existe(agenda_de_prueba):
    assert agenda_de_prueba.comprobar_si_un_contacto_existe("Ana") is not None
    assert agenda_de_prueba.comprobar_si_un_contacto_existe("Francisco") is None


def test_comprobar_nombre(agenda_de_prueba, contactos_de_prueba):
    assert agenda_de_prueba.comprobar_nombre("Ana", contactos_de_prueba) is True
    assert agenda_de_prueba.comprobar_nombre("Julio", contactos_de_prueba) is False


def test_comprobar_telefono(agenda_de_prueba, contactos_de_prueba):
    assert agenda_de_prueba.comprobar_telefono("123", contactos_de_prueba) is True
    assert agenda_de_prueba.comprobar_telefono("8974363", contactos_de_prueba) is False


def test_comprobar_correo(agenda_de_prueba, contactos_de_prueba):
    assert agenda_de_prueba.comprobar_correo("ewrf@.", contactos_de_prueba) is True
    assert (
        agenda_de_prueba.comprobar_correo(
            "ghbrtsh@ewrft.com", contactos_de_prueba
        )
        is False
    )


def test_añadir_etiquetas(agenda_de_prueba, contactos_de_prueba):
    assert agenda_de_prueba.añadir_etiqueta("Ana", "esposa", contactos_de_prueba) == True
    assert agenda_de_prueba.añadir_etiqueta("Mateo", "esposa", contactos_de_prueba) == False


def test_comprobar_si_un_contacto_tiene_etiqueta_en_especifico(
    agenda_de_prueba, contactos_de_prueba
):
    agenda_de_prueba.añadir_etiqueta("Ana", "esposa", contactos_de_prueba)
    assert (
        agenda_de_prueba.comprobar_si_un_contacto_tiene_etiqueta_en_especifico(
            "Ana", "ertgfewv", contactos_de_prueba
        )
        == False
    )
    assert (
        agenda_de_prueba.comprobar_si_un_contacto_tiene_etiqueta_en_especifico(
            "Ana", "esposa", contactos_de_prueba
        )
        == True
    )
    assert (
        agenda_de_prueba.comprobar_si_un_contacto_tiene_etiqueta_en_especifico(
            "Pedro", "esposa", contactos_de_prueba
        )
        == False
    )


def test_buscar_contacto_por_numero(agenda_de_prueba):
    assert agenda_de_prueba.buscar_contacto_por_numero("12345") is None
    assert agenda_de_prueba.buscar_contacto_por_numero("123") is not None
    assert agenda_de_prueba.buscar_contacto_por_numero("53654891") is not None


def test_modificar_nombre(agenda_de_prueba, contactos_de_prueba):
    contacto = agenda_de_prueba.buscar_contacto_por_nombre("Ana")
    assert agenda_de_prueba.modificar_nombre(contacto, "María", contactos_de_prueba) == True
    assert contacto.nombre == "María"
    assert agenda_de_prueba.modificar_nombre(contacto, "Pedro", contactos_de_prueba) == False


def test_modificar_telefono(agenda_de_prueba, contactos_de_prueba):
    contacto = agenda_de_prueba.buscar_contacto_por_nombre("Ana")
    assert agenda_de_prueba.modificar_telefono(contacto, "123", contactos_de_prueba) == False
    assert agenda_de_prueba.modificar_telefono(contacto, "5673425", contactos_de_prueba) == True
    assert agenda_de_prueba.modificar_telefono(contacto, "34456", contactos_de_prueba) == False


def test_modificar_correo_electronico(agenda_de_prueba, contactos_de_prueba):
    contacto = agenda_de_prueba.buscar_contacto_por_nombre("Ana")
    assert (
        agenda_de_prueba.modificar_correo_electronico(
            contacto, "avemaria@sdf.", contactos_de_prueba
        )
        == True
    )
    assert (
        agenda_de_prueba.modificar_correo_electronico(
            contacto, "ertvg@.", contactos_de_prueba
        )
        == False
    )
    assert (
        agenda_de_prueba.modificar_correo_electronico(
            contacto, "sretgf@werfw.com", contactos_de_prueba
        )
        == True
    )


def test_modificar_fecha_de_cumpleaños(agenda_de_prueba, contactos_de_prueba):
    nueva_fecha = date(2000, 10, 27)
    with patch("clases.pedir_fecha_cumple", return_value=nueva_fecha):
        contacto_laboral = agenda_de_prueba.modificar_fecha_de_cumpleaños(
            "Juan", contactos_de_prueba
        )
        contacto_existe = agenda_de_prueba.modificar_fecha_de_cumpleaños(
            "Pedro", contactos_de_prueba
        )
        contacto_no_existe = agenda_de_prueba.modificar_fecha_de_cumpleaños(
            "Daniel", contactos_de_prueba
        )

    assert contacto_existe == True
    assert contacto_no_existe == False
    assert contacto_laboral == False

    contacto_pedro = agenda_de_prueba.buscar_contacto_por_nombre("Pedro")
    assert contacto_pedro.cumpleaños == nueva_fecha


def test_buscar_contactos_por_etiqueta(agenda_de_prueba, contactos_de_prueba):
    agenda_de_prueba.añadir_etiqueta("Ana", "esposa", contactos_de_prueba)
    assert agenda_de_prueba.buscar_contactos_por_etiqueta("dfrrdwrw") is None
    assert agenda_de_prueba.buscar_contactos_por_etiqueta("esposa") is not None


def test_eliminar_todos_los_contactos(agenda_de_prueba):
    assert agenda_de_prueba.eliminar_contactos(True) == True
    assert agenda_de_prueba.eliminar_contactos(False) == False


def test_eliminar_contacto(agenda_de_prueba):
    ana = agenda_de_prueba.buscar_contacto_por_nombre("Ana")
    pedro = agenda_de_prueba.buscar_contacto_por_nombre("Pedro")
    assert agenda_de_prueba.eliminar_contactos_por_nombre(ana, True) == True
    assert agenda_de_prueba.buscar_contacto_por_nombre("Ana") == None
    assert agenda_de_prueba.eliminar_contactos_por_nombre(pedro, False) == False


def test_exportar_csv(agenda_de_prueba):
    assert agenda_de_prueba.exportar_csv() is True
    nombre_del_archivo = "Agenda de contactos.csv"
    assert os.path.exists(nombre_del_archivo) == True
    with open(nombre_del_archivo, "r", encoding="utf-8-sig") as archivo:
        lector = csv.DictReader(archivo)
        filas = list(lector)
        assert len(filas) == 3
        primera_fila = filas[0]
        assert primera_fila["Nombre"] == "Ana"
        assert primera_fila["Número de teléfono"] == "123"
        assert primera_fila["Empresa"] == "ergv"
        assert primera_fila["Parentesco"] == "-"


def test_exportar_csv_con_error_de_permiso(agenda_de_prueba):
    with patch("csv.DictWriter", side_effect=PermissionError):
        resultado = agenda_de_prueba.exportar_csv()
    assert resultado is False


def test_guardar_y_descargar_datos(agenda_de_prueba):
    otra = Agenda()
    try:
        contactos = otra.descargar_todos_los_datos()
        assert [c.nombre for c in contactos] == ["Ana", "Juan", "Pedro"]
        assert isinstance(otra.buscar_contacto_por_nombre("Pedro"), ContactoPersonal)
        assert isinstance(otra.buscar_contacto_por_nombre("Ana"), ContactoLaboral)
    finally:
        otra.conexion.close()


def test_añadir_etiqueta(contacto_de_prueba1):
    assert contacto_de_prueba1.añadir_etiqueta("etiqueta de prueba") == True


def test_agregar_contacto(agenda_de_prueba, contacto_de_prueba1):
    with patch("clases.pedir_etiqueta", return_value="etiqueta cualquiera"):
        agenda_de_prueba.agregar_contacto(contacto_de_prueba1, retorno=True)
    assert "etiqueta cualquiera" in contacto_de_prueba1.etiquetas


def test_comprobar_si_un_contacto_tiene_etiquetas(agenda_de_prueba, contactos_de_prueba):
    agenda_de_prueba.añadir_etiqueta("Ana", "esposa", contactos_de_prueba)
    assert (
        agenda_de_prueba.comprobar_si_un_contacto_tiene_etiquetas(
            "Ana", contactos_de_prueba
        )
        is not None
    )
    assert (
        agenda_de_prueba.comprobar_si_un_contacto_tiene_etiquetas(
            "Pedro", contactos_de_prueba
        )
        is None
    )
    assert (
        agenda_de_prueba.comprobar_si_un_contacto_tiene_etiquetas(
            "Daniel", contactos_de_prueba
        )
        is None
    )


def test_str_contacto_laboral(agenda_de_prueba):
    ana = agenda_de_prueba.buscar_contacto_por_nombre("Ana")
    texto = str(ana)
    assert "Nombre: Ana" in texto
    assert "Teléfono: 123" in texto


def test_str_contacto_personal(agenda_de_prueba):
    pedro = agenda_de_prueba.buscar_contacto_por_nombre("Pedro")
    texto = str(pedro)
    assert "Nombre: Pedro" in texto
    assert "Teléfono: 34456" in texto


def test_mostrar_agenda(agenda_de_prueba, capsys):
    agenda_de_prueba.mostrar_agenda()
    capturado = capsys.readouterr()
    assert "La lista de contactos es la siguiente:" in capturado.out
    assert "Ana" in capturado.out
    assert "Pedro" in capturado.out


def test_mostar_contactos_laborales(agenda_de_prueba, capsys):
    agenda_de_prueba.mostrar_contactos_laborales()
    capturado = capsys.readouterr()
    assert "Lista de contactos laborales:" in capturado.out
    assert "Ana" in capturado.out
    assert "Pedro" not in capturado.out


def test_mostar_contactos_con_agenda_vacia(agenda_de_prueba_vacia, capsys):
    agenda_de_prueba_vacia.mostrar_contactos_laborales()
    laborales = capsys.readouterr()
    assert "No se encontraron contactos laborales" in laborales.out
    assert "Ana" not in laborales.out
    assert "Pedro" not in laborales.out
    agenda_de_prueba_vacia.mostrar_contactos_personales()
    personales = capsys.readouterr()
    assert "No se encontraron contactos familiares" in personales.out
    assert "Ana" not in personales.out
    assert "Pedro" not in personales.out


def test_mostar_contactos_personales(agenda_de_prueba, capsys):
    agenda_de_prueba.mostrar_contactos_personales()
    capturado = capsys.readouterr()
    assert "Lista de contactos familiares:" in capturado.out
    assert "Pedro" in capturado.out
    assert "Ana" not in capturado.out