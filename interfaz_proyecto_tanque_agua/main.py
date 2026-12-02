import flet as ft
from colores import Colores
from barra_lateral import crear_items, cuenta_usuario
from encabezado import crear_encabezado, encabezado_principal
from tarjetas import crear_tarjeta
from grafica import crear_grafica, crear_grafica_temperatura, registrar_mediciones
from alertas import comprobar_alertas, panel_mantenimiento
from tanque import crear_tanque
from panel_temperatura import crear_panel_temperatura
from control_tanque import crear_control_tanque
import asyncio
from time import monotonic
import comunicacionMQTT


# VARIABLES DEL SISTEMA
nivel = 56
ciclos = 100
ciclos_maximos = 100
temperatura_agua = 24.0
capacidad_tanque = 20000


# ESTADOS COMPARTIDOS DEL SISTEMA
datos = {
    "bomba": "No activada",
    "valvula": "Cerrada",
    "modo": "Automatico",
    "nivel_objetivo": 90
}


def main(page: ft.Page):

    cliente_mqtt = comunicacionMQTT.conectar_mqtt()

    vista_actual = "Vista general"

    page.title = "Acuarella - Monitor de tanque de agua"
    page.bgcolor = Colores["Fondo"]
    page.window.width = 1200
    page.window.height = 800
    page.window.min_width = 600
    page.window.min_height = 400

    # ENCABEZADOS
    encabezado = crear_encabezado()

    indicador_conexion = ft.Text(
        "● Esperando conexión",
        size = 14,
        color = Colores["Nivel_Max"]
    )

    encabezado_2 = encabezado_principal(indicador_conexion)

    # CONTENEDOR PRINCIPAL DE LAS VISTAS
    contenido_principal = ft.Container(
        expand = True,
        padding = 10
    )



    # VISTA GENERAL
    def vista_general():

        volumen = capacidad_tanque * nivel / 100

        if datos["bomba"] == "Activada":
            color_bomba = Colores["Turquesa"]
        else:
            color_bomba = Colores["Texto_Secundario"]

        espacio_tarjetas = ft.Row(
            controls = [
                crear_tarjeta(
                    "Nivel del agua",
                    f"{nivel}%",
                    ft.Icons.WATER_DROP,
                    Colores["Turquesa"]
                ),

                crear_tarjeta(
                    "Volumen del tanque",
                    f"{volumen:.0f} L",
                    ft.Icons.WATER,
                    Colores["Turquesa"]
                ),

                crear_tarjeta(
                    "Estado de la bomba",
                    datos["bomba"],
                    ft.Icons.POWER_SETTINGS_NEW,
                    color_bomba
                )
            ],
            spacing = 10
        )

        espacio_tanque_grafica = ft.Row(
            controls = [
                ft.Container(
                    crear_tanque(nivel),
                    expand = 2
                ),

                ft.Container(
                    content = crear_grafica(),
                    expand = 3
                )
            ],
            spacing = 15,
            vertical_alignment = ft.CrossAxisAlignment.START
        )

        return ft.Column(
            controls = [
                encabezado_2,
                espacio_tarjetas,
                espacio_tanque_grafica,
                crear_panel_temperatura(temperatura_agua),
                panel_mantenimiento(ciclos, ciclos_maximos),
                comprobar_alertas(nivel)
            ],
            spacing = 15,
            scroll = ft.ScrollMode.AUTO
        )

    # VISTA DE TANQUES
    def vista_tanques():

        return ft.Column(
            controls = [
                ft.Text(
                    "Monitoreo de tanques",
                    size = 25,
                    weight = ft.FontWeight.BOLD,
                    color = Colores["Texto"]
                ),

                ft.Text(
                    "Información detallada del tanque principal",
                    size = 14,
                    color = Colores["Texto_Secundario"]
                ),

                ft.Row(
                    controls = [
                        crear_tanque(nivel),

                        ft.Container(
                            expand = True,
                            height = 400,
                            padding = 20,
                            bgcolor = Colores["Barra_lateral"],
                            border_radius = 15,

                            content = ft.Column(
                                controls = [
                                    ft.Text(
                                        "Información del tanque",
                                        size = 18,
                                        weight = ft.FontWeight.BOLD,
                                        color = Colores["Texto"]
                                    ),

                                    ft.Text(
                                        "Tanque principal",
                                        size = 14,
                                        color = Colores["Texto_Secundario"]
                                    ),

                                    ft.Divider(
                                        color = Colores["Texto_Secundario"]
                                    ),

                                    ft.Text(
                                        f"Nivel actual: {nivel}%",
                                        color = Colores["Texto"],
                                        size = 15
                                    ),

                                    ft.Text(
                                        "Capacidad: 20.000 litros",
                                        color = Colores["Texto"],
                                        size = 15
                                    ),

                                    ft.Text(
                                        f"Temperatura: {temperatura_agua} °C",
                                        color = Colores["Texto"],
                                        size = 15
                                    ),

                                    ft.Text(
                                        "Altura máxima: 4 metros",
                                        color = Colores["Texto"],
                                        size = 15
                                    )
                                ]
                            )
                        )
                    ],
                    vertical_alignment = ft.CrossAxisAlignment.START,
                    spacing = 15
                ),

                crear_panel_temperatura(temperatura_agua),

                crear_control_tanque(datos, cliente_mqtt)
            ],
            spacing = 15,
            scroll = ft.ScrollMode.AUTO
        )

    # VISTA DE HISTORIAL
    def vista_historial():

        return ft.Column(
            controls = [
                ft.Text(
                    "Historial de mediciones",
                    size = 25,
                    weight = ft.FontWeight.BOLD,
                    color = Colores["Texto"]
                ),

                ft.Text(
                    "Evolución del nivel y temperatura del agua",
                    size = 14,
                    color = Colores["Texto_Secundario"]
                ),

                crear_grafica(),
                crear_grafica_temperatura()
            ],
            spacing = 20,
            scroll = ft.ScrollMode.AUTO
        )

    # VISTA DE ALERTAS
    def vista_alertas():

        return ft.Column(
            controls = [
                ft.Text(
                    "Alertas del sistema",
                    size = 25,
                    weight = ft.FontWeight.BOLD,
                    color = Colores["Texto"]
                ),

                ft.Text(
                    "Estado y notificaciones del tanque",
                    size = 14,
                    color = Colores["Texto_Secundario"]
                ),

                panel_mantenimiento(ciclos, ciclos_maximos),
                comprobar_alertas(nivel)
            ],
            spacing = 15,
            scroll = ft.ScrollMode.AUTO
        )

    # FUNCION PARA CAMBIAR DE PANTALLA
    def mostrar_vista(nombre):

        nonlocal vista_actual
        vista_actual = nombre

        for nombre_item, item in items_menu.items():

            if nombre_item == nombre:
                item.bgcolor = Colores["Turquesa"]
            else:
                item.bgcolor = None

        # CAMBIAR ENTRE SECCIONES
        if nombre == "Vista general":
            contenido_principal.content = vista_general()

        elif nombre == "Tanques":
            contenido_principal.content = vista_tanques()

        elif nombre == "Historial":
            contenido_principal.content = vista_historial()

        elif nombre == "Alertas":
            contenido_principal.content = vista_alertas()

        page.update()

    # ACTUALIZAR DATOS MEDIANTE MQTT

    async def actualizar_datos():

        global nivel, temperatura_agua, ciclos, ciclos_maximos

        datos_anteriores = {}
        ultimo_registro = None

        while True:

            datos_mqtt = comunicacionMQTT.datos_recibidos.copy()

            cambio_datos = False
            cambio_grafica = False

            if datos_mqtt:

                if datos_mqtt != datos_anteriores:

                    nivel = round(datos_mqtt["nivel"], 2)

                    if datos_mqtt["temperatura"] is not None:
                        temperatura_agua = datos_mqtt["temperatura"]

                    ciclos = datos_mqtt["ciclos"]
                    ciclos_maximos = datos_mqtt["ciclos_maximos"]

                    datos["bomba"] = datos_mqtt["bomba"]
                    datos["valvula"] = datos_mqtt["valvula"]
                    datos["modo"] = datos_mqtt["modo"]
                    datos["nivel_objetivo"] = datos_mqtt["nivel_objetivo"]

                    datos_anteriores = datos_mqtt.copy()

                    cambio_datos = True

                # REGISTRAR MEDICIONES

                tiempo_actual = monotonic()

                if ultimo_registro is None or tiempo_actual - ultimo_registro >= 5:

                    registrar_mediciones(
                        nivel,
                        datos_mqtt["temperatura"]
                    )

                    ultimo_registro = tiempo_actual

                    cambio_grafica = True

            # ACTUALIZAR VISTA

            if vista_actual == "Vista general":
                if cambio_datos or cambio_grafica:

                    nueva_vista = vista_general()

                    for i in range(1, 6):
                        contenido_principal.content.controls[i] = nueva_vista.controls[i]

                    page.update()

            elif vista_actual == "Tanques":
                if cambio_datos:
                    nueva_vista = vista_tanques()

                    contenido_principal.content.controls[2] = nueva_vista.controls[2]
                    contenido_principal.content.controls[3] = nueva_vista.controls[3]
                    contenido_principal.content.controls[4] = nueva_vista.controls[4]

                    page.update()

            elif vista_actual == "Historial":
                if cambio_grafica:
                    contenido_principal.content = vista_historial()
                    page.update()

            elif vista_actual == "Alertas":
                if cambio_datos:
                    contenido_principal.content = vista_alertas()
                    page.update()

            # ESTADO DE CONEXION ENTRE LA INTERFAZ Y LA ESP32

            ultima = comunicacionMQTT.ultima_recepcion

            if ultima is None:
                estado_conexion = "● Esperando conexión"
                color_conexion = Colores["Nivel_Max"]

            elif monotonic() - ultima > 10:
                estado_conexion = "● Desconectado"
                color_conexion = Colores["Nivel_Min"]

            else:
                estado_conexion = "● Conectado"
                color_conexion = Colores["Turquesa"]

            if indicador_conexion.value != estado_conexion:
                indicador_conexion.value = estado_conexion
                indicador_conexion.color = color_conexion
                page.update()

            await asyncio.sleep(0.25)

    # ITEMS DEL MENU
    items_menu = {
        "Vista general": crear_items(
            ft.Icons.DASHBOARD,
            "Vista general",
            True,
            on_click = lambda e: mostrar_vista("Vista general")
        ),

        "Tanques": crear_items(
            ft.Icons.STORAGE,
            "Tanques",
            on_click = lambda e: mostrar_vista("Tanques")
        ),

        "Historial": crear_items(
            ft.Icons.SHOW_CHART,
            "Historial",
            on_click = lambda e: mostrar_vista("Historial")
        ),

        "Alertas": crear_items(
            ft.Icons.NOTIFICATIONS_NONE,
            "Alertas",
            on_click = lambda e: mostrar_vista("Alertas")
        )
    }

    # BARRA LATERAL
    barra_lateral = ft.Container(
        width = 220,
        bgcolor = Colores["Barra_lateral"],
        padding = 10,
        border_radius = 15,

        content = ft.Column(
            controls = [
                encabezado,

                ft.Text(
                    "MENU PRINCIPAL",
                    color = Colores["Texto_Secundario"],
                    size = 12,
                    weight = ft.FontWeight.BOLD
                ),

                items_menu["Vista general"],
                items_menu["Tanques"],
                items_menu["Historial"],
                items_menu["Alertas"],

                ft.Container(expand = True),

                cuenta_usuario(
                    "Juan Puerta",
                    "Administrador Principal"
                )
            ]
        )
    )

    # MOSTRAR VISTA INICIAL
    contenido_principal.content = vista_general()

    # ESTRUCTURA PRINCIPAL
    estructura_principal = ft.Row(
        expand = True,
        spacing = 5,

        controls = [
            barra_lateral,
            contenido_principal
        ]
    )

    page.add(estructura_principal)
    page.run_task(actualizar_datos)

ft.run(main)
