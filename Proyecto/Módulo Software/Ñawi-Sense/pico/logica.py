"""Reglas independientes de GPIO. Las duraciones usan ms desde el arranque."""
import math

DEFAULT = dict(dist=[20, 50, 100, 150, 250], oscuro=10, bajo=60,
               margen=5, descenso=55, luz_ms=2000, impacto=2.5,
               roll_base=0, pitch_base=0, inclinacion=55, postura_ms=700, ventana_ms=2500, pausa_ms=15000)
MODOS = ("continua", "muy rápida", "rápida", "moderada", "lenta", "apagado")
PERIODOS = (0, 140, 260, 500, 900, 0)


def validar(c):
    if type(c) != dict or set(c) != set(DEFAULT):
        raise ValueError("Campos de configuración incorrectos")
    d = c["dist"]
    if type(d) != list or len(d) != 5:
        raise ValueError("Se necesitan cinco límites")
    def numero(x, a, b):
        return type(x) in (float, int) and a <= x <= b
    anterior = 2
    for x in d:
        if not numero(x, 2, 400) or x <= anterior:
            raise ValueError("Distancias crecientes entre 2 y 400 cm")
        anterior = x
    limites = dict(oscuro=(1, 5000), bajo=(2, 20000), margen=(1, 2000),
                   descenso=(10, 90), luz_ms=(300, 10000), impacto=(1.1, 7),
                   roll_base=(-180, 180), pitch_base=(-90, 90), inclinacion=(10, 85), postura_ms=(100, 5000),
                   ventana_ms=(500, 10000), pausa_ms=(1000, 120000))
    for k, (a, b) in limites.items():
        if not numero(c[k], a, b):
            raise ValueError("Valor fuera de rango: " + k)
    if c["oscuro"] + c["margen"] >= c["bajo"]:
        raise ValueError("Oscuro + margen debe ser menor que baja luz")
    if c["postura_ms"] >= c["ventana_ms"]:
        raise ValueError("La postura debe durar menos que la ventana")
    return c


def banda(cm, limites):
    for i, limite in enumerate(limites):
        if cm <= limite:
            return i
    return 5


def eco(us):
    cm = us * 0.01715
    if not 2 <= cm <= 400:
        return None, "inválida"
    return round(cm, 1), "válida"


class Persistencia:
    def __init__(self, inicial):
        self.valor = self.candidato = inicial
        self.desde = 0

    def actualizar(self, objetivo, t, espera):
        if objetivo != self.candidato:
            self.candidato, self.desde = objetivo, t
        if objetivo != self.valor and t - self.desde >= espera:
            self.valor = objetivo
            return True
        return False


class Luz:
    def __init__(self):
        self.nivel = Persistencia("sin datos")
        self.base = None
        self.caida = Persistencia(False)

    def leer(self, lux, t, c):
        eventos = []
        previo = self.nivel.valor
        if lux <= c["oscuro"] or (previo == "oscuro" and lux < c["oscuro"] + c["margen"]):
            objetivo = "oscuro"
        elif lux <= c["bajo"] or (previo in ("oscuro", "baja luz") and lux < c["bajo"] + c["margen"]):
            objetivo = "baja luz"
        else:
            objetivo = "normal"
        if self.nivel.actualizar(objetivo, t, c["luz_ms"]):
            if objetivo != "normal" or previo != "sin datos":
                eventos.append("Iluminación · " + objetivo)
        if self.base is None:
            self.base = lux
        # Congelar la referencia durante el descenso. Rearme con recuperación.
        factor = 1 - c["descenso"] / 100
        if self.caida.valor:
            factor += 0.08
        bajo = self.base >= c["oscuro"] + c["margen"] and lux <= self.base * factor
        if self.caida.actualizar(bajo, t, c["luz_ms"]) and bajo:
            eventos.append("Disminución significativa de luz")
        if not bajo:
            self.base += (lux - self.base) * 0.05
        return eventos


class Caida:
    def __init__(self):
        self.impacto = self.postura = None
        self.bloqueo = 0

    def leer(self, g, angulo, t, c):
        if t < self.bloqueo:
            return False
        if self.impacto is not None and t - self.impacto > c["ventana_ms"]:
            self.impacto = self.postura = None
        if self.impacto is None:
            if g >= c["impacto"]:
                self.impacto = t
            return False
        if angulo < c["inclinacion"] or abs(g - 1) > 0.35:
            self.postura = None
        elif self.postura is None:
            self.postura = t
        elif t - self.postura >= c["postura_ms"]:
            self.bloqueo = t + c["pausa_ms"]
            self.impacto = self.postura = None
            return True
        return False


def movimiento(raw):
    ax, ay, az = [v / 4096 for v in raw[:3]]  # ±8 g
    giro = [round(v / 65.5, 1) for v in raw[4:]]  # ±500 grados/s
    roll = math.atan2(ay, az) * 180 / math.pi
    pitch = math.atan2(-ax, math.sqrt(ay * ay + az * az)) * 180 / math.pi
    return dict(a=[round(x, 3) for x in (ax, ay, az)], w=giro,
                roll=round(roll, 1), pitch=round(pitch, 1),
                g=round(math.sqrt(ax * ax + ay * ay + az * az), 3))


def desviacion(m, c):
    """Ángulo entre gravedad observada y la postura erguida de referencia."""
    r = c["roll_base"] * math.pi / 180
    p = c["pitch_base"] * math.pi / 180
    x, y, z = m["a"]
    norma = math.sqrt(x*x + y*y + z*z)
    if norma < 0.01:
        return 0
    proyeccion = (-x*math.sin(p) + math.cos(p)*(y*math.sin(r) + z*math.cos(r))) / norma
    return math.acos(min(1, max(-1, proyeccion))) * 180 / math.pi
