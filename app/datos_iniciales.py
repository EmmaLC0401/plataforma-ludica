"""Carga el contenido inicial del curso cuando la base de datos está vacía."""

import os

from sqlmodel import Session, select

from app.modelos import Actividad, Clase, Docente, Nino, Pregunta
from app.servicios.docentes import crear_docente

DATOS_ACTIVIDADES = (
    {
        "titulo": "Animales en inglés",
        "descripcion": "Aprende vocabulario básico de animales.",
        "orden": 1,
        "preguntas": (
            ("¿Cómo se dice «perro» en inglés?", ["dog", "cat", "bird"], "dog"),
            ("¿Cómo se dice «gato» en inglés?", ["fish", "cat", "horse"], "cat"),
            ("¿Cómo se dice «pájaro» en inglés?", ["bird", "dog", "fish"], "bird"),
            ("¿Cómo se dice «pez» en inglés?", ["horse", "fish", "cat"], "fish"),
            ("¿Cómo se dice «caballo» en inglés?", ["cat", "bird", "horse"], "horse"),
        ),
    },
    {
        "titulo": "Colores en inglés",
        "descripcion": "Reconoce los colores en situaciones cotidianas.",
        "orden": 2,
        "preguntas": (
            ("¿De qué color suele ser la hierba?", ["green", "blue", "red"], "green"),
            (
                "¿De qué color suele verse el cielo despejado?",
                ["blue", "yellow", "black"],
                "blue",
            ),
            (
                "¿De qué color suele ser una banana madura?",
                ["yellow", "purple", "orange"],
                "yellow",
            ),
            (
                "¿De qué color suele ser un tomate maduro?",
                ["red", "pink", "brown"],
                "red",
            ),
            ("¿De qué color suele ser la nieve?", ["white", "green", "orange"], "white"),
        ),
    },
    {
        "titulo": "Números en inglés",
        "descripcion": "Practica los números del uno al cinco.",
        "orden": 3,
        "preguntas": (
            ("¿Cómo se dice «uno» en inglés?", ["one", "two", "three"], "one"),
            ("¿Cómo se dice «dos» en inglés?", ["five", "two", "four"], "two"),
            ("¿Cómo se dice «tres» en inglés?", ["six", "three", "ten"], "three"),
            ("¿Cómo se dice «cuatro» en inglés?", ["four", "one", "five"], "four"),
            ("¿Cómo se dice «cinco» en inglés?", ["three", "five", "two"], "five"),
        ),
    },
)


def cargar_datos_iniciales(sesion: Session) -> None:
    """Crea la clase, los niños y las actividades solo si no existe ninguna clase."""
    if sesion.exec(select(Clase).limit(1)).first() is not None:
        return

    clase = Clase(nombre="Clase de ejemplo", codigo="ABC123")
    sesion.add(clase)
    sesion.flush()
    assert clase.id is not None

    sesion.add_all(
        [
            Nino(alias="colibri", avatar="colibri", clase_id=clase.id),
            Nino(alias="tortuga", avatar="tortuga", clase_id=clase.id),
            Nino(alias="delfin", avatar="delfin", clase_id=clase.id),
        ]
    )

    for datos in DATOS_ACTIVIDADES:
        actividad = Actividad(
            titulo=datos["titulo"],
            descripcion=datos["descripcion"],
            orden=datos["orden"],
        )
        sesion.add(actividad)
        sesion.flush()
        assert actividad.id is not None

        sesion.add_all(
            [
                Pregunta(
                    enunciado=enunciado,
                    opciones=opciones,
                    respuesta_correcta=respuesta_correcta,
                    actividad_id=actividad.id,
                )
                for enunciado, opciones, respuesta_correcta in datos["preguntas"]
            ]
        )

    sesion.commit()


def cargar_docente_inicial(sesion: Session) -> None:
    """Crea el docente predeterminado si hay contraseña configurada y no existe."""
    contrasena = os.getenv("DOCENTE_CONTRASENA")
    if not contrasena or sesion.exec(select(Docente).limit(1)).first() is not None:
        return

    crear_docente(sesion, "docente", contrasena)
