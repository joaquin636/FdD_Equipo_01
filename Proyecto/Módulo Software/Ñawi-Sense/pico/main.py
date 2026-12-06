"""Punto de arranque de la Pico W. Copiar junto a los módulos y carpeta www."""
import asyncio
import time
import os
import json
import struct
import machine
import micropython
import network
import binascii
from machine import Pin, SoftI2C
from logica import DEFAULT, MODOS, PERIODOS, validar, banda, eco, Luz, Caida, movimiento, desviacion
import red
import web

micropython.alloc_emergency_exception_buf(100)
# Orden físico común a sensores, vibradores y API: izquierdo, frontal, derecho.
TRIG = [Pin(n, Pin.OUT, value=0) for n in (8, 6, 7)]
ECHO = [Pin(n, Pin.IN) for n in (11, 10, 9)]
MOTOR = [Pin(n, Pin.OUT, value=0) for n in (12, 13, 14)]
bus = SoftI2C(sda=Pin(4), scl=Pin(5), freq=100000, timeout=3000)
try:
    with open("ajustes.json") as f:
        cfg = validar(json.load(f))
except (OSError, ValueError):
    cfg = DEFAULT.copy()

inicio = binascii.hexlify(os.urandom(6)).decode()
ahora = 0
seq = 0
historial = []
id_evento = 0
luz = Luz()
caida = Caida()
lux = imu = None
canales = [dict(cm=None, estado="pendiente", modo="apagado", pin=False) for _ in MOTOR]
niveles = [5, 5, 5]
origen = [0, 0, 0]
activo = -1
subida = ancho = -1


def guardar(nuevo):
    global cfg, luz, caida
    validar(nuevo)
    # LittleFS en el firmware oficial. Reemplazo mediante rename tras cerrar.
    if nuevo != cfg:
        with open("ajustes.tmp", "w") as f:
            json.dump(nuevo, f)
        os.rename("ajustes.tmp", "ajustes.json")
        cfg = nuevo
        luz, caida = Luz(), Caida()


def evento(texto):
    global id_evento
    id_evento += 1
    historial.append([id_evento, ahora, texto])
    if len(historial) > 24:
        historial.pop(0)


def estado():
    return dict(boot=inicio, ms=ahora, seq=seq, canales=canales, lux=lux,
                luz=luz.nivel.valor if lux is not None else "sin datos",
                descenso=lux is not None and luz.caida.valor, imu=imu,
                posible=ahora < caida.bloqueo, eventos=historial)


def flanco(i):
    # IRQ dura: solo enteros pequeños, sin listas nuevas ni llamadas de red.
    def medir(pin):
        global subida, ancho
        if activo != i or ancho >= 0:
            return
        t = time.ticks_us()
        if pin.value():
            subida = t
        elif subida >= 0:
            ancho = time.ticks_diff(t, subida)
    return medir


for i, pin in enumerate(ECHO):
    pin.irq(handler=flanco(i), trigger=Pin.IRQ_RISING | Pin.IRQ_FALLING, hard=True)


async def distancias():
    global activo, subida, ancho, seq
    while True:
        for i, trig in enumerate(TRIG):
            t = time.ticks_ms()
            subida = ancho = -1
            if not ECHO[i].value():
                activo = i
                trig.on()
                time.sleep_us(10)
                trig.off()
                while ancho < 0 and time.ticks_diff(time.ticks_ms(), t) < 30:
                    await asyncio.sleep_ms(1)
            activo = -1
            cm, calidad = eco(ancho)
            nivel = banda(cm, cfg["dist"]) if cm is not None else 5
            if nivel != niveles[i]:
                niveles[i], origen[i] = nivel, ahora
            if cm is not None and nivel == 5:
                calidad = "fuera de rango"
            canales[i].update(cm=cm, estado=calidad, modo=MODOS[nivel])
            seq += 1
            # Espaciar todos los disparos para reducir ecos entre canales.
            await asyncio.sleep_ms(max(1, 65 - time.ticks_diff(time.ticks_ms(), t)))


async def tacto():
    global ahora
    previo = time.ticks_ms()
    while True:
        t = time.ticks_ms()
        ahora += time.ticks_diff(t, previo)
        previo = t
        for i, nivel in enumerate(niveles):
            periodo = PERIODOS[nivel]
            encendido = nivel == 0 or bool(periodo and (ahora - origen[i]) % periodo < periodo // 2)
            MOTOR[i].value(encendido)
            canales[i]["pin"] = encendido
        await asyncio.sleep_ms(10)


async def inercial():
    global imu, caida
    while True:
        try:
            addr = None
            for a in (0x68, 0x69):
                try:
                    if bus.readfrom_mem(a, 0x75, 1)[0] & 0x7e == 0x68:
                        addr = a
                        break
                except OSError:
                    pass
            if addr is None:
                raise OSError("MPU ausente")
            for reg, val in ((0x6b, 1), (0x1a, 3), (0x1b, 8), (0x1c, 16)):
                bus.writeto_mem(addr, reg, bytes([val]))
            await asyncio.sleep_ms(100)
            while True:
                imu = movimiento(struct.unpack(">7h", bus.readfrom_mem(addr, 0x3b, 14)))
                if caida.leer(imu["g"], desviacion(imu, cfg), ahora, cfg):
                    evento("Posible caída · experimental")
                await asyncio.sleep_ms(40)
        except OSError:
            imu, caida = None, Caida()
            await asyncio.sleep_ms(1200)


async def iluminacion():
    global lux, luz
    while True:
        try:
            addr = None
            for a in (0x23, 0x5c):
                try:
                    bus.writeto(a, b"\x10")  # Medición continua, alta resolución
                    addr = a
                    break
                except OSError:
                    pass
            if addr is None:
                raise OSError("BH1750 ausente")
            while True:
                await asyncio.sleep_ms(220)
                b = bus.readfrom(addr, 2)
                lux = round((b[0] * 256 + b[1]) / 1.2, 1)
                for mensaje in luz.leer(lux, ahora, cfg):
                    evento(mensaje)
        except OSError:
            lux, luz = None, Luz()
            await asyncio.sleep_ms(1200)


async def conectar():
    if red.MODO == "STA":
        sta = network.WLAN(network.STA_IF)
        sta.active(True)
        sta.connect(red.SSID_STA, red.CLAVE_STA)
        for _ in range(80):
            if sta.isconnected():
                return sta, False
            await asyncio.sleep_ms(150)
        sta.active(False)
    ap = network.WLAN(network.AP_IF)
    ap.config(essid=red.SSID_AP, password=red.CLAVE_AP, security=0x00400004)
    ap.active(True)
    return ap, True


async def servidor():
    while True:
        try:
            interfaz, es_ap = await conectar()
            print("SmartVest: http://" + interfaz.ifconfig()[0])
            server = await asyncio.start_server(web.aplicacion(estado, lambda: cfg, guardar),
                                                "0.0.0.0", 80, backlog=3)
            while interfaz.active() and (es_ap or interfaz.isconnected()):
                await asyncio.sleep_ms(2000)
            server.close()
            await server.wait_closed()
        except (OSError, ValueError) as error:
            print("Red:", error)
        await asyncio.sleep_ms(1500)


async def principal():
    await asyncio.gather(tacto(), distancias(), iluminacion(), inercial(), servidor())


try:
    asyncio.run(principal())
finally:
    for motor in MOTOR:
        motor.off()
