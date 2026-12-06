"""Ejecuta las corrutinas reales de main.py en CPython con GPIO e I²C de prueba."""
import asyncio
import contextlib
import importlib.util
import os
from pathlib import Path
import struct
import sys
import tempfile
import time
import types
import unittest
from unittest.mock import patch

PICO=Path(__file__).resolve().parents[1]/"pico"
sys.path.insert(0,str(PICO))


class PinBanco:
    IN,OUT,IRQ_RISING,IRQ_FALLING=0,1,2,4
    pines={}
    eco_us=0
    def __init__(self,n,modo=None,value=0):
        self.n,self.nivel,self.handler=n,value,None
        self.pines[n]=self
    def value(self,v=None):
        if v is not None: self.nivel=int(v)
        return self.nivel
    def on(self): self.value(1)
    def off(self):
        self.value(0)
        # Izquierda: 10,3 cm; frente: sin eco; derecha: 291,6 cm.
        if self.n in (8,7):
            receptor=self.pines[{8:11,7:9}[self.n]]
            receptor.value(1);receptor.handler(receptor)
            PinBanco.eco_us+=600 if self.n==8 else 17000
            receptor.value(0);receptor.handler(receptor)
    def irq(self,handler,**opciones): self.handler=handler


class BusBanco:
    def __init__(self,**opciones): self.opciones=opciones
    def readfrom_mem(self,a,r,n):
        if a!=0x68: raise OSError()
        if r==0x75: return b"\x68"
        return struct.pack(">7h",0,0,4096,0,0,0,0)
    def writeto_mem(self,*args): pass
    def writeto(self,a,b):
        if a!=0x23: raise OSError()
    def readfrom(self,a,n): return b"\x00\x78"


class Firmware(unittest.IsolatedAsyncioTestCase):
    async def test_sin_cliente(self):
        machine=types.SimpleNamespace(Pin=PinBanco,SoftI2C=BusBanco)
        micro=types.SimpleNamespace(alloc_emergency_exception_buf=lambda n:None)
        with tempfile.TemporaryDirectory() as tmp,contextlib.ExitStack() as stack:
            anterior=os.getcwd();os.chdir(tmp);stack.callback(os.chdir,anterior)
            stack.enter_context(patch.dict(sys.modules,machine=machine,micropython=micro,network=types.SimpleNamespace()))
            for key,fn in dict(ticks_ms=lambda:int(time.monotonic()*1000),ticks_us=lambda:PinBanco.eco_us,
                               ticks_diff=lambda a,b:a-b,sleep_us=lambda us:None).items():
                stack.enter_context(patch.object(time,key,fn,create=True))
            stack.enter_context(patch.object(asyncio,"sleep_ms",lambda ms:asyncio.sleep(ms/1000),create=True))
            spec=importlib.util.spec_from_file_location("chaleco_banco",PICO/"main.py")
            fw=importlib.util.module_from_spec(spec)
            with patch.object(asyncio,"run",lambda c:c.close()):
                spec.loader.exec_module(fw)
            tasks=[asyncio.create_task(fn()) for fn in (fw.tacto,fw.distancias,fw.inercial,fw.iluminacion)]
            try:
                await asyncio.sleep(.48)
                s=fw.estado()
                self.assertGreaterEqual(s["seq"],3)
                self.assertEqual([c["estado"] for c in s["canales"]],["válida","inválida","fuera de rango"])
                self.assertEqual([PinBanco.pines[n].value() for n in (12,13,14)],[1,0,0])
                self.assertEqual(s["imu"]["g"],1)
                self.assertEqual(s["lux"],100)
                self.assertEqual([fw.bus.opciones[p].n for p in ("sda","scl")],[4,5])
                for v in (80,90):
                    fw.guardar(dict(fw.cfg,bajo=v))
                self.assertEqual(fw.json.loads(Path("ajustes.json").read_text())["bajo"],90)
            finally:
                for task in tasks: task.cancel()
                await asyncio.gather(*tasks,return_exceptions=True)
