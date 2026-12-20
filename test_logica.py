from datetime import date, datetime
from unittest.mock import patch

import pytest

from clases import Agenda, ContactoLaboral, ContactoPersonal
from logica import gestionar_edicion_de_contactos, modificar_etiquetas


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
def contactos_de_prueba(agenda_de_prueba):
    return agenda_de_prueba.descargar_todos_los_datos()


def test_modificar_etiquetas_si_tiene_etiquetas(agenda_de_prueba, contactos_de_prueba):
    assert (
        agenda_de_prueba.añadir_etiqueta(
            "Ana", "etiqueta de prueba", contactos_de_prueba
        )
        == True
    )
    with patch("logica.pedir_opcion", return_value=1):
        with patch("logica.pedir_etiqueta", return_value="otra etiqueta de prueba"):
            assert (
                modificar_etiquetas(agenda_de_prueba, "Ana", contactos_de_prueba)
                == True
            )


def test_modificar_etiquetas_si_no_tiene_etiquetas(
    agenda_de_prueba, contactos_de_prueba
):
    with patch("logica.pedir_opcion", return_value=1):
        with patch("logica.pedir_etiqueta", return_value="otra etiqueta de prueba"):
            assert (
                modificar_etiquetas(agenda_de_prueba, "Pedro", contactos_de_prueba)
                == False
            )


def test_gestionar_edicion_de_nombre_de_contacto_que_existe(agenda_de_prueba):
    with patch("logica.pedir_nombre", side_effect=["Ana", "Francisco"]):
        with patch("logica.pedir_opcion", return_value=1):
            assert gestionar_edicion_de_contactos(agenda_de_prueba) == True


def test_gestionar_edicion_de_contacto_que_no_existe(agenda_de_prueba):
    with patch("logica.pedir_nombre", return_value="Maria"):
        assert gestionar_edicion_de_contactos(agenda_de_prueba) == False


def test_gestionar_edicion_de_telefono_de_contacto_que_existe(agenda_de_prueba):
    with patch("logica.pedir_nombre", return_value="Ana"):
        with patch("logica.pedir_opcion", return_value=2):
            with patch("logica.pedir_telefono", return_value="58765432"):
                assert gestionar_edicion_de_contactos(agenda_de_prueba) == True


def test_gestionar_edicion_de_correo_de_contacto_que_existe(agenda_de_prueba):
    with patch("logica.pedir_nombre", return_value="Ana"):
        with patch("logica.pedir_opcion", return_value=3):
            with patch(
                "logica.pedir_correo_electronico", return_value="daniel@gmail.com"
            ):
                assert gestionar_edicion_de_contactos(agenda_de_prueba) == True


def test_gestionar_edicion_de_fecha_de_cumpleaños_contacto_que_existe(
    agenda_de_prueba,
):
    with patch("logica.pedir_nombre", return_value="Pedro"):
        with patch("logica.pedir_opcion", return_value=4):
            with patch("clases.pedir_fecha_cumple", return_value=date(2000, 10, 12)):
                assert gestionar_edicion_de_contactos(agenda_de_prueba) == True
