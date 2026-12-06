# SmartVest · Protocolo de verificación

## Resultados de software obtenidos

Entorno de ejecución: CPython 3.12 y Node.js en computadora. Se ejecutaron 13 pruebas automáticas de Python, la prueba de comportamiento JavaScript y comprobaciones de sintaxis. Las 13 pruebas pasaron; también pasó la prueba JavaScript. Estos resultados corresponden a estímulos controlados y conexiones TCP locales. Los tiempos físicos, la precisión, el consumo y la fiabilidad en una Pico W siguen pendientes de medición.

| Ensayo ejecutado | Qué se comprobó |
|---|---|
| Reglas ultrasónicas | Clasificación de los cinco límites y sus vecinos; eco ausente, demasiado corto, demasiado largo y medida válida sobre el umbral. |
| Reglas de luz | Persistencia, rechazo de un oscurecimiento breve, histéresis, descenso, recuperación y permanencia en baja luz junto al umbral. |
| Movimiento | Conversión de registros, aceleración y giro, referencia de montaje vertical, impacto seguido de postura, interrupción de postura, vencimiento de ventana y rearme. |
| Configuración | Rechazo de campos extra, booleanos y NaN, límites desordenados e intervalos incompatibles. Dos guardados consecutivos en un directorio temporal. |
| Firmware con periféricos de prueba | Las tareas reales de main.py corrieron sin cliente web. Un pulso izquierdo corto activó GP12; frente sin eco y derecha fuera de rango dejaron GP13 y GP14 apagados. Se leyeron registros I²C de prueba. |
| HTTP | Servidor real de web.py bajo asyncio de CPython, entrega de archivos y JSON, guardado válido, rechazo de peticiones incorrectas, rutas privadas inaccesibles y consulta concurrente con un cliente que dejó la cabecera incompleta. |
| Interfaz | app.js con un DOM de prueba en Node: tres tipos de lectura, punto de mapa, alerta sin duplicación, guardado, datos detenidos, desconexión y recuperación. La demo se ejecutó sin peticiones a la API. |

**Inspección visual pendiente.** El ejecutable de Chromium no estuvo disponible en el entorno de entrega. Se incluye una prueba Playwright reproducible (ancho móvil de 360 px). Queda pendiente ejecutarla con navegador instalado y verificar el diseño en el teléfono.

### Repetir en una computadora

Desde la carpeta que contiene README.md:

    python -m unittest discover -s pruebas -v
    node --check pico/www/app.js
    node --check pico/www/demo.js
    node pruebas/interfaz.cjs

La prueba de interfaz utiliza Node moderno y el comando python en PATH para leer los valores iniciales del firmware. Para la prueba opcional con navegador, instala Playwright y su Chromium en la computadora que usarás:

    python -m pip install playwright
    python -m playwright install chromium
    python pruebas/navegador.py

También se puede especificar un Chromium instalado con la variable CHROMIUM_PATH. Estos paquetes son herramientas de prueba de PC. El firmware y el panel instalados en la placa utilizan exclusivamente sus módulos integrados y archivos locales.

## Pruebas pendientes con el chaleco físico

Registra la versión exacta de MicroPython, teléfono, orientación de la placa, ajustes guardados y tipo de alimentación. Coloca el chaleco sobre un soporte. Usa una superficie plana como blanco y mide desde el frente de los transductores. Repite cada posición al menos tres veces y anota la dispersión. Para un valor cercano a la frontera, registra tanto la cinta como la lectura del panel; la banda se decide con esta última.

| ID | Procedimiento | Criterio observable |
|---|---|---|
| H01 · Arranque | Arrancar con USB, anotar IP y versión en Thonny. Después arrancar solo con power bank y unirse al AP. | Se abre el panel en HTTP sin Internet. Avanzan contador y lecturas. La red solicita la clave. |
| H02 · Canales | Presentar el blanco a 15 cm sucesivamente a la izquierda, centro y derecha. Alejar de los otros canales las superficies reflectantes. | El nombre, el punto del mapa y el módulo que vibra corresponden a la misma dirección. |
| H03 · Cadencias | En cada canal probar 15, 35, 75, 125, 200 y 280 cm. Mantener cada posición 5 s. | Se observan continua, muy rápida, rápida, moderada, lenta y apagado, respectivamente, si el eco es válido. Anotar distancia real y medida. |
| H04 · Calidad del eco | Comparar pared plana a 280 cm con orientación hacia una zona sin retorno. Si no se obtiene el segundo caso, apagar, aislar TRIG de ese canal si hay conector accesible y volver a encender. | Un eco válido de 280 cm conserva su valor y dice «fuera de rango». Una ausencia de eco indica «inválida», sin cero ni punto en mapa. |
| H05 · Autonomía | Con dos obstáculos en direcciones distintas, cerrar el navegador y desconectar el celular. Mover cada blanco de cerca a lejos y reconectar. | Cada vibrador cambia de cadencia durante la desconexión. El panel recupera datos reales al volver. |
| H06 · Luz | Iluminar varios segundos y anotar lux de base. Cubrir brevemente, descubrir, luego cubrir más de 2 s hasta <10 lx. Recuperar gradualmente la luz. | El cambio breve no registra transición. El cambio sostenido indica oscuridad y, si supera la caída relativa, descenso. No se repite un mismo evento mientras se mantiene la condición. Verificar el margen de salida. |
| H07 · Ejes | Con el chaleco quieto observar aceleración total, velocidades angulares y roll/pitch. Girar lentamente en dos ejes y volver a la posición inicial. Guardar la referencia erguida. | En reposo se espera una norma próxima a 1 g y giros próximos a cero. Anotar sesgos, signos y ángulos en la orientación real. |
| H08 · Posible caída | Usar soporte acolchado o maniquí, sin persona. Comparar inclinación lenta sola, impulso solo e impulso seguido de postura inclinada estable. Registrar los parámetros usados. Para ensayar la secuencia se puede bajar el umbral y restaurarlo después. | Solo una secuencia que cumpla los umbrales medidos y la ventana debe disparar el aviso; comprobar el rearme. Registrar falsos positivos y omisiones. Un fallo de detección también es un resultado. |
| H09 · Ajustes | Cambiar el máximo de 250 a 220 cm, guardar y probar un blanco a 235 cm. Reiniciar y volver al panel. Intentar límites invertidos. | El valor válido se conserva tras reinicio, y 235 cm queda fuera del umbral. El formulario rechaza el orden inválido. Restaurar 250 cm. |
| H10 · Conexión e historial | Mantener la página en primer plano, alejar el teléfono o desactivar Wi-Fi y volver. Mientras está desconectado producir dos cambios sostenidos de luz. | Se ocultan los valores antiguos. La reconexión incorpora los eventos del mismo arranque con fecha y hora estimadas. Refrescar no duplica alertas. |
| H11 · I²C y alimentación | Con alimentación retirada, aislar un sensor I²C si el montaje tiene un conector accesible; evitar desoldar para este ensayo. Rearrancar y revisar el otro sensor y el tacto. En un ensayo aparte activar los tres motores y observar alimentación y reinicios. | Sensor ausente indica «sin datos»; el otro sigue respondiendo si el bus está operativo. Anotar si los tres motores simultáneos producen caídas de tensión o reinicios. |
| H12 · Carga y accesibilidad | Dos teléfonos en la misma red durante 10 min; abrir y recargar el panel y observar cambios táctiles frente a un blanco móvil. Activar alto contraste y aumentar el tamaño del texto. | Registrar estabilidad, posibles retrasos y cortes. Comprobar texto legible, controles accesibles y estado comprensible por palabras aun sin colores. |
| H13 · Red alternativa | Probar STA con credenciales correctas y después con una clave de prueba incorrecta. | Con la red disponible, el celular abre la IP STA. Con clave incorrecta la placa abre el AP de respaldo. Revisar IP en consola. |

### Hoja de registro

| ID / repetición | Condición y referencia | Lectura / hora / observación | ¿Cumple? | Ajuste o incidencia |
|---|---|---|---|---|
| | | | | |
| | | | | |

Para la exposición, registra los resultados propios antes de citar precisión, latencia, autonomía o porcentaje de detección. Las cadencias, tasas de muestreo y tiempos del README son valores programados.
