# SmartVest · Monitor local del chaleco

La Pico W mide, decide y activa los vibradores. El celular abre una página servida por la propia placa. Para probar el aspecto del panel en una computadora, descomprime todo el ZIP y abre **demo.html**. La franja «DEMOSTRACIÓN» identifica las lecturas generadas. La pantalla que abre el chaleco por defecto consulta exclusivamente sus sensores.

## 1. Cargar el proyecto con Thonny

1. Extrae el ZIP en una carpeta. Si tu Pico ya tiene programas, conéctala por USB de datos, abre **Ver → Archivos** en Thonny y descarga una copia de los archivos anteriores antes de reemplazarlos. Para esta carga usa el USB de la computadora como alimentación.
2. Si ya usas MicroPython en la Pico W, conserva tu instalación y sigue al paso 3. Para instalarlo de cero, descarga el UF2 para **Raspberry Pi Pico W (RPI_PICO_W, RP2040)** del enlace oficial al final. Con la placa desconectada, mantén pulsado BOOTSEL, enchufa el USB y suelta el botón. Copia el UF2 a la unidad RPI-RP2. La placa se reiniciará. El proyecto está escrito para MicroPython RP2 con el módulo asyncio (serie 1.25 o posterior).
3. En **Ejecutar → Configurar intérprete** o en el selector inferior, elige **MicroPython (Raspberry Pi Pico)** y el puerto USB de la placa. Pulsa el botón rojo **Detener** hasta ver el indicador de consola `>>>`.
4. En el panel de archivos de la computadora, abre **SmartVest/pico/**. En el panel de la Pico, abre la raíz **/**. Sube **logica.py**, **red.py** y **web.py** con clic derecho → **Subir a /**. Sube la carpeta **www** completa. Si Thonny no ofrece subir carpetas, crea **/www** en el dispositivo y sube allí sus cuatro archivos. Sube **main.py** a la raíz al final. El nombre exacto activa el arranque automático.
5. Verifica en la placa esta distribución. El archivo de ajustes se creará al guardar por primera vez.

       /main.py
       /logica.py
       /red.py
       /web.py
       /www/index.html
       /www/style.css
       /www/app.js
       /www/demo.js

6. En la consola, pulsa **Ctrl+D** para reiniciar MicroPython. Espera el mensaje **SmartVest: http://…** y anota la IP. Si usas el botón Detener después, interrumpirás el programa. Tras la prueba por USB, desconecta el cable de la computadora y enciende el chaleco con su power bank.

## 2. Abrir en el celular

- **Red propia (predeterminada).** En ajustes Wi-Fi selecciona **SmartVest**, contraseña inicial **VestLocal26**. Si Android pregunta si deseas mantener una red sin Internet, elige permanecer conectado. Escribe en la barra del navegador la dirección HTTP que imprimió la placa, por ejemplo `http://192.168.4.1/`. Si el teléfono intenta salir por datos móviles, desactívalos temporalmente. «Conectado» y una hora de lectura que avanza indican recepción.
- **Red existente.** En **red.py** establece `MODO = "STA"`, completa `SSID_STA` y `CLAVE_STA`, sube ese archivo y reinicia. Conecta el celular al mismo Wi-Fi de 2,4 GHz con comunicación entre dispositivos. Usa la IP indicada en Thonny. Si la asociación no se consigue en aproximadamente 12 s, el firmware intenta abrir la red propia.
- **Acceso local.** Quien tenga acceso a la red y a la dirección de la Pico puede cambiar umbrales. Para la exposición, utiliza el AP y cambia `CLAVE_AP` por una clave propia de al menos ocho caracteres antes de subir el archivo. La aplicación carga estilos, scripts y gráficos desde la placa.
- **Diagnóstico.** Abre `/api/state` en la misma dirección. Si ves JSON con un contador `seq` que cambia al recargar, la API responde. Si abre el JSON pero falla la página, revisa los nombres y la ubicación de **www/**. Si la placa se reinicia al activar motores, registra la tensión con carga y revisa el montaje antes de continuar las pruebas.

## 3. Mapa físico

Los números son **GPIO (GP)**, independientes de la numeración física de las patas.

| Dirección | TRIG | ECHO | IN del módulo vibrador |
|---|---|---|---|
| Izquierda | GP8 | GP11 | GP12 |
| Frontal | GP6 | GP10 | GP13 |
| Derecha | GP7 | GP9 | GP14 |

MPU6050 y BH1750 comparten **SDA GP4 y SCL GP5** y reciben 3,3 V. Los tres HC-SR04 reciben 5 V, con los divisores existentes de 10 kΩ + 10 kΩ en ECHO. Los IN de los módulos conservan sus resistencias de 1 kΩ. La alimentación comparte GND. El programa presupone módulos vibradores activos en nivel alto. Confirma ese comportamiento en banco. El orden de los canales siempre es izquierda, frente y derecha.

## 4. Qué hace cada archivo

| Archivo | Función y lugar de ejecución |
|---|---|
| pico/main.py | Inicializa GPIO e I²C. Programa las tareas de tacto, distancia, luz, movimiento y servidor. Administra el historial circular limitado por cantidad, el identificador de arranque y los ajustes en flash. |
| pico/logica.py | Convierte pulsos y registros físicos, valida ajustes, calcula las bandas y aplica las máquinas de estado para alertas. Puede probarse en una PC. |
| pico/web.py | Atiende HTTP mediante asyncio. Sirve solo cuatro archivos públicos y las rutas JSON. Limita tamaño, conexiones simultáneas y duración de las peticiones. |
| pico/red.py | Selecciona AP o STA y contiene las credenciales locales. |
| pico/www/index.html y style.css | Organizan panel, mapa direccional, alertas, estadísticas y configuración. El diseño cambia a una columna en pantallas estrechas. |
| pico/www/app.js | Consulta la API, detecta datos detenidos, actualiza mapa y gráficas, guarda preferencias y presenta las horas locales. |
| pico/www/demo.js y demo.html | Generador y acceso directo para la exposición sin placa. Los ajustes de la demo duran hasta recargarla. El botón de caída ilustra cómo se presenta el aviso. |
| pruebas/ | Pruebas de software para la computadora. PROTOCOLO.md contiene los ensayos físicos y criterios de aceptación. |

### Ultrasónicos y tacto

Un pulso TRIG de 10 µs inicia la medición. Una interrupción registra los dos flancos de ECHO. La diferencia en µs multiplicada por 0,01715 aproxima la distancia en cm. Solo se dispara un sensor cada vez, dejando 65 ms entre disparos. Cada dirección se visita nominalmente cada 195 ms. El tiempo máximo de espera por eco es 30 ms y la tarea cede el procesador durante la espera.

| Distancia válida con valores de fábrica | Orden al vibrador | Ciclo aproximado |
|---|---|---|
| 2 a 20 cm inclusive | Continua | Encendido |
| Mayor que 20 y hasta 50 cm | Muy rápida | 70 ms encendido / 70 apagado |
| Mayor que 50 y hasta 100 cm | Rápida | 130 / 130 ms |
| Mayor que 100 y hasta 150 cm | Moderada | 250 / 250 ms |
| Mayor que 150 y hasta 250 cm | Lenta | 450 / 450 ms |
| Mayor que 250 y hasta 400 cm | Apagado, «fuera de rango» | Apagado |

En los límites compartidos elegimos la banda de mayor proximidad. Se clasifica con la distancia redondeada a 0,1 cm después de validar el pulso. Un eco ausente, incompleto o fuera del intervalo físico de 2–400 cm aparece como **inválida**, con distancia nula y vibrador apagado. Por debajo de 2 cm hay una zona ciega. Ausencia de eco por sí sola no demuestra que el camino esté libre. «Fuera de rango» significa que hubo eco medible por encima del último umbral configurado.

La tarea de tacto actualiza las salidas aproximadamente cada 10 ms. Cambia la cadencia, con un ciclo activo de 50 % en los modos pulsados. El panel muestra el modo y una instantánea de la orden GPIO. Para comprobar movimiento real del motor se requiere observación física. El refresco web puede omitir pulsos cortos.

### Luz

El BH1750 trabaja en modo continuo de alta resolución. Cada 220 ms se convierte la lectura de 16 bits a lux dividiendo entre 1,2. Valores iniciales: oscuro ≤10 lx y baja luz ≤60 lx. Se requieren 2 s continuos para efectuar una transición. Para salir de un estado se usa un margen de 5 lx. Ejemplo: tras entrar en «oscuro», 12 lx mantiene el estado y 16 lx sostenidos permiten pasar a «baja luz».

Una segunda regla detecta una disminución del 55 % respecto a una referencia suavizada. Se actualiza la referencia en un 5 % por lectura estable y se congela durante el descenso. Exige la misma persistencia, dispara una vez por episodio y rearma tras recuperar ocho puntos porcentuales por encima del nivel relativo de disparo. En una habitación oscura estable puede aparecer la alerta absoluta aunque no exista referencia previa para detectar un descenso.

### Movimiento y posible caída

El MPU6050 se configura a ±8 g y ±500 °/s. Se leen tres aceleraciones y tres velocidades angulares aproximadamente cada 40 ms. Roll y pitch se estiman a partir de la gravedad. Durante aceleraciones fuertes esos ángulos pierden precisión. El gráfico de movimiento usa la norma de aceleración, incluida la gravedad.

**Ajuste al montaje:** coloca el chaleco erguido en su orientación de uso, espera a que esté quieto y copia los valores de roll y pitch del panel en «Roll erguido» y «Pitch erguido». Guarda. El algoritmo compara la dirección actual de la aceleración con esa referencia, lo que permite montar la placa verticalmente.

La secuencia experimental comienza con un impacto ≥2,5 g. Dentro de los siguientes 2500 ms se exige una desviación ≥55° respecto de la postura erguida, con aceleración cercana a 1 g (±0,35 g), sostenida 700 ms. Si se confirma, registra «Posible caída» y mantiene el aviso durante un periodo de rearme de 15 s. El impacto solo o la inclinación sola no completan la secuencia. Estos valores son iniciales de diseño. La detección **carece de validación clínica** y un impacto breve podría quedar entre dos lecturas.

### Tiempo, conexión y recursos

El servidor recibe peticiones cooperativamente, transmite archivos en bloques de 768 bytes y acepta hasta tres solicitudes en curso. El microcontrolador conserva como máximo 24 alertas en RAM. El navegador consulta cada 600 ms después de la respuesta anterior, dibuja hasta 120 instantáneas y conserva hasta 80 eventos por origen en almacenamiento local, si el navegador lo permite. Las gráficas muestran los datos recibidos por el celular y comprimen los intervalos sin conexión en un corte. No son registros de alta frecuencia.

La hora civil se estima con el reloj del celular y la antigüedad del evento que entrega la Pico. Se reconstruyen así eventos ocurridos sin celular dentro del mismo arranque. Un reinicio borra los eventos que seguían únicamente en RAM. El navegador identifica duplicados por arranque e ID. Cambiar de IP o navegador puede mostrar otro historial.

Al fallar una consulta se ocultan los últimos valores y aparece «Sin conexión». Si la API responde con el mismo contador durante más de 3 s, aparece «Datos detenidos». Esos tiempos son objetivos en primer plano; el sistema del teléfono puede suspender pestañas en segundo plano. Una falla I²C deja vacío el panel de ese sensor y el firmware intenta recuperarlo.

### API y almacenamiento de ajustes

| Método y ruta | Uso |
|---|---|
| GET /api/state | Instantánea con boot, ms desde arranque, seq, tres canales, lux, estado de luz, imu, aviso experimental y eventos. Cada evento contiene [id, ms, texto]. |
| GET /api/config | Configuración completa vigente. dist son los cinco límites superiores crecientes en cm. |
| POST /api/config | Envía la configuración completa con Content-Type application/json. Responde 200 y los ajustes aplicados, o 400 si hay errores de validación. |

Los ajustes válidos se escriben en **ajustes.tmp** y se renombran a **ajustes.json** antes de activarlos. Las reglas de alerta reinician su observación al cambiar los ajustes. Para volver a fábrica con Thonny, detén el programa, descarga una copia de ajustes.json si necesitas conservarlo, elimínalo de la placa y reinicia. En la demo los cambios solo afectan a la página.

## 5. Pruebas y exposición

Consulta **PROTOCOLO.md** para los resultados de software, las limitaciones y las pruebas físicas por realizar. Para defender el diseño, empieza con un obstáculo frente al sensor izquierdo, explica la conversión de ECHO y la banda elegida, y desconecta el celular para demostrar la autonomía. Después reconecta, cubre el BH1750 y muestra la persistencia y la marca de tiempo. Presenta el ensayo de caída como una hipótesis de movimiento que puede producir falsos positivos y omisiones.

## Referencias técnicas

- [MicroPython oficial para RPI_PICO_W](https://micropython.org/download/RPI_PICO_W/)
- [Instalación de MicroPython y uso de Thonny, Raspberry Pi](https://www.raspberrypi.com/documentation/microcontrollers/micropython.html)
- [Referencia RP2 para GPIO y WLAN](https://docs.micropython.org/en/latest/rp2/quickref.html)
- [Servidor y corrutinas asyncio de MicroPython](https://docs.micropython.org/en/latest/library/asyncio.html)
