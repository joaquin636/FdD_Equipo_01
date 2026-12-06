# Equipo 01 -- ÑawiSense \| Fundamentos de Diseño

### Carrera de Ingeniería Informática / Ingeniería Industrial

**Universidad Peruana Cayetano Heredia**

------------------------------------------------------------------------

## 🌍 Descripción del equipo

Somos el **Equipo 01** del curso **Fundamentos de Diseño 2026-II**,
conformado por estudiantes de las carreras de Ingeniería Informática e
Ingeniería Industrial de la Universidad Peruana Cayetano Heredia.

Nuestro objetivo es aplicar metodologías de diseño e ingeniería para
desarrollar soluciones innovadoras que respondan a problemáticas
sociales y tecnológicas, considerando las necesidades de los usuarios y
las posibilidades de implementación.

Nuestro proyecto se orienta a mejorar la autonomía, accesibilidad y
seguridad de las personas con discapacidad visual durante sus
desplazamientos, mediante el desarrollo de una solución tecnológica
portátil.

### 🎯 Objetivos de Desarrollo Sostenible (ODS)

Nuestro proyecto se relaciona principalmente con los siguientes
Objetivos de Desarrollo Sostenible:

**ODS principal: ODS 11 -- Ciudades y comunidades sostenibles**

El ODS 11 busca lograr que las ciudades y los asentamientos humanos sean
inclusivos, seguros, resilientes y sostenibles. Dentro de este objetivo
se reconoce la importancia de garantizar condiciones adecuadas de
movilidad y accesibilidad para todas las personas.

**Meta 11.2**

Esta meta busca proporcionar acceso a sistemas de transporte seguros,
accesibles y sostenibles para todas las personas, prestando especial
atención a las necesidades de quienes se encuentran en situaciones
vulnerables, incluyendo a las personas con discapacidad.

Nuestro proyecto se relaciona con esta meta porque busca contribuir a la
movilidad de las personas con discapacidad visual, proporcionando
información adicional sobre los obstáculos presentes en su entorno
mediante un dispositivo vestible que genera alertas táctiles y sonoras.

**ODS complementario: ODS 10 -- Reducción de las desigualdades**

El ODS 10 busca reducir las desigualdades y promover la inclusión
social, económica y política de todas las personas, independientemente
de su condición.

**Meta 10.2**

Esta meta busca potenciar y promover la inclusión social, económica y
política de todas las personas, incluyendo a aquellas con discapacidad.

ÑawiSense se vincula con este objetivo porque las dificultades de
orientación y movilidad pueden generar dependencia de terceros y limitar
la participación de las personas con discapacidad visual en actividades
educativas, laborales y sociales. Mediante el desarrollo de una
herramienta tecnológica de asistencia, buscamos contribuir a reducir
estas barreras y favorecer una mayor autonomía.

------------------------------------------------------------------------

## 📌 Descripción del proyecto

El Equipo 01 desarrolla **ÑawiSense**, un chaleco inteligente diseñado
para apoyar la movilidad de personas con discapacidad visual mediante la
detección de obstáculos y la generación de alertas táctiles y sonoras.

El dispositivo integra tres sensores ultrasónicos HC-SR04 distribuidos
en las zonas izquierda, central y derecha del chaleco, permitiendo
estimar la distancia de los objetos presentes en diferentes direcciones.
La información obtenida es procesada por una unidad de control Raspberry
Pi Pico W, encargada de gestionar las señales de los sensores y activar
los módulos vibradores correspondientes.

El sistema incorpora tres módulos vibradores que permiten transmitir
información sobre la ubicación aproximada de los obstáculos mediante
estímulos táctiles. Además, cuenta con un buzzer MH-FMD como elemento
complementario de alerta sonora.

De manera adicional, el prototipo integra un sensor MPU6050, que
registra aceleraciones y cambios de orientación, y un sensor BH1750,
encargado de medir la intensidad de iluminación ambiental. También
incorpora dos LED rojos como parte del subsistema de iluminación.

La alimentación eléctrica se realiza mediante un power bank recargable
de 5 V, lo que permite integrar los componentes en una estructura
portátil. Para facilitar su instalación y organización, se diseñaron
bases, tapas y soportes mediante modelado tridimensional en Onshape.

Asimismo, el sistema contempla una página web local accesible mediante
conexión Wi-Fi para consultar información obtenida por los sensores y
complementar la supervisión del dispositivo.

El propósito de ÑawiSense es proporcionar información adicional sobre el
entorno inmediato del usuario mediante señales no visuales,
contribuyendo a mejorar las condiciones de orientación y desplazamiento
sin reemplazar el uso del bastón blanco ni otras herramientas
convencionales de movilidad.

------------------------------------------------------------------------

## 🔍 Introducción

Las personas con discapacidad visual pueden encontrar dificultades para
obtener información del entorno durante sus desplazamientos. La
presencia de obstáculos ubicados al frente, a los lados o a diferentes
alturas puede dificultar la orientación y la toma de decisiones durante
la marcha.

De acuerdo con la Organización Mundial de la Salud (OMS), al menos 2 200
millones de personas presentan deterioro de la visión cercana o lejana
\[1\]. Esta cifra evidencia la magnitud de las dificultades visuales y
la importancia de promover herramientas que favorezcan la autonomía y la
participación de las personas.

En el Perú, los Censos Nacionales 2017 registraron 1 550 196 personas
que declararon tener dificultad para ver, equivalentes al 48,3 % de la
población con discapacidad \[2\]. Esta situación demuestra la
importancia de considerar las necesidades de accesibilidad y movilidad
de esta población.

Frente a esta problemática, el Equipo 01 propone el diseño y desarrollo
de ÑawiSense, un chaleco inteligente que integra sensores ultrasónicos,
una unidad de procesamiento y actuadores vibratorios para detectar
obstáculos y comunicar información sobre su dirección y proximidad.

El proyecto se desarrolla mediante la integración de conocimientos de
ingeniería electrónica, mecánica, programación y diseño tridimensional,
buscando convertir una necesidad identificada en una solución
tecnológica portátil.

------------------------------------------------------------------------

## ⚠️ Problemática

### Problemática a nivel mundial

Las personas con discapacidad visual pueden experimentar dificultades
para identificar obstáculos y reconocer las condiciones del entorno
durante sus desplazamientos. Estas dificultades pueden presentarse en
espacios públicos, instituciones educativas, centros laborales y otros
lugares de uso cotidiano.

La falta de información oportuna sobre la ubicación y proximidad de
determinados objetos puede incrementar la exposición a situaciones de
riesgo y dificultar la orientación independiente.

La Organización Mundial de la Salud señala que al menos 2 200 millones
de personas presentan algún tipo de deterioro de la visión cercana o
lejana \[1\]. Esta realidad evidencia la necesidad de promover
soluciones accesibles que faciliten la movilidad y participación de las
personas con discapacidad visual.

### Problemática a nivel nacional

En el Perú, los Censos Nacionales 2017 del Instituto Nacional de
Estadística e Informática (INEI) identificaron a 1 550 196 personas con
dificultad para ver, cifra equivalente al 48,3 % de la población con
discapacidad \[2\].

Esta situación representa un desafío para la accesibilidad urbana,
debido a que las personas con discapacidad visual pueden enfrentar
dificultades al desplazarse por espacios con obstáculos, desniveles,
mobiliario urbano y elementos que no siempre pueden identificar
oportunamente mediante el bastón blanco.

La necesidad de contar con información complementaria sobre el entorno
constituye una oportunidad para desarrollar herramientas tecnológicas
que contribuyan a mejorar la seguridad y autonomía durante la movilidad.

### Problemática en los espacios cotidianos

En calles, veredas, instituciones educativas y establecimientos públicos
pueden encontrarse obstáculos ubicados a diferentes alturas y
direcciones.

Aunque el bastón blanco constituye una herramienta fundamental para la
movilidad de las personas con discapacidad visual, existen situaciones
en las que resulta conveniente disponer de información complementaria
sobre objetos próximos y su ubicación aproximada.

Por ello, el Equipo 01 aborda esta problemática mediante un dispositivo
vestible que permite detectar obstáculos en tres zonas: izquierda,
central y derecha, comunicando esta información mediante alertas
vibratorias.

------------------------------------------------------------------------

## 📍 Delimitación del problema

El proyecto se enfoca en las dificultades de orientación, movilidad y
seguridad que enfrentan las personas con discapacidad visual durante sus
desplazamientos en espacios cotidianos.

La propuesta se delimita al desarrollo de un chaleco inteligente capaz
de detectar obstáculos mediante sensores ultrasónicos ubicados en tres
direcciones y transmitir información sobre su proximidad mediante
señales táctiles.

El sistema también contempla módulos complementarios para registrar el
movimiento y medir la iluminación ambiental.

El alcance del proyecto consiste en desarrollar e integrar un prototipo
electrónico y mecánico portátil, considerando su funcionamiento,
distribución de componentes, alimentación eléctrica y estructura física.

ÑawiSense está planteado como una herramienta complementaria de
asistencia y no como un reemplazo del bastón blanco, la orientación
humana ni otras ayudas convencionales de movilidad.

------------------------------------------------------------------------

## 💡 Presentación de la solución: ÑawiSense

ÑawiSense es un chaleco inteligente que busca proporcionar información
adicional sobre el entorno mediante la detección de obstáculos y la
generación de alertas no visuales.

La propuesta integra diferentes componentes electrónicos dentro de una
prenda portátil, permitiendo distribuir los sensores y actuadores de
acuerdo con las zonas de detección establecidas.

### ¿Cómo funciona el proyecto?

**1. Captura de información del entorno**

El sistema utiliza tres sensores ultrasónicos HC-SR04 ubicados en las
zonas izquierda, central y derecha del chaleco. Cada sensor emite una
señal ultrasónica y recibe el eco reflejado por los objetos, permitiendo
estimar la distancia hacia los obstáculos.

**2. Procesamiento de datos**

La Raspberry Pi Pico W recibe las señales provenientes de los sensores
ultrasónicos y procesa las mediciones obtenidas para determinar la
proximidad de los obstáculos en cada zona.

**3. Generación de alertas vibratorias**

Cuando el programa identifica un obstáculo dentro de los umbrales
establecidos, activa el módulo vibrador correspondiente a la zona de
detección. De esta manera, el usuario puede recibir información táctil
relacionada con la ubicación aproximada del obstáculo.

**4. Alertas complementarias**

El prototipo incorpora un buzzer MH-FMD como elemento de alerta sonora,
complementando la comunicación mediante vibraciones. La activación y los
patrones de aviso dependen de la programación implementada.

**5. Registro del movimiento**

El sensor MPU6050 GY-521 registra aceleraciones y cambios de
orientación. Se contempla su utilización para identificar eventos
asociados a posibles caídas mediante una lógica experimental; esta
función no constituye un sistema clínico de detección de caídas
validado.

**6. Medición de iluminación ambiental**

El sensor BH1750 GY-302 mide la intensidad de luz del entorno y
transmite sus lecturas a la unidad de control mediante comunicación I²C.
El diseño también incorpora dos LED rojos como parte del subsistema de
iluminación.

**7. Consulta de información mediante Wi-Fi**

La Raspberry Pi Pico W permite habilitar una página web local mediante
conexión Wi-Fi para consultar información de los sensores,
complementando la supervisión del funcionamiento del dispositivo.

### Función principal del sistema

ÑawiSense busca facilitar la identificación de obstáculos en diferentes
direcciones mediante señales táctiles y sonoras, proporcionando
información complementaria para apoyar la movilidad de las personas con
discapacidad visual.

------------------------------------------------------------------------

## ⚙️ Componentes principales del prototipo

  ------------------------------------------------------------------------
  Componente                                Cantidad Función
  --------------------- ---------------------------- ---------------------
  Raspberry Pi Pico W                              1 Unidad central de
                                                     control y
                                                     procesamiento

  Sensor ultrasónico                               3 Detección de
  HC-SR04                                            obstáculos en las
                                                     zonas izquierda,
                                                     central y derecha

  Módulos vibradores                               3 Generación de alertas
                                                     táctiles

  Buzzer MH-FMD                                    1 Alerta sonora
                                                     complementaria

  MPU6050 GY-521                                   1 Registro de
                                                     aceleraciones y
                                                     cambios de
                                                     orientación

  BH1750 GY-302                                    1 Medición de
                                                     iluminación ambiental

  LED rojos de 5 mm                                2 Elementos del
                                                     subsistema de
                                                     iluminación

  Power bank recargable                            1 Alimentación externa
                                                     de 5 V

  Resistencias de 1 kΩ                             3 Asociadas a las
                                                     conexiones de los
                                                     módulos vibradores

  Resistencias de 10 kΩ                            6 Divisores de tensión
                                                     para las señales ECHO
                                                     de los sensores
                                                     ultrasónicos

  Placa perforada                                  1 Organización y
                                                     montaje de las
                                                     conexiones
                                                     electrónicas

  Bases, tapas y                           24 piezas Alojamiento y
  soportes 3D                                        sujeción de los
                                                     componentes en el
                                                     chaleco
  ------------------------------------------------------------------------

------------------------------------------------------------------------

## 🧩 Diseño y modelado tridimensional

El diseño mecánico de ÑawiSense se desarrolló mediante la plataforma
**Onshape**, utilizada para modelar las estructuras encargadas de alojar
y sujetar los componentes electrónicos en el chaleco.

Durante el proceso se realizaron tres versiones de modelado,
incorporando mejoras progresivas en la geometría, distribución de los
componentes y adaptación de las estructuras a las dimensiones de los
módulos electrónicos.

Las modificaciones contemplaron la incorporación y mejora de cavidades,
pestañas de sujeción, soportes, nervaduras, redondeos y aberturas para
facilitar el acceso a las conexiones USB y el montaje de los
componentes.

El diseño contempla estructuras independientes para:

-   Unidad de control Raspberry Pi Pico W.
-   Power bank recargable.
-   Tres sensores ultrasónicos HC-SR04.
-   Sensor de iluminación BH1750.
-   Tres módulos vibradores.
-   Sensor de movimiento MPU6050.

Esta distribución modular permite organizar los componentes, facilitar
su instalación y mejorar el acceso para realizar revisiones y
modificaciones del prototipo.

------------------------------------------------------------------------

## 🔬 Antecedentes y estado de la tecnología

Para el desarrollo de ÑawiSense se revisaron diferentes soluciones
tecnológicas orientadas a mejorar la movilidad de personas con
discapacidad visual. Se consideraron investigaciones científicas,
patentes, tesis y productos comerciales relacionados con la detección de
obstáculos, navegación asistida y sistemas de comunicación táctil.

### 1. Patentes

**Wearable Navigation Assistance for the Vision-Impaired**

Esta patente presenta un sistema de asistencia vestible que utiliza
sensores y tecnologías de navegación para proporcionar información del
entorno a personas con discapacidad visual. Constituye un antecedente
relacionado con la integración de dispositivos electrónicos en el cuerpo
para facilitar la movilidad \[3\].

**Wearable Navigation System for the Visually Impaired**

Esta patente plantea un sistema que combina sensores de distancia,
cámaras y procesamiento de imágenes para reconocer elementos del entorno
y proporcionar información de asistencia durante el desplazamiento
\[4\].

**Stereophonic Apparatus for Blind and Visually-Impaired People**

Esta propuesta integra sensores, cámaras, procesamiento de información y
dispositivos de audio para proporcionar información ambiental a personas
con discapacidad visual \[5\].

### 2. Tesis y trabajos académicos

**Diseño de dispositivo basado en ultrasonido para desplazamiento de
personas en condición de discapacidad visual**

Investigación desarrollada por Magno Parra Farfán en la Pontificia
Universidad Católica del Perú. Propone un dispositivo de asistencia
basado en ultrasonido para detectar obstáculos y apoyar el
desplazamiento de personas con discapacidad visual \[6\].

**Bastón sensorial geolocalizador inteligente para apoyar en el
desplazamiento de personas invidentes**

Tesis desarrollada por Roger Jaime Fernandez Llontop en la Universidad
Católica Santo Toribio de Mogrovejo. Integra funciones de detección de
obstáculos y geolocalización para apoyar la movilidad de personas con
discapacidad visual \[7\].

**Diseño e implementación de un prototipo de ubicación espacial para
personas con discapacidad visual mediante IoT**

Investigación desarrollada por Frank Anthony Cayambe Gamarra en la
Universidad Politécnica Salesiana. Propone un dispositivo corporal que
integra sensores y tecnologías IoT para proporcionar información
espacial mediante señales táctiles y auditivas \[8\].

### 3. Artículos científicos

**Obstacle Detection Display for Visually Impaired: Coding of Direction,
Distance, and Height on a Vibrotactile Waist Band**

Estudio de van Erp y colaboradores que analiza la utilización de bandas
vibrotáctiles para comunicar información sobre dirección, distancia y
altura de obstáculos. Este trabajo constituye un antecedente importante
para el diseño de interfaces táctiles que permitan interpretar
información del entorno \[9\].

**A Wearable Assistive Device for Blind Pedestrians Using Real-Time
Object Detection and Tactile Presentation**

Investigación de Shen, Chen y Sawada que propone un dispositivo vestible
para peatones con discapacidad visual, combinando detección de objetos
en tiempo real y comunicación mediante estímulos táctiles \[10\].

**GuideTouch: An Obstacle Avoidance Device for Visually Impaired**

Investigación que presenta un dispositivo vestible con sensores
Time-of-Flight y actuadores vibrotáctiles distribuidos en la parte
superior del cuerpo para advertir sobre obstáculos \[11\].

### 4. Productos comerciales

**WeWALK Smart Cane 2**

Dispositivo comercial que combina las funciones de un bastón blanco
convencional con tecnologías adicionales de detección de obstáculos
elevados, navegación y conectividad \[12\].

**NOA -- biped robotics**

Dispositivo vestible que utiliza cámaras e inteligencia artificial para
identificar obstáculos y comunicar información al usuario mediante
señales auditivas \[13\].

**Glide -- Glidance**

Dispositivo de asistencia a la movilidad que integra cámaras, sensores e
inteligencia artificial para reconocer obstáculos y orientar físicamente
al usuario durante su desplazamiento \[14\].

### 5. Características diferenciadoras de ÑawiSense

A partir de la revisión de los antecedentes, se identificaron
características relevantes de la propuesta:

-   **Detección en tres direcciones:** integración de tres sensores
    ultrasónicos para obtener información de las zonas izquierda,
    central y derecha.
-   **Comunicación táctil direccional:** distribución de tres módulos
    vibradores asociados a las zonas de detección.
-   **Alertas complementarias:** incorporación de un buzzer para
    complementar las señales vibratorias.
-   **Diseño vestible:** integración de los componentes electrónicos en
    una prenda portátil.
-   **Sensores complementarios:** incorporación de MPU6050 y BH1750 para
    registrar movimiento y medir iluminación ambiental.
-   **Diseño modular:** utilización de bases, tapas y soportes modelados
    en Onshape para organizar los componentes.
-   **Alimentación portátil:** utilización de un power bank recargable
    de 5 V.

La propuesta de ÑawiSense se distingue por la integración de estas
características en una misma prenda, con una distribución específica de
sensores y actuadores para comunicar información sobre la ubicación
aproximada de los obstáculos.

------------------------------------------------------------------------

## 🌱 Objetivos de Desarrollo Sostenible

### ODS 11: Ciudades y comunidades sostenibles

El ODS 11 busca lograr ciudades inclusivas, seguras y accesibles para
todas las personas.

Nuestro proyecto se relaciona con este objetivo porque propone una
herramienta tecnológica que busca complementar la movilidad de personas
con discapacidad visual mediante la detección de obstáculos y alertas no
visuales. De esta manera, se busca contribuir a mejorar las condiciones
de accesibilidad y seguridad en los espacios cotidianos.

### ODS 10: Reducción de las desigualdades

El ODS 10 promueve la inclusión social y la reducción de barreras que
afectan a las personas en situación de vulnerabilidad.

ÑawiSense se vincula con este objetivo porque busca desarrollar una
solución tecnológica orientada a las necesidades de las personas con
discapacidad visual, promoviendo su autonomía y contribuyendo a reducir
las dificultades que pueden limitar su participación en diferentes
actividades de la sociedad.

------------------------------------------------------------------------

## 📸 Fotografía del equipo

![Equipo 01 - ÑawiSense](Recursos/Im%C3%A1genes/Equipo01_NawiSense.webp)

*Figura 1. Integrantes del Equipo 01 durante la presentación del
proyecto ÑawiSense.*

------------------------------------------------------------------------

## 👥 Integrantes del equipo

  -----------------------------------------------------------------------
  Nombre                  Rol                     Intereses
  ----------------------- ----------------------- -----------------------
  **Juan Manuel Tordoya   Líder del equipo        Innovación social,
  Cardicelis**                                    sostenibilidad

  **Sharlene Angela       Responsable de          Gestión ambiental,
  Acrota Granados**       investigación           desarrollo comunitario

  **Yanella Sthefhany     Diseñadora              Diseño de prototipos,
  Salcedo Siguas**                                creatividad aplicada

  **Daniela del Pilar     Desarrolladora de       Generar ideas, evaluar
  Cadillo Chavez**        propuestas              propuestas y plantear
                                                  mejoras

  **Ray Joaquín Mayta     Programador - Modelador Programación, análisis
  Quiñonez**                                      de datos y simulación
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## 📌 Resumen final

El presente README documenta el desarrollo del proyecto ÑawiSense, una
propuesta tecnológica del Equipo 01 del curso Fundamentos de Diseño
2026-II, orientada a mejorar las condiciones de movilidad de las
personas con discapacidad visual.

El proyecto surge a partir de la identificación de dificultades
relacionadas con la orientación, detección de obstáculos y seguridad
durante los desplazamientos cotidianos. Como respuesta, se desarrolló un
chaleco inteligente que integra tres sensores ultrasónicos HC-SR04, una
Raspberry Pi Pico W y tres módulos vibradores para detectar obstáculos
en diferentes direcciones y comunicar su proximidad mediante alertas
táctiles.

Asimismo, el prototipo incorpora un buzzer, sensores complementarios de
movimiento e iluminación, alimentación portátil y estructuras diseñadas
mediante modelado tridimensional en Onshape.

A través de la integración de conocimientos de ingeniería informática e
industrial, ÑawiSense busca contribuir al desarrollo de herramientas
tecnológicas accesibles e inclusivas, promoviendo la autonomía de las
personas con discapacidad visual y relacionándose con los Objetivos de
Desarrollo Sostenible 11 y 10.

------------------------------------------------------------------------

## 📖 Referencias bibliográficas

1.  World Health Organization. Blindness and vision impairment
    \[Internet\]. Geneva: World Health Organization; 2026 Feb 10.
    Disponible en:
    https://www.who.int/news-room/fact-sheets/detail/blindness-and-vision-impairment

2.  Instituto Nacional de Estadística e Informática (INEI). Censos
    Nacionales 2017: Perfil sociodemográfico de la población con
    discapacidad. Disponible en:
    https://www.inei.gob.pe/media/MenuRecursivo/publicaciones_digitales/Est/Lib1675/libro.pdf

3.  Zhu Z, Ro T, Ai L, Khoo W, Molina E, Palmer F. Wearable navigation
    assistance for the vision-impaired. United States patent
    US20140184384A1. 2014. Disponible en:
    https://patents.google.com/patent/US20140184384A1/en

4.  Anantha S. Wearable navigation system for the visually impaired.
    United States patent US10900788B2. 2021. Disponible en:
    https://patents.google.com/patent/US10900788B2/en

5.  Solomon L, Solomon D. Stereophonic apparatus for blind and
    visually-impaired people. European patent EP3924873A1. 2021.
    Disponible en: https://patents.google.com/patent/EP3924873A1/en

6.  Parra Farfán M. Diseño de dispositivo basado en ultrasonido para
    desplazamiento de personas en condición de discapacidad visual
    \[tesis de licenciatura\]. Pontificia Universidad Católica del
    Perú; 2014. Disponible en: http://hdl.handle.net/20.500.12404/6041

7.  Fernandez Llontop RJ. Bastón sensorial geolocalizador inteligente
    para apoyar en el desplazamiento de personas invidentes en la
    Organización Regional de Ciegos del Perú -- Chiclayo \[tesis de
    licenciatura\]. Universidad Católica Santo Toribio de
    Mogrovejo; 2021. Disponible en:
    https://hdl.handle.net/20.500.12423/3213

8.  Cayambe Gamarra FA. Diseño e implementación de un prototipo de
    ubicación espacial para personas con discapacidad visual mediante
    IoT \[tesis de licenciatura\]. Universidad Politécnica
    Salesiana; 2025. Disponible en:
    https://dspace.ups.edu.ec/handle/123456789/30245

9.  van Erp JBF, Kroon LCM, Mioch T, Paul KI. Obstacle detection display
    for visually impaired: coding of direction, distance, and height on
    a vibrotactile waist band. Front ICT. 2017;4:23.
    doi:10.3389/fict.2017.00023.

10. Shen J, Chen Y, Sawada H. A wearable assistive device for blind
    pedestrians using real-time object detection and tactile
    presentation. Sensors (Basel). 2022;22(12):4537.
    doi:10.3390/s22124537.

11. Kozlov T, Trandofilov A, Gazaryan G, Tokmurziyev I, Altamirano
    Cabrera M, Tsetserukou D. GuideTouch: an obstacle avoidance device
    for visually impaired. Companion of the 2026 ACM/IEEE International
    Conference on Human-Robot Interaction. 2026. p. 881-885.
    doi:10.1145/3776734.3794521.

12. iF Design. WeWALK Smart Cane 2 \[Internet\]. Disponible en:
    https://ifdesign.com/es/winner-ranking/project/wewalk-smart-cane-2/676885

13. biped robotics. NOA: smart mobility device for blind and visually
    impaired people \[Internet\]. Disponible en: https://biped.ai/

14. Glidance. Glide: intelligent guide aid for blind and low vision
    users \[Internet\]. Disponible en: https://www.glidance.io/
