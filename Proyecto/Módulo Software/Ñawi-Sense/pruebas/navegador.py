"""Opcional. Requiere Playwright para Python y Chromium. No se sube a la Pico."""
import asyncio
import json
import os
import shutil
import sys
from pathlib import Path
from playwright.async_api import async_playwright

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"pico"))
from web import aplicacion
from logica import DEFAULT, validar


async def probar():
    os.chdir(ROOT/"pico")
    cfg=DEFAULT.copy()
    avance=True
    s=dict(seq=0,ms=0,boot="banco",lux=32,luz="baja luz",descenso=False,
           imu=None,posible=False,eventos=[[1,0,"Iluminación · baja luz"]],
           canales=[dict(cm=20,modo="continua",estado="válida",pin=True),
                    dict(cm=None,modo="apagado",estado="inválida",pin=False),
                    dict(cm=270,modo="apagado",estado="fuera de rango",pin=False)])
    def estado():
        if avance:
            s["seq"]+=1
            s["ms"]+=600
        return s
    def guardar(c):
        nonlocal cfg
        cfg=validar(c)
    http=await asyncio.start_server(aplicacion(estado,lambda:cfg,guardar),"127.0.0.1",0)
    url="http://127.0.0.1:%s/"%http.sockets[0].getsockname()[1]
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH"),args=["--no-sandbox"])
        page=await b.new_page(viewport={"width":360,"height":800})
        errors=[]
        page.on("pageerror",lambda err: errors.append(str(err)))
        await page.goto(url)
        await page.wait_for_selector("#conn:text('Conectado')")
        assert await page.locator("#ranges strong").all_text_contents()==["20 cm","—","270 cm"]
        assert await page.locator("#dots circle:visible").count()==1
        assert await page.locator("#events li").count()==1
        assert await page.evaluate("document.documentElement.scrollWidth<=innerWidth")
        await page.locator("summary").click()
        await page.get_by_label("Baja luz (lx)",exact=True).fill("80")
        await page.locator("#save").click()
        await page.wait_for_selector("#feedback:text('guardados')")
        assert cfg["bajo"]==80
        await page.locator("#contrast").check()
        assert await page.locator("body.high").count()==1
        avance=False
        await page.wait_for_selector("#conn:text('detenidos')",timeout=7000)
        assert await page.locator("#ranges strong").all_text_contents()==["—"]*3
        avance=True
        await page.wait_for_selector("#conn:text('Conectado')")
        await page.route("**/api/state",lambda r:r.abort())
        await page.wait_for_selector("#conn:text('Sin conexión')")
        await page.unroute("**/api/state")
        await page.wait_for_selector("#conn:text('Conectado')")
        await page.reload()
        await page.wait_for_selector("#conn:text('Conectado')")
        assert await page.locator("#events li").count()==1
        assert await page.locator("#contrast").is_checked()
        requests=[]
        page.on("request",lambda r:requests.append(r.url))
        await page.goto((ROOT/"demo.html").as_uri())
        await page.wait_for_selector("#conn:text('Demostración')")
        assert await page.locator("#demoBanner").is_visible()
        assert not any("/api/" in path for path in requests)
        assert not errors,errors
        await b.close()
    http.close()
    await http.wait_closed()
    print("Chromium: panel móvil, mapa, eventos, guardado, contraste, datos detenidos, desconexión, recuperación y demo sin API: OK")

if __name__=="__main__":
    asyncio.run(probar())
