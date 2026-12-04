import sensor
import leds
import buzzer

ciclos_maximo = 5


# Estado del tanque

def mostrar_estado(nivel_agua):

    if nivel_agua < sensor.Nivel_Min:
        leds.encender_ledrojo()
        buzzer.sonar(512)

    elif nivel_agua >= sensor.Nivel_Max:
        leds.encender_ledamarillo()
        buzzer.sonar(512)

    else:
        leds.encender_ledverde()
        buzzer.silenciar()


# Contador de ciclos

def contar_ciclos(nivel_agua, nivel_objetivo, modo,
                  estado_anterior, bomba_encendida, ciclos_limpieza):

    if modo == "Automatico":

        if estado_anterior == "Activada" and bomba_encendida == "No activada":

            if nivel_agua >= nivel_objetivo:
                ciclos_limpieza = ciclos_limpieza + 1

    return ciclos_limpieza


# Mantenimiento preventivo

def verificar_limpieza(ciclos_limpieza):

    if ciclos_limpieza >= ciclos_maximo:
        print("Se recomienda realizar una limpieza.")
