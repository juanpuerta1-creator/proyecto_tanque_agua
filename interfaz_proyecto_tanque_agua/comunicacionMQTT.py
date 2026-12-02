import paho
import paho.mqtt.client as mqtt
import json
from time import monotonic

# Configuracion MQTT

Broker = "broker.hivemq.com"
Puerto = 1883
Cliente_ID = "acuarella-interfaz-478704980156509185"

Topic_Datos = "acuarella/478704980156509185/datos"
Topic_Control = "acuarella/478704980156509185/control"

datos_recibidos = {}

ultima_recepcion = None

# Conexion broker

def conexion_establecida(cliente, userdata, flags, reason_code, properties):
    if reason_code == 0:
        print("Conexion MQTT establecida correctamente")
        cliente.subscribe(Topic_Datos)
    else:
        print("Error de conexion MQTT", reason_code)

# Recepcion de datos

def recibir_datos(cliente, userdata, mensaje):
    global ultima_recepcion

    try:
        datos = json.loads(mensaje.payload.decode())

        if isinstance(datos, dict):

            datos_recibidos.update(datos)

            ultima_recepcion = monotonic()

            print("Datos recibidos:", datos_recibidos)

    except ValueError as error:
        print("Error al recibir los datos:", error)

# Iniciar comunicacion MQTT

def conectar_mqtt():
    cliente = mqtt.Client(
        mqtt.CallbackAPIVersion.VERSION2,
        client_id = Cliente_ID
    )

    cliente.on_connect = conexion_establecida
    cliente.on_message = recibir_datos

    cliente.connect(Broker, Puerto, 60)
    cliente.loop_start()

    return cliente

# Enviar instrucciones al firmware

def enviar_instrucciones(cliente, orden):
    if cliente is not None and cliente.is_connected():
        try:
            mensaje = json.dumps(orden)
            resultado = cliente.publish(
                Topic_Control,
                mensaje
            )
            if resultado.rc == mqtt.MQTT_ERR_SUCCESS:
                print("La orden ha sido enviada", orden)
                return True
            else:
                print("Error al publicar la orden")
                return False

        except (OSError, ValueError, TypeError) as error:
            print("Error al enviar la orden:", error)
            return False

    else:
        print("No existe la conexion MQTT")
        return False
