import flet as ft
from flet.controls import border_radius

from colores import Colores

def crear_alertas(titulo, descripcion, icono, color):
    return ft.Container(
        padding = 15,
        border_radius = 10,
        bgcolor = Colores["Barra_lateral"],

        content = ft.Row(
            controls = [
                ft.Icon(
                    icono,
                    color = color,
                    size = 25
                ),

                ft.Column(
                    controls = [
                        ft.Text(
                            titulo,
                            color = Colores["Texto"],
                            size = 15,
                            weight = ft.FontWeight.BOLD
                        ),
                        ft.Text(
                            descripcion,
                            color = Colores["Texto_Secundario"],
                            size = 12
                        )
                    ]
                )
            ]
        )
    )

def comprobar_alertas(nivel):
    if nivel < 20:
        return crear_alertas(
            "Nivel de agua por debajo del limite minimo",
            "El nivel del tanque se encuentra por debajo del 20%",
            ft.Icons.WARNING_AMBER,
            Colores["Nivel_Min"]
        )
    elif nivel > 90:
        return crear_alertas(
            "Nivel de agua por encima del limite maximo",
            "El nivel del tanque se encuentra por encima del 90%",
            ft.Icons.WARNING_AMBER,
            Colores["Nivel_Max"]
        )
    else:
        return crear_alertas(
            "Nivel de agua normal",
            "El nivel del tanque se encuentra en el rango permitido",
            ft.Icons.CHECK_CIRCLE,
            Colores["Turquesa"]
        )

def recomendacion_limpieza(ciclos, ciclos_maximos):
    if ciclos >= ciclos_maximos:
        return crear_alertas(
            "Limpieza recomendada",
            "Se han alcanzado los ciclos maximos. Se recomienda realizar una limpieza.",
            ft.Icons.BUILD,
            Colores["Nivel_Max"]
        )

def panel_mantenimiento(ciclos, ciclos_maximos):

    progreso = min(ciclos / ciclos_maximos, 1)
    porcentaje = progreso * 100

    if ciclos >= ciclos_maximos:
        color = Colores["Nivel_Max"]
        mensaje = "Se recomienda hacer una limpieza del tanque."

    else:
        color = Colores["Turquesa"]
        ciclos_restantes = ciclos_maximos - ciclos
        mensaje = f"Faltan {ciclos_restantes} ciclos para la limpieza recomendada."

    return ft.Container(
        padding = 20,
        bgcolor = Colores["Barra_lateral"],
        border_radius = 15,

        content = ft.Column(
            controls = [
                ft.Row(
                    controls = [
                        ft.Icon(
                            ft.Icons.BUILD,
                            color = color,
                            size = 25
                        ),
                        ft.Text(
                            "Mantenimiento preventivo",
                            size = 20,
                            weight = ft.FontWeight.BOLD,
                            color = Colores["Texto"]
                        )
                    ]
                ),

                ft.Text(
                    "Ciclos de llenado completados",
                    size = 15,
                    color = Colores["Texto_Secundario"]
                ),

                ft.Row(
                    controls = [
                        ft.Text(
                            f"{ciclos} / {ciclos_maximos} ciclos",
                            size = 25,
                            weight = ft.FontWeight.BOLD,
                            color = Colores["Texto"]
                        ),
                        ft.Text(
                            f"{porcentaje:.0f}%",
                            size = 20,
                            color = color
                        )
                    ],
                    alignment = ft.MainAxisAlignment.SPACE_BETWEEN
                ),

                ft.ProgressBar(
                    value = progreso,
                    color = color,
                    bgcolor = Colores["Fondo"],
                    bar_height = 10,
                    border_radius = 15
                ),

                ft.Text(
                    mensaje,
                    size = 15,
                    color = color
                )
            ],
            spacing = 10
        )
    )
