
import flet as ft
from colores import Colores
from tarjetas import crear_tarjeta


# INDICADORES DE LOS ACTUADORES
def crear_indicadores_actuadores(bomba, valvula):

    if bomba == "Activada":
        color_bomba = Colores["Turquesa"]
    else:
        color_bomba = Colores["Texto_Secundario"]

    if valvula == "Abierta":
        color_valvula = Colores["Turquesa"]
    else:
        color_valvula = Colores["Texto_Secundario"]

    return ft.Column(
        controls = [
            ft.Text(
                "Estado de los actuadores",
                size = 18,
                weight = ft.FontWeight.BOLD,
                color = Colores["Texto"]
            ),

            ft.Row(
                controls = [
                    crear_tarjeta(
                        "Estado de la bomba",
                        bomba,
                        ft.Icons.POWER_SETTINGS_NEW,
                        color_bomba
                    ),

                    crear_tarjeta(
                        "Estado de la válvula",
                        valvula,
                        ft.Icons.WATER_DROP,
                        color_valvula
                    )
                ],
                spacing = 10
            )
        ],
        spacing = 15
    )


# PANEL DE CONTROL DEL TANQUE
def crear_control_tanque(datos):

    indicadores = ft.Container(
        content = crear_indicadores_actuadores(
            datos["bomba"],
            datos["valvula"]
        )
    )

    # ACTUALIZAR INDICADORES
    def actualizar_indicadores():

        indicadores.content = crear_indicadores_actuadores(
            datos["bomba"],
            datos["valvula"]
        )

        indicadores.update()

    # CAMBIAR MODO DE FUNCIONAMIENTO
    def cambiar_modo(e):

        datos["modo"] = e.control.value

        if datos["modo"] == "Manual":
            boton_bomba.disabled = False
            nivel_objetivo.disabled = True

        else:
            boton_bomba.disabled = True
            nivel_objetivo.disabled = False

        boton_bomba.update()
        nivel_objetivo.update()

    # CAMBIAR NIVEL OBJETIVO
    def cambiar_nivel(e):

        datos["nivel_objetivo"] = int(e.control.value)

        texto_nivel.value = (
            f"Nivel objetivo: {datos['nivel_objetivo']}%"
        )

        texto_nivel.update()

    # CONTROLAR BOMBA
    def cambiar_bomba(e):

        if datos["bomba"] == "No activada":
            datos["bomba"] = "Activada"
            boton_bomba.content = "Apagar bomba"

        else:
            datos["bomba"] = "No activada"
            boton_bomba.content = "Encender bomba"

        boton_bomba.update()
        actualizar_indicadores()

    # CONTROLAR VALVULA
    def cambiar_valvula(e):

        if datos["valvula"] == "Cerrada":
            datos["valvula"] = "Abierta"
            boton_valvula.content = "Cerrar válvula"

        else:
            datos["valvula"] = "Cerrada"
            boton_valvula.content = "Abrir válvula"

        boton_valvula.update()
        actualizar_indicadores()

    # SELECTOR DE MODO
    modo = ft.Dropdown(
        label = "Modo de funcionamiento",
        value = datos["modo"],
        width = 250,

        options = [
            ft.dropdown.Option("Automatico"),
            ft.dropdown.Option("Manual")
        ],

        on_select = cambiar_modo
    )

    # TEXTO DEL NIVEL OBJETIVO
    texto_nivel = ft.Text(
        f"Nivel objetivo: {datos['nivel_objetivo']}%",
        size = 15,
        color = Colores["Texto"]
    )

    # SLIDER DEL NIVEL OBJETIVO
    nivel_objetivo = ft.Slider(
        min = 25,
        max = 90,
        value = datos["nivel_objetivo"],
        divisions = 65,
        active_color = Colores["Turquesa"],
        disabled = datos["modo"] == "Manual",
        on_change = cambiar_nivel
    )

    # BOTON DE LA BOMBA
    boton_bomba = ft.Button(
        "Apagar bomba" if datos["bomba"] == "Activada"
        else "Encender bomba",

        icon = ft.Icons.POWER_SETTINGS_NEW,
        color = Colores["Turquesa"],
        bgcolor = Colores["Secciones"],
        disabled = datos["modo"] == "Automatico",
        on_click = cambiar_bomba
    )

    # BOTON DE LA VALVULA
    boton_valvula = ft.Button(
        "Cerrar válvula" if datos["valvula"] == "Abierta"
        else "Abrir válvula",

        icon = ft.Icons.WATER_DROP,
        color = Colores["Turquesa"],
        bgcolor = Colores["Secciones"],
        on_click = cambiar_valvula
    )

    # CONTENEDOR PRINCIPAL
    return ft.Container(
        padding = 20,
        bgcolor = Colores["Barra_lateral"],
        border_radius = 15,

        content = ft.Column(
            controls = [
                ft.Text(
                    "Control del tanque",
                    size = 18,
                    weight = ft.FontWeight.BOLD,
                    color = Colores["Texto"]
                ),

                ft.Divider(
                    color = Colores["Texto_Secundario"]
                ),

                modo,
                texto_nivel,
                nivel_objetivo,

                ft.Divider(
                    color = Colores["Texto_Secundario"]
                ),

                ft.Row(
                    controls = [
                        boton_bomba,
                        boton_valvula
                    ],
                    spacing = 15,
                    wrap = True
                ),

                ft.Divider(
                    color = Colores["Texto_Secundario"]
                ),

                indicadores
            ],
            spacing = 15
        )
    )
