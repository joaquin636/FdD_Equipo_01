"""HTTP local de una petición por conexión. Archivos permitidos explícitamente."""
import asyncio
import json
import os

ARCHIVOS = {"/": ("index.html", "text/html"), "/index.html": ("index.html", "text/html"),
            "/style.css": ("style.css", "text/css"), "/app.js": ("app.js", "text/javascript"),
            "/demo.js": ("demo.js", "text/javascript")}


async def cabecera(w, codigo, tipo, largo):
    razon = {200: "OK", 400: "Bad Request", 404: "Not Found", 503: "Busy",
             500: "Internal Server Error"}[codigo]
    w.write(("HTTP/1.1 %d %s\r\nContent-Type: %s; charset=utf-8\r\n"
             "Content-Length: %d\r\nCache-Control: no-store\r\nConnection: close\r\n\r\n"
             % (codigo, razon, tipo, largo)).encode())
    await w.drain()


async def respuesta(w, codigo, obj):
    payload = json.dumps(obj).encode()
    await cabecera(w, codigo, "application/json", len(payload))
    w.write(payload)
    await w.drain()


async def peticion(r):
    buf = b""
    while b"\r\n\r\n" not in buf:
        trozo = await r.read(256)
        if not trozo or len(buf) + len(trozo) > 3072:
            raise ValueError("Cabecera incompleta o extensa")
        buf += trozo
    head, body = buf.split(b"\r\n\r\n", 1)
    lineas = head.decode().split("\r\n")
    metodo, ruta, _ = lineas[0].split()
    campos = {}
    for linea in lineas[1:]:
        k, v = linea.split(":", 1)
        campos[k.lower()] = v.strip()
    if metodo == "POST":
        if campos.get("content-type", "").split(";")[0] != "application/json":
            raise ValueError("Se requiere JSON")
        n = int(campos.get("content-length", "-1"))
        if not 1 <= n <= 768 or len(body) > n:
            raise ValueError("Longitud incorrecta")
        while len(body) < n:
            trozo = await r.read(n - len(body))
            if not trozo:
                raise ValueError("JSON incompleto")
            body += trozo
    return metodo, ruta.split("?")[0], body


def aplicacion(estado, configuracion, guardar):
    ocupados = 0
    async def atender(r, w):
        nonlocal ocupados
        if ocupados >= 3:
            w.close()
            return
        ocupados += 1
        async def servir():
            try:
                metodo, ruta, cuerpo = await peticion(r)
                if metodo == "POST" and ruta == "/api/config":
                    guardar(json.loads(cuerpo.decode()))
                    await respuesta(w, 200, configuracion())
                elif metodo == "GET" and ruta in ("/api/state", "/api/config"):
                    await respuesta(w, 200, estado() if ruta == "/api/state" else configuracion())
                elif metodo == "GET" and ruta in ARCHIVOS:
                    nombre, tipo = ARCHIVOS[ruta]
                    archivo = "www/" + nombre
                    largo = os.stat(archivo)[6]
                    with open(archivo, "rb") as f:
                        await cabecera(w, 200, tipo, largo)
                        while True:
                            bloque = f.read(768)
                            if not bloque:
                                break
                            w.write(bloque)
                            await w.drain()
                            await asyncio.sleep(0)
                else:
                    await respuesta(w, 404, {"error": "Ruta desconocida"})
            except (ValueError, TypeError):
                await respuesta(w, 400, {"error": "Solicitud o umbrales inválidos"})
            except OSError:
                await respuesta(w, 500, {"error": "Error de lectura o escritura"})
        try:
            await asyncio.wait_for(servir(), 6)
        except (OSError, asyncio.TimeoutError):
            pass
        finally:
            ocupados -= 1
            w.close()
            try:
                await w.wait_closed()
            except OSError:
                pass
    return atender
