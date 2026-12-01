import flet as ft
import flet_charts as fch
from colores import Colores
from tarjetas import crear_tarjeta
from datetime import datetime

# Datos de la grafica

datos_nivel = []
datos_temperatura = []

Max_Mediciones = 20

Nivel_Min = 20
Nivel_Max = 90

# Registrar mediciones

def registrar_mediciones(nivel, temperatura):
    hora = datetime.now().strftime("%H:%M:%S")
    datos_nivel.append(
        {
            "hora": hora,
            "nivel": nivel
        }
    )
    if temperatura is not None:
        datos_temperatura.append(
            {
                "hora": hora,
                "temperatura": temperatura
            }
        )
    if len(datos_nivel) > Max_Mediciones:
        datos_nivel.pop(0)
    if len(datos_temperatura) > Max_Mediciones:
        datos_temperatura.pop(0)

def crear_grafica():

    limite_x = max(1, len(datos_nivel) - 1)

    puntos = [
        fch.LineChartDataPoint(i, float(dato["nivel"]))
        for i, dato in enumerate(datos_nivel)
    ]

    linea = fch.LineChartData(
        points = puntos,
        color = Colores["Turquesa"],
        stroke_width = 3,
        curved = True,
        point = True
    )

    nivel_minimo = fch.LineChartData(
        points = [
            fch.LineChartDataPoint(0, Nivel_Min),
            fch.LineChartDataPoint(limite_x, Nivel_Min)
        ],
        color = Colores["Nivel_Min"],
        curved = False,
        dash_pattern = [5, 5]
    )

    nivel_maximo = fch.LineChartData(
        points = [
            fch.LineChartDataPoint(0, Nivel_Max),
            fch.LineChartDataPoint(limite_x, Nivel_Max)
        ],
        color = Colores["Nivel_Max"],
        curved = False,
        dash_pattern = [5, 5]
    )

    eje_vertical = fch.ChartAxis(
        labels = [
            fch.ChartAxisLabel(
                value = 0,
                label = ft.Text("0%", color=Colores["Texto_Secundario"])
            ),
            fch.ChartAxisLabel(
                value = 20,
                label = ft.Text("20%", color=Colores["Texto_Secundario"])
            ),
            fch.ChartAxisLabel(
                value = 40,
                label = ft.Text("40%", color=Colores["Texto_Secundario"])
            ),
            fch.ChartAxisLabel(
                value = 60,
                label = ft.Text("60%", color=Colores["Texto_Secundario"])
            ),
            fch.ChartAxisLabel(
                value = 80,
                label = ft.Text("80%", color=Colores["Texto_Secundario"])
            ),
            fch.ChartAxisLabel(
                value = 100,
                label = ft.Text("100%", color=Colores["Texto_Secundario"])
            )
        ],
        label_size = 45,
        label_spacing = 5
    )

    eje_horizontal = fch.ChartAxis(
        labels = [
            fch.ChartAxisLabel(
                value = i,
                label = ft.Text(
                    dato["hora"],
                    size = 10,
                    color = Colores["Texto_Secundario"]
                )
            )
            for i, dato in enumerate(datos_nivel)
            if i % 4 == 0
        ]
    )

    grafica = fch.LineChart(
        data_series = [linea, nivel_minimo, nivel_maximo],
        min_x =  0,
        max_x = limite_x,
        min_y = 0,
        max_y = 100,
        left_axis = eje_vertical,
        bottom_axis = eje_horizontal,
        expand = True,
        horizontal_grid_lines = fch.ChartGridLines(
            interval = 10,
            color = Colores["Fondo"],
            width = 2
        ),

        tooltip = fch.LineChartTooltip(
            bgcolor = Colores["Fondo"],
            border_radius = 15,
            padding = 10,
            max_width = 120,
            fit_inside_vertically = True,
            fit_inside_horizontally = True
        ),
    )

    return ft.Container(
        height = 400,
        padding = 15,
        bgcolor = Colores["Barra_lateral"],
        border_radius = 15,
        content = ft.Column(
            controls = [
                ft.Text(
                    "Evolucion del nivel de agua",
                    size = 15,
                    weight = ft.FontWeight.BOLD,
                    color = Colores["Texto"]
                ),
                grafica
            ],
            spacing = 30
        )
    )

# DATOS DE TEMPERATURA

Temperatura_Min = 10
Temperatura_Max = 30


def crear_grafica_temperatura():

    limite_x = max(1, len(datos_temperatura) - 1)

    puntos = [
        fch.LineChartDataPoint(i, float(dato["temperatura"]))
        for i, dato in enumerate(datos_temperatura)
    ]

    linea = fch.LineChartData(
        points = puntos,
        color = Colores["Turquesa"],
        stroke_width = 3,
        curved = True,
        point = True
    )

    temperatura_minima = fch.LineChartData(
        points = [
            fch.LineChartDataPoint(0, Temperatura_Min),
            fch.LineChartDataPoint(
                limite_x, Temperatura_Min
            )
        ],
        color = Colores["Nivel_Min"],
        curved = False,
        dash_pattern = [5, 5]
    )

    temperatura_maxima = fch.LineChartData(
        points = [
            fch.LineChartDataPoint(0, Temperatura_Max),
            fch.LineChartDataPoint(
                limite_x, Temperatura_Max
            )
        ],
        color = Colores["Nivel_Max"],
        curved = False,
        dash_pattern = [5, 5]
    )

    eje_vertical = fch.ChartAxis(
        labels = [
            fch.ChartAxisLabel(
                value = valor,
                label = ft.Text(
                    f"{valor} °C",
                    color = Colores["Texto_Secundario"]
                )
            )
            for valor in range(0, 51, 10)
        ],
        label_size = 50,
        label_spacing = 5
    )

    eje_horizontal = fch.ChartAxis(
        labels = [
            fch.ChartAxisLabel(
                value = i,
                label = ft.Text(
                    dato["hora"],
                    size = 10,
                    color = Colores["Texto_Secundario"]
                )
            )
            for i, dato in enumerate(datos_temperatura)
            if i % 4 == 0
        ]
    )

    grafica = fch.LineChart(
        data_series = [
            linea,
            temperatura_minima,
            temperatura_maxima
        ],
        min_x = 0,
        max_x = limite_x,
        min_y = 0,
        max_y = 50,
        left_axis = eje_vertical,
        bottom_axis = eje_horizontal,
        expand = True,

        horizontal_grid_lines = fch.ChartGridLines(
            interval = 5,
            color = Colores["Fondo"],
            width = 2
        ),

        tooltip = fch.LineChartTooltip(
            bgcolor = Colores["Fondo"],
            border_radius = 15,
            padding = 10,
            max_width = 120,
            fit_inside_vertically = True,
            fit_inside_horizontally = True
        )
    )

    temperaturas = [
        dato["temperatura"] for dato in datos_temperatura
    ]

    if temperaturas:
        minima = f"{min(temperaturas):.1f} °C"
        maxima = f"{max(temperaturas):.1f} °C"
    else:
        minima = "Sin datos"
        maxima = "Sin datos"

    contenedor_grafica = ft.Container(
        height = 400,
        padding = 15,
        bgcolor = Colores["Barra_lateral"],
        border_radius = 15,

        content = ft.Column(
            controls = [
                ft.Text(
                    "Evolución de la temperatura del agua",
                    size = 15,
                    weight = ft.FontWeight.BOLD,
                    color = Colores["Texto"]
                ),
                grafica
            ],
            spacing = 30
        )
    )

    espacio_tarjetas = ft.Row(
        controls=[
            crear_tarjeta(
                "Temperatura mínima",
                minima,
                ft.Icons.THERMOSTAT,
                Colores["Turquesa"]
            ),

            crear_tarjeta(
                "Temperatura máxima",
                maxima,
                ft.Icons.THERMOSTAT,
                Colores["Turquesa"]
            )
        ],
        spacing=15
    )

    return ft.Column(
        controls = [
            contenedor_grafica,
            espacio_tarjetas
        ],
        spacing = 15
    )



