"""Ejecutar desde la raíz: python -m unittest discover -s pruebas -v"""
import asyncio
import json
import math
import os
from pathlib import Path
import sys
import unittest

PICO = Path(__file__).resolve().parents[1] / "pico"
sys.path.insert(0, str(PICO))
from logica import DEFAULT, validar, banda, eco, Luz, Caida, movimiento, desviacion
from web import aplicacion


class Reglas(unittest.TestCase):
    def test_limites_peligro(self):
        for cm, indice in [(2,0),(20,0),(20.1,1),(50,1),(50.1,2),(100,2),
                           (100.1,3),(150,3),(150.1,4),(250,4),(250.1,5),(400,5)]:
            self.assertEqual(banda(cm, DEFAULT["dist"]), indice)

    def test_pulso(self):
        for us in [-1,0,80,25000,38000]:
            self.assertEqual(eco(us), (None,"inválida"))
        cm, estado = eco(17000)
        self.assertEqual(estado, "válida")
        self.assertEqual(banda(cm,DEFAULT["dist"]),5)

    def test_config(self):
        self.assertEqual(validar(DEFAULT), DEFAULT)
        for change in [dict(dist=[20,50,50,150,250]),dict(dist=[20]),dict(oscuro=59),
                       dict(impacto=float("nan")),dict(bajo=True),dict(postura_ms=3000),
                       dict(extra=1)]:
            with self.assertRaises(ValueError):
                validar(dict(DEFAULT, **change))

    def test_luz(self):
        sensor=Luz()
        def feed(lux, t):
            return sensor.leer(lux,t,DEFAULT)
        feed(180,0); feed(180,2000)
        self.assertEqual(feed(5,2050),[])
        self.assertEqual(feed(180,3000),[])
        feed(5,3100)
        self.assertEqual(len(feed(5,5100)),2)
        self.assertEqual(feed(12,8000),[])
        self.assertEqual(sensor.nivel.valor,"oscuro")
        feed(70,8100)
        self.assertEqual(feed(70,10100),["Iluminación · normal"])
        feed(180,10200);feed(180,12200)
        self.assertFalse(sensor.caida.valor)

    def test_baja_luz(self):
        l=Luz()
        for t,v in [(0,100),(2000,100),(2500,55),(4500,55),(4800,62),(6800,62)]:
            l.leer(v,t,DEFAULT)
        self.assertEqual(l.nivel.valor,"baja luz")

    def test_caida(self):
        f=Caida()
        def run(g,a,t): return f.leer(g,a,t,DEFAULT)
        self.assertFalse(run(1,80,0))
        self.assertFalse(run(3,0,10))
        self.assertFalse(run(1,70,200))
        self.assertFalse(run(1,0,500))
        self.assertFalse(run(1,70,600))
        self.assertTrue(run(1,70,1300))
        self.assertFalse(run(4,80,1500))
        self.assertFalse(run(1,70,2300))
        self.assertFalse(run(3,0,20000))
        self.assertFalse(run(1,70,22800))
        self.assertFalse(run(1,70,23500))

    def test_referencia_vertical(self):
        m=movimiento([0,4096,0,0,0,0,0])
        self.assertAlmostEqual(desviacion(m,dict(DEFAULT,roll_base=90)),0)
        self.assertAlmostEqual(desviacion(m,DEFAULT),90)

    def test_escalas(self):
        m=movimiento([0,0,4096,0,655,-655,0])
        self.assertEqual((m["roll"],m["pitch"],m["g"]),(0,0,1))
        self.assertEqual(m["w"],[10,-10,0])
        self.assertEqual(movimiento([0,4096,0,0,0,0,0])["roll"],90)


class HTTP(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        self.cfg=DEFAULT.copy()
        def save(c): self.cfg=validar(c)
        self.old=os.getcwd()
        os.chdir(PICO)
        self.server=await asyncio.start_server(aplicacion(lambda:{"seq":7},lambda:self.cfg,save),"127.0.0.1",0)
        self.port=self.server.sockets[0].getsockname()[1]

    async def asyncTearDown(self):
        self.server.close()
        await self.server.wait_closed()
        os.chdir(self.old)

    async def call(self,req):
        r,w=await asyncio.open_connection("127.0.0.1",self.port)
        w.write(req);await w.drain()
        head,body=(await r.read()).split(b"\r\n\r\n",1)
        w.close();await w.wait_closed()
        return int(head.split()[1]),body

    async def test_archivos_y_api(self):
        for path in ["/","/style.css","/app.js","/demo.js","/api/config","/api/state"]:
            code,body=await self.call(("GET "+path+" HTTP/1.1\r\n\r\n").encode())
            self.assertEqual(code,200);self.assertTrue(body)
        self.assertEqual((await self.call(b"GET /red.py HTTP/1.1\r\n\r\n"))[0],404)

    async def test_editar(self):
        for params,status in [(dict(bajo=90),200),(dict(bajo=-1),400)]:
            body=json.dumps(dict(DEFAULT,**params)).encode()
            req=b"POST /api/config HTTP/1.1\r\nContent-Type: application/json\r\nContent-Length: %d\r\n\r\n"%len(body)+body
            self.assertEqual((await self.call(req))[0],status)
        self.assertEqual(self.cfg["bajo"],90)

    async def test_cliente_lento(self):
        r,w=await asyncio.open_connection("127.0.0.1",self.port)
        w.write(b"GET / HTTP/1.1\r\n");await w.drain()
        self.assertEqual((await self.call(b"GET /api/state HTTP/1.1\r\n\r\n"))[0],200)
        w.close();await w.wait_closed()

    async def test_limites_http(self):
        for req in [b"X"*3300,b"GET\r\n\r\n",b"POST /api/config HTTP/1.1\r\nContent-Type: application/json\r\nContent-Length: 900\r\n\r\n"]:
            self.assertEqual((await self.call(req))[0],400)
