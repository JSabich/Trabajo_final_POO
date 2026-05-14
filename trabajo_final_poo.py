import random


# =========================================================
# ------------------ EJERCICIO PERSONA --------------------
# =========================================================

class Persona:

    BAJO_PESO = -1
    PESO_IDEAL = 0
    SOBREPESO = 1

    def __init__(
        self,
        nombre="",
        edad=0,
        sexo="H",
        peso=0.0,
        altura=0.0
    ):

        self.__nombre = nombre
        self.__edad = edad
        self.__sexo = self._comprobarSexo(sexo)
        self.__peso = peso
        self.__altura = altura
        self.__DNI = self._generaDNI()

    def calcularIMC(self):

        if self.__altura == 0 or self.__peso == 0:
            return None

        imc = self.__peso / (self.__altura ** 2)

        if imc < 20:
            return self.BAJO_PESO

        elif imc <= 25:
            return self.PESO_IDEAL

        return self.SOBREPESO

    def esMayorDeEdad(self):
        return self.__edad >= 18

    def _comprobarSexo(self, sexo):

        if sexo in ["H", "M"]:
            return sexo

        return "H"

    def _generaDNI(self):

        numero = random.randint(10000000, 99999999)

        letras = "TRWAGMYFPDXBNJZSQVHLCKE"

        letra = letras[numero % 23]

        return f"{numero}{letra}"

    def __str__(self):

        return (
            f"Nombre: {self.__nombre} | "
            f"Edad: {self.__edad} | "
            f"DNI: {self.__DNI} | "
            f"Sexo: {self.__sexo} | "
            f"Peso: {self.__peso} | "
            f"Altura: {self.__altura}"
        )

    # -------- SETTERS --------

    def set_nombre(self, nombre):
        self.__nombre = nombre

    def set_edad(self, edad):
        self.__edad = edad

    def set_sexo(self, sexo):
        self.__sexo = self._comprobarSexo(sexo)

    def set_peso(self, peso):
        self.__peso = peso

    def set_altura(self, altura):
        self.__altura = altura


# =========================================================
# ------------------ EJERCICIO PASSWORD -------------------
# =========================================================

class Password:

    def __init__(self, longitud=8):

        self._longitud = longitud
        self._contraseña = self.generarPassword()

    def esFuerte(self):

        mayusculas = 0
        minusculas = 0
        numeros = 0

        for caracter in self._contraseña:

            if caracter.isupper():
                mayusculas += 1

            elif caracter.islower():
                minusculas += 1

            elif caracter.isdigit():
                numeros += 1

        return mayusculas > 2 and minusculas > 1 and numeros > 5

    def generarPassword(self):

        caracteres = (
            "abcdefghijklmnopqrstuvwxyz"
            "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
            "1234567890"
        )

        password = ""

        for _ in range(self._longitud):
            password += random.choice(caracteres)

        return password

    def get_contraseña(self):
        return self._contraseña

    def get_longitud(self):
        return self._longitud

    def set_longitud(self, longitud):

        self._longitud = longitud
        self._contraseña = self.generarPassword()


# =========================================================
# --------------- EJERCICIO ELECTRODOMESTICO --------------
# =========================================================

class Electrodomestico:

    PRECIO_BASE_DEFECTO = 100.0

    COLOR_DEFECTO = "blanco"

    COLORES_VALIDOS = {
        "blanco",
        "negro",
        "rojo",
        "azul",
        "gris"
    }

    CONSUMO_ENERGETICO_DEFECTO = "F"

    CONSUMOS_VALIDOS = {
        "A", "B", "C", "D", "E", "F"
    }

    PESO_DEFECTO = 5.0

    PRECIOS_CONSUMO = {
        "A": 100,
        "B": 80,
        "C": 60,
        "D": 50,
        "E": 30,
        "F": 10
    }

    def __init__(
        self,
        precio_base=PRECIO_BASE_DEFECTO,
        color=COLOR_DEFECTO,
        consumo_energetico=CONSUMO_ENERGETICO_DEFECTO,
        peso=PESO_DEFECTO
    ):

        self._precio_base = precio_base
        self._color = self.comprobar_color(color)
        self._consumo_energetico = self.comprobar_consumo_energetico(consumo_energetico)
        self._peso = peso

    # -------- VALIDACIONES --------

    def comprobar_color(self, color):

        if isinstance(color, str) and color.lower() in self.COLORES_VALIDOS:
            return color.lower()

        return self.COLOR_DEFECTO

    def comprobar_consumo_energetico(self, letra):

        if isinstance(letra, str) and letra.upper() in self.CONSUMOS_VALIDOS:
            return letra.upper()

        return self.CONSUMO_ENERGETICO_DEFECTO

    # -------- GETTERS --------

    def get_precio_base(self):
        return self._precio_base

    def get_color(self):
        return self._color

    def get_consumo_energetico(self):
        return self._consumo_energetico

    def get_peso(self):
        return self._peso

    # -------- MÉTODOS --------

    def precio_final(self):

        precio_final = self._precio_base

        precio_final += self.PRECIOS_CONSUMO[self._consumo_energetico]

        if self._peso < 20:
            precio_final += 10

        elif 20 <= self._peso < 50:
            precio_final += 50

        elif 50 <= self._peso < 80:
            precio_final += 80

        else:
            precio_final += 100

        return precio_final

    def __str__(self):

        return (
            f"{self.__class__.__name__} | "
            f"Color: {self._color} | "
            f"Consumo: {self._consumo_energetico} | "
            f"Peso: {self._peso} kg | "
            f"Precio final: ${self.precio_final():.2f}"
        )


# =========================================================
# ---------------------- LAVADORA -------------------------
# =========================================================

class Lavadora(Electrodomestico):

    CARGA_DEFECTO = 5.0

    def __init__(
        self,
        precio_base=Electrodomestico.PRECIO_BASE_DEFECTO,
        color=Electrodomestico.COLOR_DEFECTO,
        consumo_energetico=Electrodomestico.CONSUMO_ENERGETICO_DEFECTO,
        peso=Electrodomestico.PESO_DEFECTO,
        carga=CARGA_DEFECTO
    ):

        super().__init__(
            precio_base,
            color,
            consumo_energetico,
            peso
        )

        self._carga = carga

    def get_carga(self):
        return self._carga

    def precio_final(self):

        precio_final = super().precio_final()

        if self._carga > 30:
            precio_final += 50

        return precio_final


# =========================================================
# --------------------- TELEVISION ------------------------
# =========================================================

class Television(Electrodomestico):

    RESOLUCION_DEFECTO = 20
    SINTONIZADOR_TDT_DEFECTO = False

    def __init__(
        self,
        precio_base=Electrodomestico.PRECIO_BASE_DEFECTO,
        color=Electrodomestico.COLOR_DEFECTO,
        consumo_energetico=Electrodomestico.CONSUMO_ENERGETICO_DEFECTO,
        peso=Electrodomestico.PESO_DEFECTO,
        resolucion=RESOLUCION_DEFECTO,
        sintonizador_tdt=SINTONIZADOR_TDT_DEFECTO
    ):

        super().__init__(
            precio_base,
            color,
            consumo_energetico,
            peso
        )

        self._resolucion = resolucion
        self._sintonizador_tdt = sintonizador_tdt

    def get_resolucion(self):
        return self._resolucion

    def get_sintonizador_tdt(self):
        return self._sintonizador_tdt

    def precio_final(self):

        precio_final = super().precio_final()

        if self._resolucion > 40:
            precio_final *= 1.3

        if self._sintonizador_tdt:
            precio_final += 50

        return precio_final


# =========================================================
# ------------------------- MAIN --------------------------
# =========================================================

if __name__ == "__main__":

    # =====================================================
    # EJERCICIO PERSONA
    # =====================================================

    print("\n===== EJERCICIO PERSONA =====\n")

    nombre = input("Nombre: ")
    edad = int(input("Edad: "))
    sexo = input("Sexo (H/M): ")
    peso = float(input("Peso en kg: "))
    altura = float(input("Altura en metros: "))

    p1 = Persona(nombre, edad, sexo, peso, altura)
    p2 = Persona(nombre, edad, sexo)
    p3 = Persona()

    print("\n--- PERSONAS ---")
    print(p1)
    print(p2)
    print(p3)

    # =====================================================
    # EJERCICIO PASSWORD
    # =====================================================

    print("\n===== EJERCICIO PASSWORD =====\n")

    tamanio = int(input("Cantidad de passwords: "))
    longitud = int(input("Longitud de passwords: "))

    passwords = []

    for _ in range(tamanio):

        password = Password(longitud)

        passwords.append(password)

    print("\n--- PASSWORDS ---")

    for password in passwords:

        print(
            password.get_contraseña(),
            "- Fuerte:" if password.esFuerte() else "- Débil:",
            password.esFuerte()
        )

    # =====================================================
    # EJERCICIO ELECTRODOMESTICO
    # =====================================================

    print("\n===== EJERCICIO ELECTRODOMESTICO =====\n")

    electrodomesticos = [

        Electrodomestico(200, "rojo", "A", 10),
        Electrodomestico(150, "gris", "C", 35),

        Lavadora(300, "blanco", "B", 40, 35),
        Lavadora(250, "azul", "D", 25, 20),

        Television(500, "negro", "A", 15, 50, True),
        Television(350, "gris", "E", 10, 32, False),

        Electrodomestico(),
        Lavadora(),
        Television(),
        Electrodomestico()
    ]

    total_electrodomesticos = 0
    total_lavadoras = 0
    total_televisores = 0

    print("\n--- LISTADO ---")

    for e in electrodomesticos:

        precio = e.precio_final()

        print(e)

        total_electrodomesticos += precio

        if isinstance(e, Lavadora):
            total_lavadoras += precio

        if isinstance(e, Television):
            total_televisores += precio

    print("\n--- TOTALES ---")

    print(f"Total electrodomésticos: ${total_electrodomesticos:.2f}")
    print(f"Total lavadoras: ${total_lavadoras:.2f}")
    print(f"Total televisores: ${total_televisores:.2f}")