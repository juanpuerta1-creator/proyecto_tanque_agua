# Acuarella -- Sistema de monitoreo y control de un tanque de agua

## 1. Descripción del proyecto

**Acuarella** es un proyecto de monitoreo y control de un tanque de
agua. Su propósito es medir el nivel del agua, mostrar información del
tanque en una interfaz gráfica y permitir la supervisión de elementos
como la bomba y la válvula.

El repositorio está organizado en dos partes principales:

-   **`firmware/`**: contiene los módulos destinados a ejecutarse en el
    microcontrolador ESP32 mediante MicroPython. Incluye la lectura del
    sensor ultrasónico y del sensor de temperatura, el manejo de los
    indicadores luminosos, el buzzer y los actuadores.
-   **`interfaz_proyecto_tanque_agua/`**: contiene la aplicación de
    escritorio desarrollada con Flet. Presenta los datos del tanque,
    gráficas, alertas y controles. También contiene el módulo de
    comunicación MQTT.

> **Importante sobre el estado actual del código:** la interfaz está
> preparada para recibir y enviar información mediante MQTT, pero en los
> archivos de `firmware/` incluidos en este repositorio todavía no
> aparece implementada esa comunicación. Además, `firmware/main.py`
> utiliza `temperatura_agua` sin definirla ni importar el módulo
> `temperatura`. Por eso, la integración completa entre el ESP32 y la
> interfaz requiere completar y probar esos puntos antes de considerar
> que el sistema funciona de extremo a extremo.

## 2. Objetivos y funcionalidades contempladas

El proyecto busca:

1.  Medir la distancia entre el sensor ultrasónico y la superficie del
    agua.
2.  Convertir esa distancia en un porcentaje de nivel de agua.
3.  Utilizar límites de nivel mínimo y máximo para determinar el estado
    del tanque.
4.  Controlar una bomba mediante un relé y una válvula mediante un
    servomotor.
5.  Indicar el estado del tanque mediante LEDs y una alarma sonora.
6.  Obtener la temperatura del agua con un sensor DS18B20.
7.  Mostrar nivel, volumen, temperatura y estado de los actuadores en
    una interfaz gráfica.
8.  Consultar gráficas históricas y alertas de mantenimiento.
9.  Enviar órdenes desde la interfaz a través de MQTT.

Las funcionalidades 7 a 9 están desarrolladas en la aplicación gráfica;
para que reflejen y controlen el hardware en tiempo real, el firmware
debe intercambiar los mensajes MQTT con la interfaz.

## 3. Tecnologías y herramientas utilizadas

  -----------------------------------------------------------------------
  Tecnología o herramienta            Uso dentro del proyecto
  ----------------------------------- -----------------------------------
  Python                              Lenguaje utilizado para desarrollar
                                      la aplicación gráfica.

  MicroPython                         Entorno de programación previsto
                                      para ejecutar el firmware en el
                                      ESP32.

  ESP32                               Microcontrolador al que se conectan
                                      los sensores y actuadores.

  Flet                                Biblioteca utilizada para construir
                                      la interfaz gráfica.

  Flet Charts (`flet_charts`)         Biblioteca utilizada para
                                      representar gráficas de líneas.

  Paho MQTT (`paho-mqtt`)             Cliente MQTT utilizado por la
                                      interfaz para conectarse al broker,
                                      recibir mediciones y publicar
                                      órdenes.

  MQTT                                Protocolo de mensajería utilizado
                                      como mecanismo de comunicación
                                      previsto entre la interfaz y el
                                      firmware.

  JSON                                Formato utilizado para estructurar
                                      los mensajes MQTT.

  Wokwi                               Plataforma de simulación del
                                      circuito.
  -----------------------------------------------------------------------

### Enlace de simulación

[Simulación del proyecto en
Wokwi](https://wokwi.com/projects/478704980156509185)

### Librerías del firmware

Los módulos del firmware utilizan las bibliotecas disponibles en
MicroPython:

-   `machine`: configuración y control de pines, PWM y medición de
    pulsos.
-   `time`: pausas y temporizaciones.
-   `onewire`: comunicación OneWire con el sensor de temperatura.
-   `ds18x20`: lectura del sensor digital DS18B20.

### Librerías de la interfaz

-   `flet`: construcción de ventanas, controles, botones, textos,
    contenedores y navegación.
-   `flet_charts`: creación de gráficas.
-   `paho.mqtt.client`: conexión y mensajería MQTT.
-   `json`: conversión de mensajes JSON a diccionarios de Python y
    viceversa.
-   `datetime`: obtención de la hora para registrar las mediciones.
-   `time.monotonic`: medición de intervalos de tiempo para registrar
    datos y comprobar la conexión.
-   `asyncio`: ejecución de la tarea asíncrona que actualiza los datos
    de la interfaz.

El repositorio no incluye un archivo de dependencias
(`requirements.txt`) ni fija versiones de estas bibliotecas. Por tanto,
las versiones deben instalarse y comprobarse de acuerdo con la versión
de Python y Flet que se utilice.

## 4. Componentes electrónicos

  -----------------------------------------------------------------------
  Componente                          Función en el proyecto
  ----------------------------------- -----------------------------------
  ESP32                               Ejecuta el firmware y gestiona las
                                      entradas y salidas.

  Sensor ultrasónico HC-SR04          Mide la distancia desde el sensor
                                      hasta la superficie del agua.

  Sensor de temperatura DS18B20       Permite medir la temperatura del
                                      agua mediante comunicación OneWire.

  Módulo relé                         Permite accionar la bomba desde una
                                      salida digital del ESP32.

  Bomba de agua                       Realiza el llenado del tanque
                                      cuando se activa.

  Servomotor                          Representa el mecanismo de apertura
                                      y cierre de la válvula.

  LEDs rojo, amarillo y verde         Indican visualmente el estado del
                                      nivel del agua.

  Buzzer                              Genera una señal sonora de
                                      advertencia.
  -----------------------------------------------------------------------

### Pines configurados en el firmware

  Elemento             Pin ESP32 Configuración en el código
  ------------------ ----------- ----------------------------
  TRIG del HC-SR04       GPIO 19 Salida digital
  ECHO del HC-SR04       GPIO 18 Entrada digital
  Relé de la bomba       GPIO 26 Salida digital
  Servomotor              GPIO 2 PWM a 50 Hz
  Buzzer                 GPIO 27 PWM
  LED rojo               GPIO 32 Salida digital
  LED amarillo           GPIO 33 Salida digital
  LED verde              GPIO 25 Salida digital
  DS18B20                 GPIO 4 Bus OneWire

**Precaución de conexión:** el pin ECHO del HC-SR04 puede entregar una
señal de 5 V. Antes de conectarlo al ESP32 se debe adaptar el nivel de
voltaje para no superar el máximo admitido por sus entradas. La conexión
eléctrica de bomba, relé y alimentación también debe realizarse con las
protecciones correspondientes.

## 5. Organización de carpetas y archivos

``` text
proyecto_tanque_agua/
│
├── firmware/
│   ├── actuadores.py
│   ├── buzzer.py
│   ├── estado.py
│   ├── leds.py
│   ├── main.py
│   ├── sensor.py
│   └── temperatura.py
│
├── interfaz_proyecto_tanque_agua/
│   ├── assets/
│   │   ├── IconoBanner.png
│   │   ├── Logo.png
│   │   └── Perfil.png
│   ├── alertas.py
│   ├── barra_lateral.py
│   ├── colores.py
│   ├── comunicacionMQTT.py
│   ├── control_tanque.py
│   ├── encabezado.py
│   ├── grafica.py
│   ├── main.py
│   ├── panel_temperatura.py
│   ├── tanque.py
│   └── tarjetas.py
│
├── .gitignore
└── README.md
```

## 6. Explicación del firmware (`firmware/`)

Esta carpeta reúne los módulos de bajo nivel que configuran los pines
del ESP32 y realizan las operaciones relacionadas con sensores,
indicadores y actuadores.

### `main.py` -- Programa principal del firmware

Es el archivo que organiza el ciclo principal del sistema. Importa los
módulos `sensor`, `estado` y `actuadores`, inicializa el estado de la
bomba y el contador de ciclos de limpieza, y ejecuta un ciclo continuo.

En cada iteración:

1.  Solicita el nivel de agua mediante `sensor.medir_nivel()`.
2.  Si el nivel es menor que cero, apaga la bomba y ordena cerrar la
    válvula como medida de precaución.
3.  Si el nivel está por debajo de `Nivel_Min`, marca la bomba como
    activada.
4.  Si el nivel supera `Nivel_Max` y la bomba estaba activada,
    incrementa el contador de ciclos y cambia el estado lógico de la
    bomba a desactivada.
5.  Enciende o apaga la bomba según el estado almacenado.
6.  Comprueba si se alcanzó el número de ciclos configurado para
    recomendar una limpieza.
7.  Llama a `estado.mostrar_estado(nivel_agua)` para actualizar LEDs y
    buzzer.

**Observación:** el archivo también intenta imprimir `temperatura_agua`,
pero esa variable no está definida en el archivo y no se importa ni se
llama a `temperatura.py`. Asimismo, el código actual no publica
mediciones por MQTT. Estas partes deben completarse para integrar el
firmware con la interfaz.

### `sensor.py` -- Medición del nivel del agua

Configura el sensor ultrasónico HC-SR04:

-   `trig`, GPIO 19, envía el pulso de activación.
-   `echo`, GPIO 18, recibe el pulso de respuesta.
-   `Altura_Tanque = 100` establece la altura de referencia usada en el
    cálculo.
-   `Nivel_Min = 20` define el límite mínimo.
-   `Nivel_Max = 90` define el límite máximo.

La función `medir_distancia()` genera la señal de disparo, mide la
duración del pulso de retorno mediante `time_pulse_us()` y convierte ese
tiempo en distancia en centímetros usando la velocidad aproximada del
sonido.

La función `medir_nivel()` utiliza la distancia obtenida para calcular
el porcentaje:

``` python
nivel_agua = (Altura_Tanque - distancia) / Altura_Tanque * 100
```

Después limita el resultado al intervalo de 0 a 100 %.

**Observación:** si el sensor no recibe un pulso válido,
`medir_distancia()` puede devolver `None`. El código actual no comprueba
ese caso antes de realizar la operación matemática en `medir_nivel()`.
Se debe añadir esa validación para evitar un error durante la ejecución.

### `temperatura.py` -- Lectura de temperatura

Configura el sensor digital DS18B20 conectado al GPIO 4. Para
comunicarse con él utiliza:

-   `onewire`, que establece el bus de comunicación.
-   `ds18x20`, que permite buscar el sensor, solicitar una conversión y
    leer el valor.

Al iniciar el módulo, `scan()` busca los sensores conectados. La función
`medir_temperatura()` comprueba si se encontró alguno; si no hay
sensores, devuelve `None`. Si existe uno, solicita una medición, espera
750 milisegundos y lee la temperatura en grados Celsius.

El módulo está creado, pero todavía debe integrarse desde
`firmware/main.py` para que su lectura forme parte del ciclo principal.

### `actuadores.py` -- Control de bomba y válvula

Contiene las salidas encargadas de controlar los actuadores:

-   Configura el relé en GPIO 26 como salida y lo inicia en valor `0`.
-   `encender_bomba()` coloca el relé en `1`.
-   `apagar_bomba()` coloca el relé en `0`.
-   Configura el servomotor en GPIO 2 mediante PWM a 50 Hz.
-   `mover_servomotor(grados)` convierte el ángulo recibido en un valor
    de ciclo de trabajo.
-   `abrir_valvula()` mueve el servomotor a 90 grados.
-   `cerrar_valvula()` lo mueve a 0 grados.

En el programa principal se utilizan las funciones de la bomba y el
cierre de la válvula en la condición de error. La apertura de la válvula
está definida en el módulo, pero no se invoca desde el `main.py` actual.

### `leds.py` -- Indicadores luminosos

Configura tres LEDs como salidas digitales:

-   Rojo: GPIO 32.
-   Amarillo: GPIO 33.
-   Verde: GPIO 25.

Incluye funciones para encender cada LED de manera individual, apagando
los otros dos para evitar que se indiquen varios estados
simultáneamente. También incluye `apagar_leds()` para apagar todos los
indicadores.

### `buzzer.py` -- Alarma sonora

Configura un buzzer mediante PWM en el GPIO 27. Al iniciar, establece el
ciclo de trabajo en cero para mantenerlo silenciado.

-   `sonar(frecuencia)` activa la señal PWM con el valor recibido.
-   `silenciar()` coloca el ciclo de trabajo en cero.

### `estado.py` -- Interpretación visual y sonora del nivel

Importa los módulos `sensor`, `leds` y `buzzer`. Define
`ciclos_maximo = 5` y contiene `mostrar_estado(nivel_agua)`, que compara
el nivel con los límites configurados:

-   Por debajo de `Nivel_Min`: enciende el LED rojo y activa el buzzer.
-   Entre el límite mínimo y el máximo: enciende el LED verde y silencia
    el buzzer.
-   En el caso restante: enciende el LED amarillo y activa el buzzer.

## 7. Explicación de la interfaz gráfica (`interfaz_proyecto_tanque_agua/`)

La interfaz está desarrollada con Flet. Su archivo principal es
`main.py`, que crea la ventana, organiza la navegación y utiliza los
demás módulos para construir cada sección.

### `main.py` -- Ventana principal y navegación

Es el punto de entrada de la aplicación gráfica. Configura el título,
los colores y el tamaño de la ventana. También inicia la conexión MQTT y
define los datos que utiliza la interfaz.

El archivo contiene cuatro vistas:

-   **Vista general:** muestra tarjetas con el nivel, volumen y estado
    de la bomba; incluye una representación visual del tanque, una
    gráfica de nivel, la temperatura, el mantenimiento y las alertas.
-   **Tanques:** presenta información detallada del tanque, el panel de
    temperatura y los controles de los actuadores.
-   **Historial:** muestra las gráficas de evolución del nivel y de la
    temperatura.
-   **Alertas:** presenta el estado del nivel y el panel de
    mantenimiento preventivo.

La función `mostrar_vista()` cambia el contenido principal según la
opción seleccionada en la barra lateral.

También contiene la tarea asíncrona `actualizar_datos()`. Esta consulta
los datos recibidos por MQTT, actualiza las variables de la interfaz,
registra mediciones cada cinco segundos y refresca la vista activa. Para
comprobar la conexión utiliza el tiempo de la última recepción: si no
han llegado datos muestra que está esperando; si pasan más de diez
segundos sin recibirlos, muestra desconectado.

En el código actual se inicializan valores de ejemplo (`nivel`,
`temperatura_agua`, `ciclos`, entre otros). Estos valores iniciales no
deben confundirse con mediciones reales del hardware.

### `comunicacionMQTT.py` -- Comunicación mediante MQTT

Este módulo configura la comunicación de la interfaz con un broker MQTT
público:

-   Broker: `broker.hivemq.com`.
-   Puerto: `1883`.
-   Identificador del cliente: `acuarella-interfaz-478704980156509185`.
-   Tema de recepción: `Acuarella/Mediciones`.
-   Tema de envío: `Acuarella/ControlActuadores`.

Sus funciones principales son:

-   `conexion_establecida()`: comprueba si la conexión fue exitosa y se
    suscribe al tema de mediciones.
-   `recibir_datos()`: decodifica el mensaje recibido, interpreta su
    contenido como JSON y actualiza el diccionario `datos_recibidos`.
-   `conectar_mqtt()`: crea el cliente, asigna las funciones de conexión
    y recepción, se conecta al broker e inicia el ciclo de red.
-   `enviar_instrucciones()`: convierte una orden a JSON y la publica en
    el tema de control.

El uso de un broker público significa que los mensajes se envían a un
servicio externo compartido. Para un despliegue real se deben evaluar la
privacidad, la autenticación y la seguridad de la comunicación.

### `control_tanque.py` -- Panel de control

Construye los controles gráficos relacionados con los actuadores.
Muestra el estado de la bomba y la válvula y permite:

-   Seleccionar el modo automático o manual.
-   Modificar el nivel objetivo mediante un control deslizante.
-   Enviar órdenes para activar o desactivar la bomba.
-   Enviar órdenes para abrir o cerrar la válvula.

Las órdenes se envían mediante
`comunicacionMQTT.enviar_instrucciones()`. Los botones de la bomba se
deshabilitan cuando el modo es automático y el control deslizante del
nivel objetivo también se deshabilita en modo manual.

Este módulo prepara y publica los mensajes desde la interfaz; el
firmware debe recibirlos y ejecutar las acciones correspondientes para
que tengan efecto sobre el hardware.

### `grafica.py` -- Registro y visualización de mediciones

Utiliza `flet_charts` para construir dos gráficas de líneas:

-   Evolución del nivel de agua, con referencias visuales de 20 % y 90
    %.
-   Evolución de la temperatura, con referencias visuales de 10 °C y 30
    °C.

La función `registrar_mediciones()` guarda el valor y la hora de cada
medición. Las listas conservan como máximo 20 registros; cuando se
supera ese límite, se elimina el registro más antiguo.

La gráfica de temperatura también calcula y presenta los valores mínimo
y máximo de los registros disponibles.

### `tanque.py` -- Representación visual del tanque

La función `crear_tanque(nivel, altura_maxima=4.0)` recibe el porcentaje
de agua, lo limita entre 0 y 100 y calcula la altura correspondiente.
Después construye contenedores de Flet para representar el tanque y el
agua en su interior.

La altura física representada por defecto es de 4 metros. El módulo
muestra el porcentaje de llenado y el rango operativo de 20 % a 90 %.

### `panel_temperatura.py` -- Panel de temperatura

La función `crear_panel_temperatura()` muestra la temperatura recibida,
una barra indicadora y un texto con su clasificación:

-   Menor de 18 °C: temperatura baja.
-   De 18 °C a 30 °C: temperatura normal.
-   Mayor de 30 °C: temperatura alta.

El ancho de la barra se calcula a partir de la temperatura y se limita
al intervalo visual de 0 a 100.

### `alertas.py` -- Alertas y mantenimiento preventivo

Contiene funciones para construir avisos visuales:

-   `crear_alertas()`: genera una tarjeta con icono, título y
    descripción.
-   `comprobar_alertas()`: clasifica el nivel como bajo, normal o alto
    según los límites de 20 % y 90 %.
-   `recomendacion_limpieza()`: genera una recomendación cuando los
    ciclos alcanzan el máximo indicado.
-   `panel_mantenimiento()`: muestra los ciclos completados, el progreso
    y los ciclos restantes para la limpieza recomendada.

### `tarjetas.py` -- Tarjetas de información

La función `crear_tarjeta()` crea componentes reutilizables que muestran
un título, un dato principal y un icono. Se utiliza para presentar
indicadores como nivel, volumen, estado de la bomba y temperaturas
mínima y máxima.

### `barra_lateral.py` -- Menú lateral

Contiene `crear_items()`, que construye cada opción del menú con su
icono y texto, y `cuenta_usuario()`, que muestra la imagen de perfil
junto con el nombre y el rol que recibe como parámetros.

La selección de cada opción se conecta desde `main.py` con la función
que cambia la vista.

### `encabezado.py` -- Encabezados

Contiene dos funciones:

-   `crear_encabezado()`: muestra el logo y el nombre Acuarella.
-   `encabezado_principal()`: presenta el título de monitoreo, el nombre
    del tanque, el indicador de conexión y la imagen del banner.

### `colores.py` -- Paleta de colores

Centraliza los colores de la interfaz en un diccionario llamado
`Colores`. Define tonos para el fondo, la barra lateral, las secciones,
los textos, el color turquesa y los indicadores de nivel mínimo y
máximo.

Al centralizar los colores, los diferentes módulos pueden utilizar la
misma paleta y mantener una apariencia visual consistente.

### Carpeta `assets/` -- Recursos gráficos

Contiene las imágenes utilizadas en la interfaz:

-   `Logo.png`: logotipo de Acuarella.
-   `IconoBanner.png`: imagen decorativa del encabezado principal.
-   `Perfil.png`: imagen mostrada en el apartado de usuario de la barra
    lateral.

## 8. Comunicación prevista entre el firmware y la interfaz

La interfaz utiliza MQTT para intercambiar información. En
`comunicacionMQTT.py` se configuran los siguientes temas:

  -------------------------------------------------------------------------------
  Tema MQTT                       Dirección               Propósito
  ------------------------------- ----------------------- -----------------------
  `Acuarella/Mediciones`          ESP32 → interfaz        Publicar los datos de
                                                          medición y estados del
                                                          sistema.

  `Acuarella/ControlActuadores`   Interfaz → ESP32        Enviar órdenes de
                                                          control.
  -------------------------------------------------------------------------------

### Estructura de datos que espera la interfaz

En `interfaz_proyecto_tanque_agua/main.py`, la tarea de actualización
consulta las siguientes claves del mensaje recibido:

``` json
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

Los valores anteriores son **un ejemplo de la estructura esperada**, no
una captura de datos reales.

### Órdenes que puede publicar la interfaz

El módulo `control_tanque.py` prepara mensajes JSON con una o varias de
estas claves, según el control utilizado:

``` json
{"modo": "Manual"}
```

``` json
{"nivel_objetivo": 75}
```

``` json
{"bomba": "Activada"}
```

``` json
{"valvula": "Abierta"}
```

El firmware debe suscribirse al tema `Acuarella/ControlActuadores`,
interpretar esas órdenes y actualizar los actuadores y estados. También
debe publicar periódicamente el conjunto de mediciones y estados en
`Acuarella/Mediciones`. **Ese intercambio todavía no está implementado
en los archivos de firmware incluidos en este repositorio.**

## 9. Parámetros y límites configurados

  -----------------------------------------------------------------------------------------------
  Parámetro                       Valor en el código Archivo donde se define
  --------------------- ---------------------------- --------------------------------------------
  Altura de referencia                           100 `firmware/sensor.py`
  para el cálculo del                                
  nivel                                              

  Nivel mínimo                                  20 % `firmware/sensor.py`

  Nivel máximo                                  90 % `firmware/sensor.py`

  Ciclos para                                      5 `firmware/estado.py`
  recomendar limpieza                                

  Altura visual máxima                         4.0 m `interfaz_proyecto_tanque_agua/tanque.py`
  del tanque en la                                   
  interfaz                                           

  Capacidad mostrada en                20.000 litros `interfaz_proyecto_tanque_agua/main.py`
  la interfaz                                        

  Registros conservados                           20 `interfaz_proyecto_tanque_agua/grafica.py`
  por gráfica                                        

  Intervalo de registro                   5 segundos `interfaz_proyecto_tanque_agua/main.py`
  de mediciones                                      

  Tiempo sin recepción            Más de 10 segundos `interfaz_proyecto_tanque_agua/main.py`
  para mostrar                                       
  desconexión                                        
  -----------------------------------------------------------------------------------------------

La altura de referencia de 100 usada por el cálculo del firmware y los 4
metros mostrados por la interfaz son parámetros definidos en archivos
distintos. Antes de utilizar el sistema con un tanque real, deben
ajustarse para que representen las dimensiones y capacidad reales del
mismo.

## 10. Instalación y ejecución

### 10.1. Ejecutar la interfaz gráfica

Se requiere Python instalado en el computador y conexión a Internet para
comunicarse con el broker MQTT.

1.  Descargar o clonar el repositorio.
2.  Abrir una terminal dentro de la carpeta
    `interfaz_proyecto_tanque_agua`.
3.  Crear y activar un entorno virtual (opcional, pero recomendado).
4.  Instalar las bibliotecas utilizadas:

``` bash
python -m pip install flet flet-charts paho-mqtt
```

5.  Ejecutar la aplicación:

``` bash
python main.py
```

La interfaz intentará conectarse al broker MQTT configurado en
`comunicacionMQTT.py`. Si no recibe publicaciones, puede mostrar el
estado de espera o desconexión; los valores iniciales definidos en
`main.py` son datos de ejemplo.

### 10.2. Cargar el firmware en el ESP32

1.  Preparar un ESP32 con una versión compatible de MicroPython.
2.  Conectar los sensores y actuadores según la tabla de pines,
    respetando los requisitos eléctricos.
3.  Copiar los módulos de la carpeta `firmware/` al sistema de archivos
    del ESP32.
4.  Revisar y completar el programa principal para integrar la lectura
    de temperatura y gestionar correctamente los errores del sensor
    ultrasónico.
5.  Implementar en el firmware la conexión MQTT, la publicación de
    mediciones y la recepción de órdenes, utilizando los temas y la
    estructura descritos anteriormente.
6.  Probar primero las entradas y salidas por separado y después la
    integración completa.

El repositorio no contiene un procedimiento automatizado para cargar el
firmware ni un archivo de configuración de red. La conexión Wi-Fi y los
datos necesarios para el broker deben configurarse en el firmware cuando
se implemente la comunicación.

## 11. Aspectos pendientes de revisión

Al revisar los archivos incluidos en el repositorio se identifican los
siguientes puntos que conviene resolver y probar:

1.  **Lectura de temperatura en el firmware:** `firmware/main.py`
    utiliza `temperatura_agua`, pero no la define ni importa el módulo
    `temperatura.py`.
2.  **Error de lectura ultrasónica:** `medir_distancia()` puede devolver
    `None`; `medir_nivel()` debe comprobarlo antes de calcular el
    porcentaje.
3.  **Comunicación MQTT en el ESP32:** la interfaz implementa el cliente
    MQTT, pero el firmware no contiene la conexión, publicación ni
    suscripción correspondientes.
4.  **Control de válvula:** las funciones para abrir y cerrar están
    definidas, pero el flujo principal no incluye la lógica normal de
    apertura.
5.  **Consistencia de parámetros:** verificar que la altura de
    referencia del firmware coincida con la altura real del tanque y con
    los datos mostrados en la interfaz.
6.  **Datos de inicio de la interfaz:** `nivel`, `ciclos` y
    `ciclos_maximos` comienzan con valores fijos en `main.py`; deben
    distinguirse claramente de los datos recibidos del hardware.
7.  **Seguridad de la comunicación:** el broker configurado es público y
    utiliza el puerto 1883; para un uso real se recomienda revisar
    autenticación, privacidad y transporte seguro.
8.  **Dependencias:** crear un `requirements.txt` con versiones probadas
    para facilitar la instalación en otros computadores.

## 12. Conclusión

El proyecto Acuarella reúne el desarrollo de un firmware para ESP32 y
una interfaz gráfica para el monitoreo de un tanque de agua. El firmware
contiene módulos separados para medir el nivel, leer la temperatura,
controlar la bomba y la válvula, y activar indicadores luminosos y
sonoros. Por su parte, la interfaz desarrollada con Flet organiza la
información en diferentes secciones, presenta gráficas y alertas, y
prepara controles para enviar órdenes mediante MQTT. La revisión del
código permite identificar tanto las funciones ya desarrolladas como los
puntos que aún necesitan integración y pruebas, especialmente la
comunicación MQTT desde el ESP32 y la incorporación correcta de la
lectura de temperatura al programa principal.
