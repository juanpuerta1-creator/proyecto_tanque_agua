# Acuarella: sistema de monitoreo y control de un tanque de agua

Proyecto académico de **Programación 2** — **Universidad Tecnológica de Pereira**.  
Profesor: **Juan Pablo Tabares Cardona**.  
Integrantes: **Juan Esteban Puerta** y **Omar Eduardo Riascos Marulanda**.

Acuarella es un prototipo basado en una **ESP32** y una aplicación de escritorio en **Python con Flet**. El repositorio reúne el firmware para leer sensores y manejar salidas, y una interfaz gráfica que presenta información del tanque y prepara controles mediante MQTT.

El proyecto contempla estas funciones principales:

1. **Mide el nivel del agua** mediante un sensor ultrasónico HC-SR04 y calcula un porcentaje de llenado.
2. **Lee la temperatura del agua** mediante un sensor DS18B20; esta lectura está implementada en un módulo independiente del ciclo principal del firmware.
3. **Indica y controla el estado del tanque** mediante LEDs, un buzzer, un relé para la bomba y un servomotor para la válvula. La interfaz también contiene controles para enviar órdenes por MQTT.

## Organización del repositorio

| Carpeta o archivo | Contenido | Entrega |
|---|---|---|
| [`interfaz_proyecto_tanque_agua/`](interfaz_proyecto_tanque_agua/) | Aplicación de escritorio desarrollada con Flet, gráficas, controles y módulo MQTT. | Interfaz gráfica |
| [`firmware/`](firmware/) | Archivos MicroPython para la ESP32, sensores, indicadores y actuadores. | Firmware |
| [`.gitignore`](.gitignore) | Archivos y carpetas que Git debe ignorar. | — |

> **Aviso sobre la integración:** la interfaz está configurada para conectarse a un broker MQTT, recibir mediciones y publicar órdenes. Sin embargo, en los archivos del firmware incluidos en este repositorio no está programada la conexión MQTT. Por eso, todavía no se puede afirmar que la interfaz y la ESP32 intercambien datos y órdenes de forma completa. Además, `firmware/main.py` intenta mostrar `temperatura_agua` sin definir esa variable ni importar el módulo `temperatura`.

---

# Interfaz gráfica

## Descripción

La interfaz está desarrollada en **Python con Flet**. Su ventana principal organiza la información en cuatro apartados: vista general, tanques, historial y alertas. Presenta el nivel y volumen del agua, la temperatura, el estado de la bomba y la válvula, gráficas y recomendaciones de mantenimiento. En el apartado de tanques incluye controles para seleccionar el modo de operación, cambiar el nivel objetivo y enviar órdenes para la bomba y la válvula.

El archivo `interfaz_proyecto_tanque_agua/main.py` inicia la aplicación y establece valores iniciales de ejemplo, entre ellos un nivel de 56 %, una temperatura de 24 °C y una capacidad de 20 000 litros. La aplicación también intenta recibir actualizaciones mediante MQTT. Por tanto, esos valores iniciales no deben confundirse con mediciones reales tomadas por la ESP32.

## Cómo ejecutarla

### Requisitos

- Python instalado en el computador.
- Conexión a internet para instalar las dependencias y para conectarse al broker MQTT.
- Las bibliotecas `flet`, `flet-charts` y `paho-mqtt`.

El repositorio no incluye un archivo `requirements.txt` ni especifica versiones de las bibliotecas. Los siguientes comandos instalan las dependencias sin fijar versiones.

### En Windows (PowerShell)

Abre una terminal en la carpeta principal del repositorio y ejecuta:

```powershell
cd interfaz_proyecto_tanque_agua
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install flet flet-charts paho-mqtt
python main.py
```

Si PowerShell impide activar el entorno virtual por la política de ejecución, puedes ejecutar los comandos sin activar el entorno, usando directamente el intérprete del entorno virtual:

```powershell
.\.venv\Scripts\python.exe -m pip install flet flet-charts paho-mqtt
.\.venv\Scripts\python.exe main.py
```

> **Importante:** ejecuta `main.py` desde la carpeta `interfaz_proyecto_tanque_agua`, porque los módulos de la interfaz se importan por sus nombres de archivo, por ejemplo `from colores import Colores`.

## Recorrido sugerido para probar la interfaz

1. Ejecuta `main.py` y observa la **Vista general**, donde aparecen las tarjetas de información, la representación del tanque, la temperatura, las gráficas y los avisos.
2. Selecciona **Tanques** en la barra lateral para revisar el panel de temperatura y los controles de bomba, válvula, modo y nivel objetivo.
3. Cambia entre los modos automático y manual y observa cómo se habilitan o deshabilitan algunos controles.
4. Entra en **Historial** para consultar las gráficas de nivel y temperatura.
5. Abre **Alertas** para revisar la clasificación del nivel y el panel de mantenimiento.

Las órdenes de los controles se publican mediante MQTT. Para que actúen sobre una ESP32 real, primero debe completarse la recepción de esas órdenes en el firmware.

## Pantallas y funciones

| Sección | Qué muestra o permite hacer |
|---|---|
| **Vista general** | Tarjetas con nivel, volumen y estado de la bomba; visualización del tanque; panel de temperatura; gráfica y avisos. |
| **Tanques** | Información del tanque, temperatura, estado de bomba y válvula, selector de modo, control del nivel objetivo y botones de actuadores. |
| **Historial** | Gráficas de evolución del nivel de agua y de la temperatura. |
| **Alertas** | Clasificación del nivel de agua y panel de ciclos de mantenimiento. |

### Capturas de pantalla

Las imágenes incluidas actualmente en `interfaz_proyecto_tanque_agua/assets/` son recursos gráficos (logo, banner y perfil), no capturas de las cuatro pantallas de la aplicación. Para completar esta sección de la entrega, agrega capturas reales en una carpeta `docs/interfaz/` y enlázalas aquí con rutas relativas. Por ejemplo:

```markdown
![Vista general de Acuarella](docs/interfaz/vista_general.png)
![Controles del tanque](docs/interfaz/tanques.png)
![Historial de mediciones](docs/interfaz/historial.png)
![Panel de alertas](docs/interfaz/alertas.png)
```

No se incluyen imágenes de pantalla ficticias ni enlaces a archivos que todavía no existen.

## Arquitectura de la interfaz y conceptos de programación

La aplicación está organizada en módulos funcionales. `main.py` actúa como punto de entrada y coordina las vistas; los demás archivos contienen funciones que construyen componentes específicos. La interfaz se compone de controles de Flet, como contenedores, textos, tarjetas, botones, controles deslizantes y gráficas.

### Organización por responsabilidades

| Parte | Archivos | Responsabilidad |
|---|---|---|
| Ventana y navegación | `main.py`, `barra_lateral.py`, `encabezado.py` | Crear la ventana, construir el menú y cambiar entre las cuatro vistas. |
| Visualización | `tanque.py`, `panel_temperatura.py`, `tarjetas.py`, `grafica.py` | Representar el tanque, mostrar indicadores y construir gráficas. |
| Alertas y mantenimiento | `alertas.py` | Clasificar el nivel y presentar avisos y recomendaciones. |
| Controles | `control_tanque.py` | Crear controles de modo, nivel objetivo, bomba y válvula. |
| Comunicación | `comunicacionMQTT.py` | Conectarse al broker, recibir mensajes JSON y publicar órdenes. |
| Estilos y recursos | `colores.py`, `assets/` | Centralizar colores y almacenar imágenes utilizadas por la interfaz. |

### Conceptos que se identifican en el código

| Concepto | Dónde se observa |
|---|---|
| **Modularidad** | La aplicación separa las responsabilidades en archivos como `grafica.py`, `alertas.py`, `tanque.py` y `control_tanque.py`. |
| **Composición de componentes** | Funciones como `vista_general()` y `vista_tanques()` en `main.py` reúnen componentes construidos por otros módulos. |
| **Eventos** | `main.py` utiliza eventos `on_click` para la navegación. `control_tanque.py` utiliza `on_click`, `on_change` y `on_change_end` para responder a los controles. |
| **Actualización periódica** | La tarea asíncrona `actualizar_datos()` en `main.py` consulta la información y actualiza la vista; registra mediciones cada cinco segundos. |
| **Límite de valores** | `tanque.py` limita el nivel visual al intervalo de 0 a 100 %. `panel_temperatura.py` limita el ancho de la barra indicadora. |
| **Comunicación mediante JSON** | `comunicacionMQTT.py` convierte los mensajes recibidos de JSON a diccionarios y las órdenes de diccionarios a JSON. |

**Alcance de la programación orientada a objetos:** en los archivos revisados no se identifican clases propias creadas para aplicar herencia o polimorfismo. La interfaz está construida principalmente mediante funciones y controles de Flet. Por esa razón, no se atribuyen esos conceptos al proyecto.

## Estructura del código de la interfaz

```text
interfaz_proyecto_tanque_agua/
├── assets/
│   ├── IconoBanner.png       Imagen del encabezado
│   ├── Logo.png              Logotipo de la aplicación
│   └── Perfil.png            Imagen de perfil
├── alertas.py                Alertas de nivel y mantenimiento
├── barra_lateral.py         Opciones de navegación y perfil
├── colores.py               Diccionario de colores de la interfaz
├── comunicacionMQTT.py      Conexión, recepción y envío MQTT
├── control_tanque.py        Controles de modo, bomba y válvula
├── encabezado.py            Encabezados de la aplicación
├── grafica.py               Registro y gráficas de mediciones
├── main.py                  Ventana principal y navegación
├── panel_temperatura.py     Indicador de temperatura
├── tanque.py                Representación gráfica del tanque
└── tarjetas.py              Tarjetas de información reutilizables
```

## Comunicación de la interfaz con el firmware

El módulo `comunicacionMQTT.py` configura la conexión de la interfaz con el broker público `broker.hivemq.com`, en el puerto `1883`.

| Dato | Configuración en el código |
|---|---|
| Broker | `broker.hivemq.com` |
| Puerto | `1883` |
| Identificador del cliente | `acuarella-interfaz-478704980156509185` |
| Tópico de recepción | `Acuarella/Mediciones` |
| Tópico de publicación | `Acuarella/ControlActuadores` |

### Datos que la interfaz espera recibir

En `main.py`, la tarea `actualizar_datos()` busca estas claves en los datos recibidos:

```json
{
  "nivel": 56.0,
  "temperatura": 24.0,
  "ciclos": 1,
  "ciclos_maximos": 5,
  "bomba": "No activada",
  "valvula": "Cerrada",
  "modo": "Automatico",
  "nivel_objetivo": 90
}
```

Este objeto muestra la estructura esperada por la interfaz; sus valores son ilustrativos y no constituyen una medición real.

### Órdenes que la interfaz puede publicar

`control_tanque.py` utiliza `comunicacionMQTT.enviar_instrucciones()` para publicar órdenes. Según el control utilizado, los mensajes pueden tener esta estructura:

```json
{"modo": "Manual"}
```

```json
{"nivel_objetivo": 75}
```

```json
{"bomba": "Activada"}
```

```json
{"valvula": "Abierta"}
```

El firmware debe suscribirse a `Acuarella/ControlActuadores`, interpretar estas claves y ejecutar las acciones. Esa parte no aparece implementada en los archivos actuales de `firmware/`.

## Integración pendiente entre interfaz y dispositivo

La conexión MQTT está desarrollada del lado de la interfaz, pero no del lado del firmware. Para completar la integración se necesita, como mínimo:

1. Configurar la conexión Wi-Fi y el cliente MQTT en el firmware de la ESP32.
2. Suscribirse al tópico `Acuarella/ControlActuadores` y procesar las órdenes recibidas.
3. Publicar en `Acuarella/Mediciones` las mediciones y estados con las claves que espera `main.py`.
4. Integrar la lectura de `temperatura.py` al ciclo principal y definir correctamente `temperatura_agua`.
5. Probar el intercambio de mensajes y verificar que los estados mostrados correspondan a los estados físicos.

---

# Firmware para ESP32

## Simulación en Wokwi

El proyecto cuenta con una simulación en Wokwi:

[**Abrir simulación de Acuarella en Wokwi**](https://wokwi.com/projects/478704980156509185)

La simulación permite revisar el montaje del circuito. El comportamiento descrito a continuación corresponde a los archivos MicroPython que se encuentran en la carpeta `firmware/` de este repositorio.

## Componentes electrónicos

| Componente | Función en el proyecto |
|---|---|
| ESP32 | Ejecuta el programa y controla las entradas y salidas. |
| Sensor ultrasónico HC-SR04 | Mide la distancia entre el sensor y la superficie del agua. |
| Sensor de temperatura DS18B20 | Mide la temperatura mediante el bus OneWire. |
| Módulo relé | Conmuta la alimentación de la bomba mediante una salida del ESP32. |
| Bomba de agua | Se utiliza para llenar el tanque. |
| Servomotor | Acciona el mecanismo de la válvula. |
| LED rojo | Indica nivel por debajo del mínimo. |
| LED verde | Indica nivel dentro del intervalo normal. |
| LED amarillo | Indica el estado restante, incluido el nivel por encima del máximo. |
| Buzzer | Emite una señal sonora para los estados de advertencia. |

## Conexiones configuradas en el código

La siguiente tabla muestra los GPIO definidos en los módulos del firmware. No reemplaza el diagrama eléctrico del montaje.

| Componente | Pin del componente | Pin ESP32 configurado | Uso en el código |
|---|---|---:|---|
| HC-SR04 | TRIG | GPIO 19 | Salida para generar el pulso de medición. |
| HC-SR04 | ECHO | GPIO 18 | Entrada para medir el pulso de retorno. |
| Relé de la bomba | Entrada de control | GPIO 26 | Salida digital. |
| Servomotor | Señal | GPIO 2 | PWM a 50 Hz. |
| Buzzer | Señal | GPIO 27 | PWM. |
| LED rojo | Ánodo/señal | GPIO 32 | Salida digital. |
| LED amarillo | Ánodo/señal | GPIO 33 | Salida digital. |
| LED verde | Ánodo/señal | GPIO 25 | Salida digital. |
| DS18B20 | Datos (DQ) | GPIO 4 | Bus OneWire. |

**Precaución eléctrica:** el pin ECHO de un HC-SR04 convencional puede entregar 5 V, mientras que la ESP32 trabaja con entradas de 3,3 V. Antes de conectar el sensor, se debe adaptar el nivel de voltaje de ECHO. También se deben respetar las necesidades de alimentación y protección de la bomba, el relé y el servomotor. El código no especifica los valores de resistencias ni el esquema eléctrico completo; verifica esos detalles en el montaje antes de conectar el hardware.

## Diagrama de arquitectura

El diagrama representa las conexiones funcionales contempladas por el proyecto. La comunicación MQTT entre el firmware y la aplicación aparece como **pendiente**, porque no está implementada en los archivos actuales del firmware.

```mermaid
flowchart LR
    HC[Sensor ultrasónico HC-SR04] --> ESP[ESP32 / firmware MicroPython]
    DS[Sensor de temperatura DS18B20] --> ESP
    ESP --> REL[Relé y bomba]
    ESP --> SER[Servomotor / válvula]
    ESP --> LED[LEDs indicadores]
    ESP --> BUZ[Buzzer]
    APP[Interfaz Flet] -. "MQTT pendiente en firmware" .-> BROKER[(Broker HiveMQ)]
    BROKER -. "MQTT pendiente en firmware" .-> ESP
```

## Funcionamiento del firmware

### Medición del nivel

En `sensor.py` se configura el HC-SR04 con TRIG en GPIO 19 y ECHO en GPIO 18. La función `medir_distancia()` genera el pulso de activación y mide la duración del pulso de retorno con `time_pulse_us()`.

La duración se convierte en distancia en centímetros mediante la expresión:

\[
\text{distancia} = \frac{\text{tiempo} \times 0.0343}{2}
\]

El factor `0.0343` corresponde a la velocidad aproximada del sonido expresada en centímetros por microsegundo, y la división entre dos considera el recorrido de ida y vuelta del sonido.

Después, `medir_nivel()` calcula el porcentaje con la altura de referencia definida en el código:

\[
\text{nivel} = \frac{\text{Altura\_Tanque} - \text{distancia}}{\text{Altura\_Tanque}} \times 100
\]

El resultado se limita al intervalo de 0 a 100 %. En el archivo `sensor.py`, `Altura_Tanque` vale 100, `Nivel_Min` vale 20 y `Nivel_Max` vale 90.

### Estados e indicadores

`estado.py` contiene `mostrar_estado(nivel_agua)`, que compara el nivel con los límites configurados:

| Condición del nivel | Estado indicado | Salidas |
|---|---|---|
| Menor que 20 % | Nivel bajo | LED rojo y buzzer activo. |
| Desde 20 % hasta 90 % | Nivel normal | LED verde y buzzer silenciado. |
| Mayor que 90 % | Nivel por encima del máximo | LED amarillo y buzzer activo. |

### Control de la bomba, la válvula y el mantenimiento

En `firmware/main.py`, el ciclo principal consulta el nivel del agua. Si el nivel es menor que cero, apaga la bomba y ordena cerrar la válvula. Si el nivel está por debajo de `Nivel_Min`, marca la bomba como activada. Cuando el nivel supera `Nivel_Max` y la bomba estaba activada, aumenta el contador de ciclos y cambia el estado lógico de la bomba a desactivada.

El módulo `actuadores.py` configura el relé de la bomba en GPIO 26 y el servomotor en GPIO 2. La función `abrir_valvula()` mueve el servo a 90 grados y `cerrar_valvula()` lo mueve a 0 grados. En el `main.py` actual se utiliza la función de cierre en la condición de error, pero no se llama a `abrir_valvula()` en el ciclo normal.

El contador de ciclos se compara con `ciclos_maximo`, definido como 5 en `estado.py`, para mostrar una recomendación de limpieza. La recomendación no equivale a una medición de suciedad: se basa en el número de ciclos registrado por el programa.

## Estructura del código del firmware

```text
firmware/
├── main.py          Ciclo principal y lógica de activación de la bomba
├── sensor.py        Lectura de distancia y cálculo del nivel
├── temperatura.py   Lectura del sensor DS18B20
├── actuadores.py    Control del relé y del servomotor
├── estado.py        Clasificación del nivel y control de indicadores
├── leds.py          Funciones para encender y apagar los LEDs
└── buzzer.py        Activación y silenciamiento del buzzer
```

### Responsabilidad de cada archivo

| Archivo | Qué realiza |
|---|---|
| `main.py` | Coordina el ciclo del firmware, consulta el nivel, actualiza el estado de la bomba y cuenta ciclos. |
| `sensor.py` | Configura el HC-SR04, mide la distancia y calcula el porcentaje del nivel. |
| `temperatura.py` | Busca el DS18B20 conectado al GPIO 4 y obtiene la temperatura en grados Celsius. |
| `actuadores.py` | Enciende y apaga la bomba mediante el relé y posiciona el servomotor de la válvula. |
| `estado.py` | Compara el nivel con los límites y solicita las señales visuales y sonoras correspondientes. |
| `leds.py` | Controla individualmente los LEDs rojo, amarillo y verde. |
| `buzzer.py` | Genera una señal PWM o silencia el buzzer. |

## Cómo ejecutar el firmware

### En Wokwi

1. Abre el [proyecto de Acuarella en Wokwi](https://wokwi.com/projects/478704980156509185).
2. Revisa que los componentes y sus conexiones coincidan con los GPIO indicados en la tabla.
3. Inicia la simulación y observa el comportamiento del circuito.
4. Si vas a usar los archivos de este repositorio en lugar del código ya cargado en Wokwi, copia los módulos de `firmware/` al proyecto y verifica que la configuración de pines coincida.

### En una ESP32 física

1. Prepara la ESP32 con una versión de MicroPython compatible con los módulos utilizados.
2. Conecta los componentes de acuerdo con el circuito y la tabla de GPIO, teniendo en cuenta las precauciones de voltaje y alimentación.
3. Copia los archivos de la carpeta `firmware/` a la ESP32 con una herramienta compatible con MicroPython.
4. Ejecuta `main.py` desde el entorno utilizado para trabajar con la placa.
5. Verifica primero las lecturas del sensor y el funcionamiento de los indicadores antes de conectar la bomba y otros actuadores de potencia.

Estas instrucciones describen el procedimiento general. El repositorio no incluye un archivo de configuración de la placa ni un instructivo específico de carga para una herramienta determinada.

## Limitaciones y aspectos por completar

- **Comunicación MQTT en el firmware:** la interfaz tiene conexión y tópicos configurados, pero el firmware no se suscribe ni publica mensajes. Se debe implementar para integrar ambas partes.
- **Lectura de temperatura en el ciclo principal:** `temperatura.py` contiene la función de lectura, pero `firmware/main.py` no importa el módulo. Además, intenta imprimir `temperatura_agua` sin haber definido la variable.
- **Respuesta inválida del sensor ultrasónico:** `medir_distancia()` puede devolver `None` cuando no obtiene un pulso válido. `medir_nivel()` debe comprobar ese resultado antes de realizar operaciones matemáticas.
- **Apertura de la válvula:** la función está definida en `actuadores.py`, pero no se utiliza en el flujo actual de `firmware/main.py`.
- **Parámetros físicos del tanque:** el firmware utiliza una altura de referencia de 100 para calcular el porcentaje, mientras que la interfaz representa el tanque con una altura visual de 4,0 m y muestra una capacidad de 20 000 litros. Estos valores deben calibrarse para que correspondan al tanque real.
- **Datos iniciales de la interfaz:** el programa comienza con valores de ejemplo. Se deben distinguir de los datos recibidos desde el dispositivo.
- **Persistencia del historial:** `grafica.py` conserva hasta 20 registros en memoria por gráfica. El código revisado no implementa almacenamiento permanente en una base de datos.
- **Seguridad MQTT:** la interfaz utiliza un broker público y el puerto 1883. Para un uso real se deben evaluar autenticación, privacidad y protección de los mensajes.
- **Dependencias:** no se incluye `requirements.txt`, por lo que no quedan registradas las versiones utilizadas para ejecutar la interfaz.

---

## Parámetros principales del proyecto

| Parámetro | Valor en el código | Archivo |
|---|---:|---|
| Altura de referencia del cálculo del nivel | 100 | `firmware/sensor.py` |
| Nivel mínimo | 20 % | `firmware/sensor.py` |
| Nivel máximo | 90 % | `firmware/sensor.py` |
| Ciclos para recomendar limpieza | 5 | `firmware/estado.py` |
| Altura visual máxima del tanque | 4,0 m | `interfaz_proyecto_tanque_agua/tanque.py` |
| Capacidad mostrada en la interfaz | 20 000 litros | `interfaz_proyecto_tanque_agua/main.py` |
| Registros conservados por gráfica | 20 | `interfaz_proyecto_tanque_agua/grafica.py` |
| Intervalo de registro de mediciones | 5 segundos | `interfaz_proyecto_tanque_agua/main.py` |
| Tiempo sin recepción para mostrar desconexión | Más de 10 segundos | `interfaz_proyecto_tanque_agua/main.py` |

## Créditos y recursos

- Simulación: [Acuarella en Wokwi](https://wokwi.com/projects/478704980156509185).
- Aplicación gráfica: [Flet](https://flet.dev/).
- Cliente MQTT de Python: [Paho MQTT](https://eclipse.dev/paho/).
- Gráficas de la interfaz: biblioteca `flet_charts`.


