class Bloque:
    def __init__(self, nombre, dureza):
        self.nombre = nombre
        self.dureza = dureza
        self.roto = False

    def minar(self, herramienta):
        if herramienta == self.herramienta:
            self.roto = True
            return f"Obtuviste {self.nombre}!"
        return "No sirve esa herramienta"

class Jugador:
    def __init__(self, nombre):
        self.nombre = nombre
        self.__vida = 20        #¡privado!
        self.__hambre = 20

    @property
    def vida(self):             # permite LEER la vida desde afuera
        return self.__vida
    
    def recibir_daño(self, cantidad):
        self.__vida = max(0, self.__vida - cantidad)
        if self.__vida == 0:
            return "💀 Has muerto!"
        return f"❤️ vida: {self.__vida}/20"
    
    def comer(self, comida):
        recupera = {"manzana": 4, "carne": 8, "pan": 5}
        if comida in recupera:
            self.__hambre = min(20, self.__hambre + recupera[comida])
            return f"✖️ {comida} no es comestible"
        
# --- Probar ---
steve = jugador("steve")
print(steve.recibir_daño(5))            #❤️ Steve - Vida: 15 / 20
print(steve.vida)                       #15 (lectura ok)
# steve.__vida = 9999                   #✖️ ¡ERROR! Atributo privado
print(steve.comer("carne"))             #🍖 Hambre: 20/20


class Mob:
    def __init__(self, nombre, vida, daño):
        self.nombre = nombre
        self.vida = vida
        self.daño = daño

    def atacar(self, jugador):
        jugador.recibir_daño(self.daño)
        return f"{self.nombre} te acacó!"
    
class Zombie(mob):
    def __init__(self):
        super().__init__("Zombie", 20, 3)
        self.quema_con_sol = True

    def atacar(self, jugador):
        resultado = super().atacar(jugador)
        return resultado + "🧟 ¡brains!"
    

    class Bloque: 
        def __init__(self, nombre, dureza, herramienta):
            self.nombre = nombre
            self.dureza = dureza
            self.herramienta = herramienta
            self.roto = False

        def minar(self, herramienta_usada):
            if self.herramienta_usada == self.herramienta:
                self.roto = True 
                return f"✅ Obtuviste {self.nombre}!"
            return f"✖️ Necesitas {self.herramienta}"
        
# --- Crear objetos y probar ---
piedra = Bloque("piedra", 1.5, "pico")
madera = Bloque("Madera", 2.0, "hacha")
diamante = Bloque("diamante", 5.0, "pico_hierro")

print(piedra.minar("pico"))                 #✅Obtuviste piedra!
print(madera.minar("pico"))                 #✖️Necesitas hacha
print(diamante.minar("pico_hierro"))        #✅Obtuviste diamante
print(f"¿piedra rota? {pidra.roto}")       #True



