from machine import Pin, PWM
import sensor

# Bomba

relay = Pin(26, Pin.OUT)
relay.value(0)

def encender_bomba():
    relay.value(1)

def apagar_bomba():
    relay.value(0)


# Control de la bomba

def controlar_bomba(nivel_agua, nivel_objetivo, modo, bomba_encendida):

    if nivel_agua < 0:
        bomba_encendida = "No activada"

    elif nivel_agua >= sensor.Nivel_Max:
        bomba_encendida = "No activada"

    elif modo == "Automatico":

        if nivel_agua < sensor.Nivel_Min:
            bomba_encendida = "Activada"

        elif nivel_agua >= nivel_objetivo:
            bomba_encendida = "No activada"

    if bomba_encendida == "Activada":
        encender_bomba()

    elif bomba_encendida == "No activada":
        apagar_bomba()

    return bomba_encendida


# Servomotor

servomotor = PWM(Pin(2), freq = 50)

def mover_servomotor(grados):
    valor = int(26 + (grados / 180) * 102)
    servomotor.duty(valor)

def abrir_valvula():
    mover_servomotor(90)

def cerrar_valvula():
    mover_servomotor(0)


# Control de la valvula

def controlar_valvula(valvula_abierta):

    if valvula_abierta == "Abierta":
        abrir_valvula()

    elif valvula_abierta == "Cerrada":
        cerrar_valvula()
