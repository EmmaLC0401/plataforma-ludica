"""Pruebas de aceptación: el reporte incluye el progreso por niveles."""

from datetime import datetime

from sqlmodel import select

from app.modelos import Actividad, Intento, Nino


def agregar_intento(sesion, nino_id, actividad_id, aciertos):
    sesion.add(
        Intento(
            nino_id=nino_id,
            actividad_id=actividad_id,
            aciertos=aciertos,
            total=5,
            duracion_segundos=30,
            fecha=datetime(2026, 12, 5, 12, 0),
        )
    )
    sesion.commit()


def test_reporte_incluye_nivel_actual_y_mejor_porcentaje_por_nivel(
    cliente_docente, sesion, clase
):
    nino = sesion.exec(select(Nino).where(Nino.alias == "Colibrí")).one()
    nivel_uno = sesion.exec(select(Actividad).where(Actividad.orden == 1)).one()
    nivel_dos = Actividad(titulo="Nivel 2", orden=2)
    nivel_tres = Actividad(titulo="Nivel 3", orden=3)
    sesion.add_all([nivel_dos, nivel_tres])
    sesion.commit()

    agregar_intento(sesion, nino.id, nivel_uno.id, 3)
    agregar_intento(sesion, nino.id, nivel_uno.id, 4)
    agregar_intento(sesion, nino.id, nivel_dos.id, 4)

    respuesta = cliente_docente.get("/api/reporte")

    assert respuesta.status_code == 200
    filas = {fila["alias"]: fila for fila in respuesta.json()}
    assert filas["Colibrí"]["nivel_actual"] == 3
    assert filas["Colibrí"]["mejores_porcentajes"] == [
        {"nivel": 1, "porcentaje": 80.0},
        {"nivel": 2, "porcentaje": 80.0},
        {"nivel": 3, "porcentaje": None},
    ]
    assert filas["Tortuga"]["nivel_actual"] == 1
    assert filas["Tortuga"]["mejores_porcentajes"] == [
        {"nivel": 1, "porcentaje": None},
        {"nivel": 2, "porcentaje": None},
        {"nivel": 3, "porcentaje": None},
    ]


def test_pagina_reporte_muestra_progreso_por_nivel(cliente_docente, sesion, clase):
    nino = sesion.exec(select(Nino).where(Nino.alias == "Colibrí")).one()
    actividad = sesion.exec(select(Actividad).where(Actividad.orden == 1)).one()
    agregar_intento(sesion, nino.id, actividad.id, 4)

    respuesta = cliente_docente.get("/docente/reporte")

    assert respuesta.status_code == 200
    assert "Nivel actual" in respuesta.text
    assert "Mejores porcentajes por nivel" in respuesta.text
    assert "Nivel 1:" in respuesta.text
    assert "80.0 %" in respuesta.text
