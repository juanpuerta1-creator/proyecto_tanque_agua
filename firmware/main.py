import sensor
import estado
import actuadores
import temperatura
import comunicacionMQTT

#Variables

bomba_encendida = "No activada"
valvula_abierta = "Cerrada"
modo = "Automatico"
nivel_objetivo = 90
ciclos_limpieza = 0

actuadores.cerrar_valvula()

wifi = comunicacionMQTT.conectar_wifi()

cliente_mqtt = None

if wifi.isconnected():
    cliente_mqtt = comunicacionMQTT.conectar_mqtt()

while True:

    # Mediciones

    nivel_agua = sensor.medir_nivel()
    temperatura_agua = temperatura.medir_temperatura()

    # Estado anterior de la bomba

    estado_anterior = bomba_encendida

    # Recibir ordenes MQTT

    ordenes = comunicacionMQTT.verificar_instrucciones(cliente_mqtt)

    # Procesar instrucciones de la interfaz

    if "modo" in ordenes:
        if ordenes["modo"] in ["Automatico", "Manual"]:
            modo = ordenes["modo"]

    if "nivel_objetivo" in ordenes:
        valor = ordenes["nivel_objetivo"]

        if isinstance(valor, int) and not isinstance(valor, bool):
            if 25 <= valor <= 90:
                nivel_objetivo = valor

    if "bomba" in ordenes:
        if modo == "Manual":
            if ordenes["bomba"] in ["Activada", "No activada"]:
                bomba_encendida = ordenes["bomba"]

    if "valvula" in ordenes:
        if ordenes["valvula"] in ["Abierta", "Cerrada"]:
            valvula_abierta = ordenes["valvula"]

    # Control de la bomba

    bomba_encendida = actuadores.controlar_bomba(
        nivel_agua, nivel_objetivo, modo, bomba_encendida
    )

    # Control de la valvula

    if nivel_agua < 0:
        valvula_abierta = "Cerrada"

    actuadores.controlar_valvula(valvula_abierta)

    # Contador de ciclos

    ciclos_limpieza = estado.contar_ciclos(
        nivel_agua, nivel_objetivo, modo,
        estado_anterior, bomba_encendida, ciclos_limpieza
    )

    # Informacion del tanque

    print(f"Nivel actual: {nivel_agua:.2f}%")
    print(f"Nivel objetivo: {nivel_objetivo}%")
    print(f"Modo de funcionamiento: {modo}")
    print(f"Estado de la bomba: {bomba_encendida}")
    print(f"Estado de la valvula: {valvula_abierta}")
    print(f"Ciclos de limpieza: {ciclos_limpieza}")

    if temperatura_agua is not None:
        print(f"Temperatura del agua: {temperatura_agua:.1f} °C")

    else:
        print("No se detecta el sensor de temperatura.")

    # Alertas y mantenimiento

    estado.mostrar_estado(nivel_agua)
    estado.verificar_limpieza(ciclos_limpieza)

    # Datos del tanque

    datos = {
        "nivel": nivel_agua,
        "temperatura": temperatura_agua,
        "bomba": bomba_encendida,
        "valvula": valvula_abierta,
        "modo": modo,
        "nivel_objetivo": nivel_objetivo,
        "ciclos": ciclos_limpieza,
        "ciclos_maximos": estado.ciclos_maximo
    }

    # Envio de datos

    comunicacionMQTT.enviar_datos(cliente_mqtt, datos)

    print("----------------------------------------")
