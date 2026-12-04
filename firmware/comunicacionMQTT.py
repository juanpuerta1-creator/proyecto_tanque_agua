import network
import json
from time import sleep
from umqtt.simple import MQTTClient

Broker = "broker.hivemq.com"
Puerto = 1883
Cliente_ID = "acuarella-esp32-478704980156509185"

Topic_datos = "Acuarella/Mediciones"
Topic_control = "Acuarella/ControlActuadores"

ordeneres_recibidas = {}


def conectar_wifi():
    wifi = network.WLAN(network.STA_IF)
    wifi.active(True)

    if not wifi.isconnected():
        print("Estableciendo conexion WIFI...")
        wifi.connect("Wokwi-GUEST", "")

        for intento in range(40):
            if wifi.isconnected():
                break

            sleep(1)

    if wifi.isconnected():
        print("Conexion WIFI establecida correctamente")
        print("Direccion IP: ", wifi.ifconfig()[0])
    else:
        print("No se pudo establecer conexion")

    return wifi


# Recibir instrucciones de la interfaz

def recibir_ordenes(topic, mensaje):
    try:
        orden = json.loads(mensaje.decode())
        if isinstance(orden, dict):
            ordeneres_recibidas.update(orden)
            print("La orden ha sido recibida:", orden)
        else:
            print("Orden incorrecta")

    except ValueError as error:
        print("Se ha producido un error al recibir la orden:", error)


def conectar_mqtt():
    cliente = MQTTClient(
        Cliente_ID,
        Broker,
        port=Puerto
    )

    try:
        print("Estableciendo conexion MQTT...")
        cliente.set_callback(recibir_ordenes)
        cliente.connect()
        cliente.subscribe(Topic_control.encode())

        print("Conexion MQTT establecida correctamente")
        print("Suscripcion al topic de control establecida")

        return cliente

    except OSError as error:
        print("Error de conexion MQTT:", error)

        return None


# Enviar datos del tanque
def enviar_datos(cliente, datos):
    if cliente is not None:
        try:
            mensaje = json.dumps(datos)
            cliente.publish(Topic_datos, mensaje)

            print("Datos enviados correctamente")

        except OSError as error:
            print("Error al enviar los datos", error)


# Verificar instrucciones recibidas

def verificar_instrucciones(cliente):
    if cliente is not None:
        try:
            cliente.check_msg()

        except OSError as error:
            print("Error al verificar las instrucciones", error)

    ordenes = ordeneres_recibidas.copy()
    ordeneres_recibidas.clear()

    return ordenes